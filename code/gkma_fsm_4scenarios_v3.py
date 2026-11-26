#!/usr/bin/env python3
"""
gkma_fsm_4scenarios_v3.py
Faecal sludge haulage in Greater Kampala (GKMA): re-evaluating emptying trips on the real
OSM road network under scenarios A1, A2, B, C, D.

Benchmark: Schoebitz et al. (2017). Linear (Euclidean) mean trip 6.4 km -> 5.4 km projected.

Usage (Colab or local):
    pip install osmnx contextily
    python gkma_fsm_4scenarios_v3.py --data trips.xlsx --outdir outputs \
        --graph-cache gkma_drive.graphml --basemap street

Outputs (every item is its own file):
    outputs/maps/     catchment_<S>, road_km_<S>, circuity_<S>, bypass_*, panel_catchment_all,
                      routes_A1, routes_B, routes_<S>_<FSTP>   (true road paths for 4 sample pickups per plant)
    outputs/charts/   linear_vs_road, distance_boxplot, circuity_hist, catchment_share, vkt_change, drive_minutes
    outputs/bypass/   bypass_scatter, excess_hist, bypass_rate_by_plant
    outputs/tables/   scenario_comparison, bypass_summary, summary_<S>, trips_<S>, route_examples_<S>, cleaning_log
    outputs/geojson/  trips_<S>, trips_all_scenarios, facilities, routes_<S>
    outputs/scenario_summary.json
"""
import argparse, ast, json, logging, sys
from pathlib import Path

import numpy as np
import pandas as pd
import geopandas as gpd
import networkx as nx
import osmnx as ox
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from pyproj import Transformer
from shapely import wkt
from shapely.geometry import box, LineString, Point
from shapely.ops import unary_union

try:
    import contextily as ctx
except ImportError:
    ctx = None

# ----------------------------------------------------------------------------
# 0. PARAMETERS (edit here)
# ----------------------------------------------------------------------------
CITE = "Schoebitz et al. (2017)"
CITE_FULL = ("Schoebitz, L., Bischoff, F., Lohri, C. R., Niwagaba, C. B., Siber, R., & Strande, L. (2017). "
             "GIS analysis and optimization of faecal sludge logistics at city-wide scale in Kampala, Uganda. "
             "Sustainability, 9(2), 194. https://doi.org/10.3390/su9020194")  # verify before publishing

FACILITIES = {  # name: (lat, lon)
    "Lubigi":           (0.347180, 32.545820),
    "Bugolobi":         (0.318333, 32.607500),
    "Nalukolongo":      (0.298754, 32.525009),   # Google Earth reading
    "Kinawataka":       (0.333800, 32.648500),   # adjust; also serves as Eastern Transfer Point in D
    "Busukuma":         (0.504020, 32.614980),
    "Kajjansi":         (0.177222, 32.525000),
    "Mukono-Katikolo":  (0.301430, 32.725310),
}
SCENARIOS = {
    "A2": ["Lubigi", "Bugolobi"],
    "B":  ["Lubigi", "Bugolobi", "Nalukolongo", "Kinawataka"],
    "C":  ["Lubigi", "Nalukolongo", "Bugolobi", "Busukuma"],
    "D":  ["Lubigi", "Nalukolongo", "Bugolobi", "Busukuma", "Kajjansi", "Mukono-Katikolo", "Kinawataka"],
}
SCENARIO_ORDER = ["A1", "A2", "B", "C", "D"]
BASE_PLANTS = ["Lubigi", "Bugolobi"]
ACTIVE = {"A1": BASE_PLANTS, "A2": BASE_PLANTS, **SCENARIOS}
SC_TITLES = {
    "A1": "Scenario A1 \u00b7 Observed 2015 trips (Lubigi + Bugolobi)",
    "A2": "Scenario A2 \u00b7 Optimal routing, existing plants",
    "B":  f"Scenario B \u00b7 {CITE} future vision",
    "C":  "Scenario C \u00b7 2026 operational footprint",
    "D":  "Scenario D \u00b7 2030 GKMA masterplan",
}
PLANT_ALIASES = {"lubigi": "Lubigi", "bugolobi": "Bugolobi", "nalukolongo": "Nalukolongo",
                 "kinawataka": "Kinawataka", "busukuma": "Busukuma"}

GKMA_BBOX = (32.38, 0.08, 32.85, 0.60)           # (west, south, east, north) for the road network
TRIP_BOUNDS = dict(lat=(0.05, 0.65), lon=(32.35, 32.95))   # trips outside this box are dropped as outside GKMA
MAX_SNAP_KM = 1.0
DROP_FAR_SNAPS = False

# Boundaries pulled from OSM (Nominatim). Each entry = alternative spellings tried in order.
KAMPALA_QUERY = "Kampala, Uganda"
GKMA_PARTS = [["Kampala, Uganda"],
              ["Wakiso District, Uganda", "Wakiso, Uganda"],
              ["Mukono District, Uganda", "Mukono, Uganda"],
              ["Mpigi District, Uganda", "Mpigi, Uganda"],
              ["Buikwe, Uganda", "Buikwe District, Uganda", "Buikwe District"]]   # 'Buikwe District, Uganda' alone returned 0 results

# Basemaps (no API key needed). Water is blue on 'street' and 'topo'; 'gray' has grey water.
BASEMAPS = {"street": "Esri.WorldStreetMap", "topo": "Esri.WorldTopoMap", "gray": "Esri.WorldGrayCanvas"}
MAP_TRIM_PCT = 0.5          # map frame = trips between these percentiles (0.5..99.5) + all facilities, so stray points don't zoom the map out
N_PICKUPS = 4               # sample pickups per FSTP for the route maps
ROUTE_SCENARIOS = ["A1", "B"]
ROUTE_MAX_SNAP_KM = 0.25    # sample pickups must sit within this distance of the road network

SPEEDS_KPH = {"motorway": 60, "motorway_link": 35, "trunk": 45, "trunk_link": 30,
              "primary": 35, "primary_link": 25, "secondary": 28, "secondary_link": 22,
              "tertiary": 22, "tertiary_link": 18, "residential": 15, "unclassified": 18,
              "service": 10, "living_street": 10}
DEFAULT_SPEED_KPH = 15
CONGESTION_MULTIPLIERS = [1.0, 1.5, 2.0]

ROUND_TRIP_FACTOR = 2.0
FUEL_L_PER_100KM = 28.0
FUEL_PRICE_UGX_PER_L = 5200
OTHER_COST_UGX_PER_KM = 1500
UGX_PER_USD = 3700

# ---- theme ----
COLORS = {"Lubigi": "#0f766e", "Bugolobi": "#ea580c", "Nalukolongo": "#7c3aed", "Kinawataka": "#be185d",
          "Busukuma": "#4d7c0f", "Kajjansi": "#ca8a04", "Mukono-Katikolo": "#2563eb"}
BLUE, RED = "#1d4ed8", "#dc2626"
INK, MUTED = "#111827", "#6b7280"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#9ca3af", "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "axes.grid": True, "grid.color": "#e5e7eb", "grid.linewidth": .6,
                     "axes.axisbelow": True, "figure.facecolor": "white"})

TR = Transformer.from_crs(4326, 3857, always_xy=True)
log = logging.getLogger("fsm")


# ----------------------------------------------------------------------------
# 1. DATA CLEANING
# ----------------------------------------------------------------------------
def clean_trips(path: Path, tables: Path) -> pd.DataFrame:
    df = pd.read_excel(path)
    df.columns = [str(c).strip().lower() for c in df.columns]
    need = {"fid", "numberplate", "date", "time", "lat", "lon", "plant"}
    missing = need - set(df.columns)
    if missing:
        sys.exit(f"Missing columns: {missing}. Found: {list(df.columns)}")
    n0 = len(df); log.info("Loaded %d records", n0)
    drops = []

    def drop(mask, reason):
        nonlocal df
        drops.extend((f, reason) for f in df.loc[mask, "fid"])
        log.info("Dropping %5d: %s", int(mask.sum()), reason)
        df = df.loc[~mask].copy()

    df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
    df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
    drop(df[["lat", "lon"]].isna().any(axis=1), "missing/non-numeric coordinates")
    drop(df.duplicated(subset="fid", keep="first"), "duplicate fid")
    drop(~(df.lat.between(*TRIP_BOUNDS["lat"]) & df.lon.between(*TRIP_BOUNDS["lon"])),
         f"beyond GKMA study bounds (lat {TRIP_BOUNDS['lat']}, lon {TRIP_BOUNDS['lon']})")

    def norm_plant(x):
        s = str(x).strip().lower()
        return next((v for k, v in PLANT_ALIASES.items() if k in s), None)
    df["plant_clean"] = df["plant"].map(norm_plant)
    unk = df["plant_clean"].isna()
    if unk.any():
        log.warning("Unrecognised plant labels: %s", df.loc[unk, "plant"].value_counts().to_dict())
    drop(unk, "unrecognised plant label")
    drop(~df["plant_clean"].isin(BASE_PLANTS), f"recorded plant not in A1 set {BASE_PLANTS}")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    pd.DataFrame(drops, columns=["fid", "reason"]).to_csv(tables / "cleaning_log.csv", index=False)
    log.info("Retained %d / %d (%.1f%%)", len(df), n0, 100 * len(df) / n0)
    return df.reset_index(drop=True)


# ----------------------------------------------------------------------------
# 2. ROAD NETWORK
# ----------------------------------------------------------------------------
def _hwy(val):
    if isinstance(val, str) and val.startswith("["):
        try:
            val = ast.literal_eval(val)
        except Exception:
            pass
    if isinstance(val, (list, tuple)):
        return max(val, key=lambda h: SPEEDS_KPH.get(h, DEFAULT_SPEED_KPH))
    return val


def build_graph(cache: Path, refresh: bool) -> nx.MultiDiGraph:
    if cache.exists() and not refresh:
        log.info("Loading cached graph %s (no OSM download needed)", cache)
        G = ox.load_graphml(cache)
    else:
        log.info("Downloading OSM drive network for GKMA (several minutes)...")
        ox.settings.use_cache = True
        G = ox.graph_from_polygon(box(*GKMA_BBOX), network_type="drive", simplify=True, retain_all=False)
        ox.save_graphml(G, cache)
    for u, v, k, data in G.edges(keys=True, data=True):   # speeds are recomputed on every run
        spd = SPEEDS_KPH.get(_hwy(data.get("highway")), DEFAULT_SPEED_KPH)
        data["speed_kph"] = spd
        data["length"] = float(data["length"])
        data["minutes"] = (data["length"] / 1000.0) / spd * 60.0
    comp = max(nx.strongly_connected_components(G), key=len)
    G = G.subgraph(comp).copy()
    log.info("Graph: %d nodes, %d edges (largest SCC)", G.number_of_nodes(), G.number_of_edges())
    return G


def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0088
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dphi, dl = p2 - p1, np.radians(lon2) - np.radians(lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(a))


def snap(G, lats, lons):
    nodes = ox.distance.nearest_nodes(G, X=np.asarray(lons), Y=np.asarray(lats))
    nx_ = np.array([G.nodes[n]["x"] for n in nodes]); ny_ = np.array([G.nodes[n]["y"] for n in nodes])
    return np.asarray(nodes), haversine_km(np.asarray(lats), np.asarray(lons), ny_, nx_)


# ----------------------------------------------------------------------------
# 3. ROUTING & SCENARIOS
# ----------------------------------------------------------------------------
def route_tables(G, trip_nodes):
    Grev = G.reverse(copy=True)
    fac_nodes, fsnap = snap(G, [v[0] for v in FACILITIES.values()], [v[1] for v in FACILITIES.values()])
    km, mins = {}, {}
    for name, fn, fs in zip(FACILITIES, fac_nodes, fsnap):
        dl = nx.single_source_dijkstra_path_length(Grev, fn, weight="length")
        dt = nx.single_source_dijkstra_path_length(Grev, fn, weight="minutes")
        km[name] = np.array([dl.get(n, np.inf) for n in trip_nodes]) / 1000.0
        mins[name] = np.array([dt.get(n, np.inf) for n in trip_nodes])
        log.info("Routed to %-16s unreachable origins: %d | site->nearest road node: %.0f m",
                 name, int(np.isinf(km[name]).sum()), fs * 1000)
    return km, mins, {n: int(f) for n, f in zip(FACILITIES, fac_nodes)}


def build_scenarios(df, km, mins):
    lin = {f: haversine_km(df.lat.values, df.lon.values, *FACILITIES[f]) for f in FACILITIES}

    def pack(assigned):
        return pd.DataFrame({
            "fstp": assigned,
            "road_km": [km[a][i] for i, a in enumerate(assigned)],
            "road_min": [mins[a][i] for i, a in enumerate(assigned)],
            "lin_km": [lin[a][i] for i, a in enumerate(assigned)]})
    res = {"A1": pack(df["plant_clean"].values)}
    for sc, facs in SCENARIOS.items():
        M = np.column_stack([km[f] for f in facs])
        res[sc] = pack(np.array(facs)[np.argmin(M, axis=1)])
    for r in res.values():
        r["circuity"] = r.road_km / r.lin_km.where(r.lin_km > 0.1)
    return res


# ----------------------------------------------------------------------------
# 4. TABLES
# ----------------------------------------------------------------------------
def cost_ugx(vkt_oneway):
    return vkt_oneway * ROUND_TRIP_FACTOR * (FUEL_L_PER_100KM / 100 * FUEL_PRICE_UGX_PER_L + OTHER_COST_UGX_PER_KM)


def summarise(res):
    rows = []
    base = {k: res[k].road_km.sum() for k in ("A1", "A2")}
    for sc in SCENARIO_ORDER:
        r = res[sc]; vkt = r.road_km.sum()
        row = {"Scenario": sc, "N trips": len(r),
               "Linear mean km": r.lin_km.mean(), "Linear median km": r.lin_km.median(),
               "Road mean km": r.road_km.mean(), "Road median km": r.road_km.median(),
               "Road Q1 km": r.road_km.quantile(.25), "Road Q3 km": r.road_km.quantile(.75),
               "Road IQR km": r.road_km.quantile(.75) - r.road_km.quantile(.25),
               "Mean circuity": r.circuity.mean(), "Median circuity": r.circuity.median(),
               "Mean drive min": r.road_min.mean(), "Median drive min": r.road_min.median()}
        for m in CONGESTION_MULTIPLIERS[1:]:
            row[f"Mean drive min x{m}"] = r.road_min.mean() * m
        row.update({"Fleet VKT one-way km": vkt, "Fleet VKT round-trip km": vkt * ROUND_TRIP_FACTOR,
                    "VKT % vs A1": 100 * (vkt / base["A1"] - 1), "VKT % vs A2": 100 * (vkt / base["A2"] - 1),
                    "Est. haulage cost UGX": cost_ugx(vkt), "Est. haulage cost USD": cost_ugx(vkt) / UGX_PER_USD})
        shares = r.fstp.value_counts(normalize=True) * 100
        for f in FACILITIES:
            row[f"Share % {f}"] = shares.get(f, 0.0)
        rows.append(row)
    t = pd.DataFrame(rows)
    return t.loc[:, (t != 0).any(axis=0) | t.columns.isin(["VKT % vs A1", "VKT % vs A2"])]


def bypass_table(res):
    a1, a2 = res["A1"], res["A2"]
    b = a1.fstp.values != a2.fstp.values
    ex_km = (a1.road_km - a2.road_km).values
    ex_min = (a1.road_min - a2.road_min).values
    rows = []
    for label, m in [("All", np.ones(len(a1), bool))] + [(p, a1.fstp.values == p) for p in BASE_PLANTS]:
        bm = b & m
        rows.append({"Recorded plant": label, "Trips": int(m.sum()), "Bypassed": int(bm.sum()),
                     "Bypass rate %": 100 * bm.sum() / max(m.sum(), 1),
                     "Mean excess km (bypassed)": ex_km[bm].mean() if bm.any() else 0.0,
                     "Total excess km": ex_km[bm].sum(),
                     "Mean excess min (bypassed)": ex_min[bm].mean() if bm.any() else 0.0})
    return pd.DataFrame(rows), b, ex_km


# ----------------------------------------------------------------------------
# 5. BOUNDARIES
# ----------------------------------------------------------------------------
def _poly(query):
    try:
        g = ox.geocode_to_gdf(query)
        g = g[g.geometry.type.isin(["Polygon", "MultiPolygon"])]
        if g.empty:
            raise ValueError("no polygon returned")
        return unary_union(list(g.geometry))
    except Exception as e:
        log.warning("Boundary lookup failed for '%s': %s", query, e)
        return None


def _poly_any(queries):
    for q in queries:
        g = _poly(q)
        if g is not None:
            log.info("Boundary found with query '%s'", q)
            return g
    return None


def get_boundaries(bdir: Path, gkma_file=None):
    bdir.mkdir(parents=True, exist_ok=True)
    kp, gp = bdir / "kampala.geojson", bdir / "gkma_union_v3.geojson"   # new name: ignores the old cache that lacked Buikwe
    load = lambda p: unary_union(list(gpd.read_file(p).geometry)) if p.exists() else None
    kamp, gkma = load(kp), load(gp)
    label = "GKMA (OSM district union, approx.)"
    if kamp is None:
        kamp = _poly_any([KAMPALA_QUERY])
        if kamp is not None:
            gpd.GeoDataFrame(geometry=[kamp], crs=4326).to_file(kp, driver="GeoJSON")
    if gkma_file:
        gkma = unary_union(list(gpd.read_file(gkma_file).to_crs(4326).geometry)); label = "GKMA (supplied boundary)"
    elif gkma is None:
        parts, failed = [], []
        for alts in GKMA_PARTS:
            g = kamp if alts == [KAMPALA_QUERY] and kamp is not None else _poly_any(alts)
            (parts if g is not None else failed).append(g if g is not None else alts[0])
        if parts:
            gkma = unary_union(parts)
            if failed:
                label += " \u2013 partial"
                log.warning("GKMA union is missing: %s (not cached; will retry next run)", failed)
            else:
                gpd.GeoDataFrame(geometry=[gkma], crs=4326).to_file(gp, driver="GeoJSON")
    if gkma is None:
        log.warning("GKMA boundary unavailable; falling back to study-area box.")
        gkma, label = box(*GKMA_BBOX), "Study area (bounding box)"
    return kamp, gkma, label


# ----------------------------------------------------------------------------
# 6. MAP ENGINE
# ----------------------------------------------------------------------------
def get_provider(name):
    node = ctx.providers
    for p in BASEMAPS[name].split("."):
        node = node[p]
    return node


def build_geo(df, kamp, gkma, gkma_label, basemap):
    x, y = TR.transform(df.lon.values, df.lat.values)
    fx = {f: TR.transform(v[1], v[0]) for f, v in FACILITIES.items()}
    to3857 = lambda g: None if g is None else gpd.GeoSeries([g], crs=4326).to_crs(3857)
    lo, hi = MAP_TRIM_PCT, 100 - MAP_TRIM_PCT
    xs = np.r_[np.percentile(x, [lo, hi]), [p[0] for p in fx.values()]]
    ys = np.r_[np.percentile(y, [lo, hi]), [p[1] for p in fx.values()]]
    mx, my = (xs.max() - xs.min()) * .08, (ys.max() - ys.min()) * .08
    extent = (xs.min() - mx, xs.max() + mx, ys.min() - my, ys.max() + my)
    n_off = int(((x < extent[0]) | (x > extent[1]) | (y < extent[2]) | (y > extent[3])).sum())
    log.info("Map frame trims %d trips (%.2f%%) that fall outside it; they are kept in all calculations.",
             n_off, 100 * n_off / len(x))
    use = basemap != "none" and ctx is not None
    return dict(x=x, y=y, fx=fx, kamp=to3857(kamp), gkma=to3857(gkma), gkma_label=gkma_label,
                extent=extent, n_off=n_off, basemap=use, provider=get_provider(basemap) if use else None)


def new_fig(extent):
    x0, x1, y0, y1 = extent
    return plt.subplots(figsize=(9, 9 * (y1 - y0) / (x1 - x0) + 0.8))


def _nice_km(width_m):
    target = width_m * 0.18 / 1000
    return max([c for c in (0.25, 0.5, 1, 2, 5, 10, 20) if c <= target] or [0.25])


def decorate(ax, geo, title, subtitle="", extent=None, show_off=True):
    x0, x1, y0, y1 = extent or geo["extent"]; dx, dy = x1 - x0, y1 - y0
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.set_axis_off(); ax.grid(False)
    if geo["gkma"] is not None:
        geo["gkma"].boundary.plot(ax=ax, color="#334155", linewidth=1.4, linestyle="--", zorder=3)
    if geo["kamp"] is not None:
        geo["kamp"].plot(ax=ax, facecolor="#f59e0b", edgecolor="none", alpha=.10, zorder=2)
        geo["kamp"].boundary.plot(ax=ax, color="black", linewidth=2.4, zorder=4)
        c = geo["kamp"].geometry.iloc[0].representative_point()
        if x0 < c.x < x1 and y0 < c.y < y1:
            ax.text(c.x, c.y, "KAMPALA", fontsize=13, fontweight="bold", color="#7c2d12", alpha=.40,
                    ha="center", va="center", zorder=4, clip_on=True)
    if geo["basemap"]:
        try:
            ctx.add_basemap(ax, crs="EPSG:3857", source=geo["provider"], attribution=False, zorder=0)
        except Exception as e:
            log.warning("Basemap tiles unavailable (%s); continuing without.", e); geo["basemap"] = False
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    k = _nice_km(dx)                                              # scale bar + north arrow
    sx, sy = x0 + .04 * dx, y0 + .04 * dy
    ax.plot([sx, sx + k * 1000], [sy, sy], color="black", lw=3, solid_capstyle="butt", zorder=12)
    ax.text(sx + k * 500, sy + .012 * dy, f"{k:g} km", ha="center", fontsize=8, zorder=12,
            path_effects=[pe.withStroke(linewidth=2.5, foreground="white")])
    ax.annotate("N", xy=(x1 - .05 * dx, y1 - .03 * dy), xytext=(x1 - .05 * dx, y1 - .11 * dy), ha="center",
                fontsize=11, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color="black"), zorder=12)
    ax.text(0, 1.045, title, transform=ax.transAxes, fontsize=13, fontweight="bold", color=INK, va="bottom")
    if subtitle:
        ax.text(0, 1.008, subtitle, transform=ax.transAxes, fontsize=9, color=MUTED, va="bottom")
    note = f"Trip GPS data; OSM road network. Benchmark: {CITE}."
    if geo["basemap"]:
        note += " Basemap: Esri and contributors (incl. OpenStreetMap)."
    if show_off and geo["n_off"]:
        note += f" {geo['n_off']} trips lie outside the map frame (included in all statistics)."
    ax.text(0, -0.005, note, transform=ax.transAxes, fontsize=6.5, color=MUTED, va="top")


def draw_facilities(ax, geo, active):
    halo = [pe.withStroke(linewidth=3, foreground="white")]
    for f, (fx, fy) in geo["fx"].items():
        if f in active:
            ax.scatter(fx, fy, marker="*", s=480, c=COLORS[f], edgecolor="white", linewidth=1.6, zorder=9)
            ax.annotate(f, (fx, fy), xytext=(9, 7), textcoords="offset points", fontsize=8.5,
                        fontweight="bold", color=INK, path_effects=halo, zorder=10)
        else:   # site not considered in this scenario: white fill, black border
            ax.scatter(fx, fy, marker="o", s=60, facecolor="white", edgecolor="black", linewidth=1.5, zorder=8)


def boundary_handles(geo, inactive=True):
    h = []
    if geo["kamp"] is not None:
        h.append(Line2D([0], [0], color="black", lw=2.4, label="Kampala (KCCA) boundary"))
    if geo["gkma"] is not None:
        h.append(Line2D([0], [0], color="#334155", lw=1.4, ls="--", label=geo["gkma_label"]))
    if inactive:
        h.append(Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="black",
                        markeredgewidth=1.5, markersize=8, label="Site not considered in this scenario"))
    return h


def save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white"); plt.close(fig)
    log.info("Saved %s", path)


# ---- map types ----
def draw_catchment(ax, geo, r, sc, legend=True):
    shares = r.fstp.value_counts(normalize=True) * 100
    sub = f"Mean road distance {r.road_km.mean():.1f} km \u00b7 fleet VKT {r.road_km.sum():,.0f} km \u00b7 n = {len(r):,} trips"
    decorate(ax, geo, SC_TITLES[sc], sub)
    handles = []
    for f in ACTIVE[sc]:
        m = r.fstp.values == f
        ax.scatter(geo["x"][m], geo["y"][m], s=7, c=COLORS[f], alpha=.75, linewidths=0, zorder=5)
        handles.append(Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS[f], markersize=8,
                              label=f"{f} ({shares.get(f, 0):.1f}%)"))
    draw_facilities(ax, geo, ACTIVE[sc])
    if legend:
        ax.legend(handles=handles + boundary_handles(geo), loc="upper left", fontsize=8, framealpha=.94,
                  title="Assigned FSTP (share of trips)", title_fontsize=8.5).set_zorder(20)


def map_catchment(r, geo, sc, path):
    fig, ax = new_fig(geo["extent"]); draw_catchment(ax, geo, r, sc); save(fig, path)


def map_values(r, geo, sc, col, cmap, vmin, vmax, label, path):
    fig, ax = new_fig(geo["extent"])
    v = r[col].values; ok = np.isfinite(v); order = np.argsort(v[ok])
    sub = f"Mean {v[ok].mean():.2f}" + (" km" if col == "road_km" else "") + f" \u00b7 n = {ok.sum():,} trips"
    decorate(ax, geo, SC_TITLES[sc], sub)
    sc_ = ax.scatter(geo["x"][ok][order], geo["y"][ok][order], c=v[ok][order], cmap=cmap, vmin=vmin, vmax=vmax,
                     s=8, linewidths=0, alpha=.85, zorder=5)
    draw_facilities(ax, geo, ACTIVE[sc])
    cb = fig.colorbar(sc_, ax=ax, shrink=.55, pad=.01); cb.set_label(label); cb.outline.set_visible(False)
    ax.legend(handles=boundary_handles(geo), loc="upper left", fontsize=8, framealpha=.94).set_zorder(20)
    save(fig, path)


def map_bypass(res, geo, bypassed, path, only_plant=None):
    a1 = res["A1"]
    sel = np.ones(len(a1), bool) if only_plant is None else (a1.fstp.values == only_plant)
    nb = int((bypassed & sel).sum()); n = int(sel.sum())
    title = ("Bypassed trips: observed 2015 trips that skipped the nearer plant" if only_plant is None
             else f"Trips recorded at {only_plant} that bypassed a nearer plant")
    fig, ax = new_fig(geo["extent"])
    decorate(ax, geo, title, f"{nb:,} of {n:,} trips ({100 * nb / max(n, 1):.1f}%)")
    ok = sel & ~bypassed; bad = sel & bypassed
    ax.scatter(geo["x"][ok], geo["y"][ok], s=7, c=BLUE, alpha=.6, linewidths=0, zorder=5)
    ax.scatter(geo["x"][bad], geo["y"][bad], s=12, c=RED, alpha=.9, linewidths=0, zorder=6)
    draw_facilities(ax, geo, BASE_PLANTS)
    h = [Line2D([0], [0], marker="o", color="w", markerfacecolor=BLUE, markersize=8, label="Went to nearest plant"),
         Line2D([0], [0], marker="o", color="w", markerfacecolor=RED, markersize=8, label="Bypassed nearer plant")]
    ax.legend(handles=h + boundary_handles(geo), loc="upper left", fontsize=8, framealpha=.94).set_zorder(20)
    save(fig, path)


def panel_catchment(res, geo, path):
    x0, x1, y0, y1 = geo["extent"]; asp = (y1 - y0) / (x1 - x0)
    fig, axs = plt.subplots(2, 3, figsize=(24, 16 * asp + 2))
    for ax, sc in zip(axs.flat, SCENARIO_ORDER):
        draw_catchment(ax, geo, res[sc], sc, legend=False)
    ax = axs.flat[5]; ax.set_axis_off()
    h = [Line2D([0], [0], marker="o", color="w", markerfacecolor=c, markersize=11, label=f) for f, c in COLORS.items()]
    ax.legend(handles=h + boundary_handles(geo), loc="center", fontsize=13, frameon=False, title="Facilities",
              title_fontsize=14)
    save(fig, path)


# ----------------------------------------------------------------------------
# 6b. ROUTE EXAMPLES (actual road paths for sample pickups)
# ----------------------------------------------------------------------------
def _edge_coords(G, u, v):
    best = min(G[u][v].values(), key=lambda d: d["length"])
    geom = best.get("geometry")
    if isinstance(geom, str):
        geom = wkt.loads(geom)
    ux, uy = G.nodes[u]["x"], G.nodes[u]["y"]
    if geom is not None:
        c = list(geom.coords)
        if (c[0][0] - ux) ** 2 + (c[0][1] - uy) ** 2 > (c[-1][0] - ux) ** 2 + (c[-1][1] - uy) ** 2:
            c = c[::-1]
        return c
    return [(ux, uy), (G.nodes[v]["x"], G.nodes[v]["y"])]


def route_path(G, o, d):
    path = nx.shortest_path(G, int(o), int(d), weight="length")
    if len(path) == 1:
        return [(G.nodes[path[0]]["x"], G.nodes[path[0]]["y"])], 0.0
    coords, length = [], 0.0
    for u, v in zip(path[:-1], path[1:]):
        length += min(dd["length"] for dd in G[u][v].values())
        c = _edge_coords(G, u, v)
        coords.extend(c if not coords else c[1:])
    return coords, length / 1000.0


def pick_examples(r, snap_km, sc, n=N_PICKUPS):
    """Deterministic: per FSTP, n pickups spread from short to long road distance (15th..90th percentile)."""
    picks = []
    for f in ACTIVE[sc]:
        idx = np.where(r.fstp.values == f)[0]
        good = idx[snap_km[idx] <= ROUTE_MAX_SNAP_KM]
        if len(good) >= n:
            idx = good
        if len(idx) == 0:
            continue
        order = idx[np.argsort(r.road_km.values[idx])]
        pos = np.unique(np.round(np.linspace(.15, .90, n) * (len(order) - 1)).astype(int))
        picks += [(f, int(i)) for i in order[pos]]
    return picks


def build_routes(G, df, r, nodes, fac_nodes, snap_km, sc):
    out, counter = [], {}
    for f, i in pick_examples(r, snap_km, sc):
        counter[f] = counter.get(f, 0) + 1
        coords, pkm = route_path(G, nodes[i], fac_nodes[f])
        if abs(pkm - r.road_km.values[i]) > 0.05:
            log.warning("Route length %.3f km differs from table %.3f km (fid %s)", pkm, r.road_km.values[i], df.fid.iloc[i])
        out.append(dict(scenario=sc, fstp=f, pickup_no=counter[f], fid=str(df.fid.iloc[i]),
                        lat=float(df.lat.iloc[i]), lon=float(df.lon.iloc[i]),
                        road_km=float(r.road_km.values[i]), path_km=float(pkm), lin_km=float(r.lin_km.values[i]),
                        circuity=float(r.circuity.values[i]) if np.isfinite(r.circuity.values[i]) else np.nan,
                        road_min=float(r.road_min.values[i]), snap_km=float(snap_km[i]),
                        coords=coords, idx=i))
    return out


def export_routes(routes, sc, out):
    rows = [{k: v for k, v in rt.items() if k not in ("coords", "idx")} for rt in routes]
    pd.DataFrame(rows).round(3).to_csv(out / "tables" / f"route_examples_{sc}.csv", index=False)
    geoms = [LineString(rt["coords"]) if len(rt["coords"]) > 1 else Point(rt["coords"][0]) for rt in routes]
    gpd.GeoDataFrame(rows, geometry=geoms, crs=4326).to_file(out / "geojson" / f"routes_{sc}.geojson", driver="GeoJSON")


def _extent_from(xs, ys, margin=.14, min_size=5000):
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = max(x1 - x0, min_size), max(y1 - y0, min_size)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return (cx - w / 2 * (1 + margin * 2), cx + w / 2 * (1 + margin * 2),
            cy - h / 2 * (1 + margin * 2), cy + h / 2 * (1 + margin * 2))


def map_routes(geo, routes, sc, path, facility=None):
    rts = [rt for rt in routes if facility is None or rt["fstp"] == facility]
    facs = sorted({rt["fstp"] for rt in rts}, key=list(ACTIVE[sc]).index)
    xy = []
    for rt in rts:
        lo, la = zip(*rt["coords"]); xs, ys = TR.transform(np.array(lo), np.array(la)); xy += list(zip(xs, ys))
        xy.append((geo["x"][rt["idx"]], geo["y"][rt["idx"]]))
    xy += [geo["fx"][f] for f in facs]
    ext = _extent_from([p[0] for p in xy], [p[1] for p in xy])
    fig, ax = new_fig(ext)
    title = f"Road routes: {SC_TITLES[sc]}" if facility is None else f"Road routes to {facility} \u00b7 {sc}"
    decorate(ax, geo, title, f"{N_PICKUPS} sample pickups per plant, spread from short to long trips; "
             "shortest path on the OSM drivable network", extent=ext, show_off=False)
    halo = [pe.Stroke(linewidth=6.5, foreground="white"), pe.Normal()]
    for rt in rts:
        f = rt["fstp"]; px, py = geo["x"][rt["idx"]], geo["y"][rt["idx"]]; fx, fy = geo["fx"][f]
        ax.plot([px, fx], [py, fy], color="black", lw=1.1, ls=(0, (2, 3)), zorder=5)          # straight line
        lo, la = zip(*rt["coords"]); xs, ys = TR.transform(np.array(lo), np.array(la))
        ax.plot(xs, ys, color=COLORS[f], lw=3.2, solid_capstyle="round", path_effects=halo, zorder=6)  # road route
        ax.scatter(px, py, s=190, c="white", edgecolor=COLORS[f], linewidth=2.4, zorder=8)
        ax.text(px, py, str(rt["pickup_no"]), ha="center", va="center", fontsize=8, fontweight="bold",
                color=INK, zorder=9, clip_on=True)
        if facility is None:
            ax.annotate(f"{rt['road_km']:.1f} km", (px, py), xytext=(9, -13), textcoords="offset points",
                        fontsize=7.5, fontweight="bold", color=INK,
                        path_effects=[pe.withStroke(linewidth=2.5, foreground="white")], zorder=10)
    draw_facilities(ax, geo, ACTIVE[sc])
    h = [Line2D([0], [0], color=COLORS[f], lw=3.2, label=f"Road route to {f}") for f in facs]
    h += [Line2D([0], [0], color="black", lw=1.1, ls=(0, (2, 3)), label="Straight line (linear distance)"),
          Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor=INK,
                 markeredgewidth=2, markersize=10, label="Pickup point (numbered)")]
    ax.legend(handles=h + boundary_handles(geo), loc="upper left", fontsize=8, framealpha=.94).set_zorder(20)
    if facility is not None:
        lines = ["#  road km | linear km | circuity"] + [
            f"{rt['pickup_no']}  {rt['road_km']:6.1f}  | {rt['lin_km']:6.1f}    | {rt['circuity']:.2f}" for rt in rts]
        ax.text(.99, .01, "\n".join(lines), transform=ax.transAxes, ha="right", va="bottom", fontsize=8,
                family="monospace", zorder=20,
                bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor="#9ca3af", alpha=.95))
    save(fig, path)


# ----------------------------------------------------------------------------
# 7. CHARTS (one file each)
# ----------------------------------------------------------------------------
def chart_linear_vs_road(t, path):
    fig, ax = plt.subplots(figsize=(10, 5.4)); x = np.arange(len(t)); w = .38
    ymax = max(t["Linear mean km"].max(), t["Road mean km"].max(), 6.4)
    ax.set_ylim(0, ymax * 1.15)
    ax.axhline(6.4, ls="--", c=INK, lw=.9, zorder=1); ax.axhline(5.4, ls=":", c=INK, lw=.9, zorder=1)
    b1 = ax.bar(x - w / 2, t["Linear mean km"], w, color="#cbd5e1", zorder=2)
    b2 = ax.bar(x + w / 2, t["Road mean km"], w, color="#1e3a8a", zorder=2)
    for b in list(b1) + list(b2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + .1, f"{b.get_height():.1f}", ha="center",
                fontsize=8.5, zorder=5, bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=.9))
    for yv, txt in [(6.4, f"{CITE}\n6.4 km (linear, existing)"), (5.4, f"{CITE}\n5.4 km (linear, projected)")]:
        ax.annotate(txt, xy=(1.0, yv), xycoords=("axes fraction", "data"), xytext=(8, 0),
                    textcoords="offset points", va="center", fontsize=8, annotation_clip=False)
    ax.set_xticks(x); ax.set_xticklabels(t.Scenario); ax.set_ylabel("Mean one-way trip distance (km)")
    ax.legend(handles=[Patch(color="#cbd5e1", label="Linear (straight-line)"),
                       Patch(color="#1e3a8a", label="Road network (OSM)")],
              loc="upper center", bbox_to_anchor=(.5, -.09), ncol=2, frameon=False)
    ax.set_title("Straight-line vs road distance", loc="left", fontweight="bold")
    save(fig, path)


def chart_boxplot(res, path):
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bp = ax.boxplot([res[s].road_km.values for s in SCENARIO_ORDER], showfliers=False, patch_artist=True,
                    medianprops=dict(color="white", lw=2))
    cols = {"A1": "#334155", "A2": "#0f766e", "B": "#7c3aed", "C": "#ea580c", "D": "#2563eb"}
    for p, s in zip(bp["boxes"], SCENARIO_ORDER):
        p.set_facecolor(cols[s]); p.set_edgecolor(cols[s])
    ax.set_xticks(range(1, 6)); ax.set_xticklabels(SCENARIO_ORDER)
    ax.set_ylabel("Road distance to assigned FSTP (km)")
    ax.set_title("Distribution of trip road distances", loc="left", fontweight="bold")
    save(fig, path)


def chart_circuity(res, path):
    cols = {"A1": "#334155", "A2": "#0f766e", "B": "#7c3aed", "C": "#ea580c", "D": "#2563eb"}
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    for s in SCENARIO_ORDER:
        ax.hist(res[s].circuity.dropna().clip(upper=4), bins=60, histtype="step", density=True, lw=1.8,
                color=cols[s], label=s)
    ax.axvline(1, c=MUTED, ls=":", lw=1)
    ax.set_xlabel("Circuity ratio (road km / linear km), clipped at 4"); ax.set_ylabel("Density")
    ax.legend(frameon=False); ax.set_title("Circuity ratios by scenario", loc="left", fontweight="bold")
    save(fig, path)


def chart_share(t, path):
    fig, ax = plt.subplots(figsize=(8.5, 4.8)); bottom = np.zeros(len(t))
    for f in FACILITIES:
        col = f"Share % {f}"
        if col in t:
            ax.bar(t.Scenario, t[col], bottom=bottom, label=f, color=COLORS[f]); bottom += t[col].values
    ax.set_ylabel("Share of trips (%)"); ax.legend(frameon=False, bbox_to_anchor=(1.01, 1), loc="upper left")
    ax.set_title("Catchment share by FSTP", loc="left", fontweight="bold")
    save(fig, path)


def chart_vkt(t, path):
    cols = {"A1": "#334155", "A2": "#0f766e", "B": "#7c3aed", "C": "#ea580c", "D": "#2563eb"}
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bars = ax.bar(t.Scenario, t["VKT % vs A1"], color=[cols[s] for s in t.Scenario])
    lo = min(t["VKT % vs A1"].min(), 0); ax.set_ylim(lo * 1.15 - 2, 5)
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h + (.4 if h >= 0 else -1.8), f"{h:+.1f}%", ha="center", fontsize=9)
    ax.axhline(0, c=INK, lw=.8); ax.set_ylabel("Fleet VKT change vs A1 (%)")
    ax.set_title("Fleet vehicle-kilometres travelled vs observed 2015", loc="left", fontweight="bold")
    save(fig, path)


def chart_minutes(t, path):
    fig, ax = plt.subplots(figsize=(9, 5)); x = np.arange(len(t)); w = .26
    cols = ["Mean drive min"] + [f"Mean drive min x{m}" for m in CONGESTION_MULTIPLIERS[1:]]
    labs = [f"x{m:g} traffic" for m in CONGESTION_MULTIPLIERS]; shades = ["#93c5fd", "#3b82f6", "#1e3a8a"]
    for i, (c, l, s) in enumerate(zip(cols, labs, shades)):
        ax.bar(x + (i - 1) * w, t[c], w, label=l, color=s)
    ax.set_ylim(0, t[cols[-1]].max() * 1.2)
    ax.set_xticks(x); ax.set_xticklabels(t.Scenario); ax.set_ylabel("Mean one-way drive time (min)")
    ax.legend(frameon=False, loc="upper right", ncol=3)
    ax.set_title("Drive time with congestion sensitivity", loc="left", fontweight="bold")
    save(fig, path)


def chart_bypass_scatter(res, byp, path):
    a1, a2 = res["A1"], res["A2"]; fig, ax = plt.subplots(figsize=(6.5, 6))
    ax.scatter(a2.road_km[~byp], a1.road_km[~byp], s=7, c=BLUE, alpha=.5, label="Went to nearest plant")
    ax.scatter(a2.road_km[byp], a1.road_km[byp], s=10, c=RED, alpha=.8, label="Bypassed nearer plant")
    lim = max(a1.road_km.max(), a2.road_km.max()); ax.plot([0, lim], [0, lim], c=INK, ls="--", lw=.8)
    ax.set_xlabel("A2 optimal road distance (km)"); ax.set_ylabel("A1 observed road distance (km)")
    ax.set_aspect("equal"); ax.legend(frameon=False, markerscale=2, loc="upper left")
    ax.set_title("Observed vs optimal trip distance", loc="left", fontweight="bold")
    save(fig, path)


def chart_excess_hist(byp, ex_km, path):
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    if byp.any():
        ax.hist(ex_km[byp], bins=50, color=RED)
        ax.axvline(ex_km[byp].mean(), c=INK, ls="--", lw=1)
        ax.text(ex_km[byp].mean(), ax.get_ylim()[1] * .92, f"  mean {ex_km[byp].mean():.2f} km", fontsize=9)
    ax.set_xlabel("Extra road km per bypassed trip (A1 \u2212 A2)"); ax.set_ylabel("Trips")
    ax.set_title(f"Excess distance on bypassed trips ({byp.mean() * 100:.1f}% of trips)", loc="left", fontweight="bold")
    save(fig, path)


def chart_bypass_rate(bt, path):
    d = bt[bt["Recorded plant"] != "All"]; fig, ax = plt.subplots(figsize=(6.5, 4.6))
    bars = ax.bar(d["Recorded plant"], d["Bypass rate %"], color=[COLORS[p] for p in d["Recorded plant"]])
    for b, (_, r) in zip(bars, d.iterrows()):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + .5,
                f"{r['Bypass rate %']:.1f}%\n({int(r['Bypassed']):,} of {int(r['Trips']):,})", ha="center", fontsize=9)
    ax.set_ylabel("% of trips that bypassed a nearer plant"); ax.set_ylim(0, max(d["Bypass rate %"].max() * 1.3, 5))
    ax.set_title("Bypass rate by recorded plant", loc="left", fontweight="bold")
    save(fig, path)


# ----------------------------------------------------------------------------
# 8. EXPORTS
# ----------------------------------------------------------------------------
def export_tables_geo(df, res, table, bt, out, snap_km):
    tabs, geo_dir = out / "tables", out / "geojson"
    table.round(3).to_csv(tabs / "scenario_comparison.csv", index=False)
    bt.round(3).to_csv(tabs / "bypass_summary.csv", index=False)
    allg = pd.DataFrame({"fid": df.fid.values, "plant_recorded": df.plant_clean.values, "snap_km": np.round(snap_km, 3)})
    pts = gpd.points_from_xy(df.lon, df.lat)
    for s in SCENARIO_ORDER:
        r = res[s]
        one = pd.DataFrame({"fid": df.fid.values, "lat": df.lat.values, "lon": df.lon.values,
                            "plant_recorded": df.plant_clean.values, "fstp": r.fstp.values,
                            "road_km": r.road_km.round(3).values, "road_min": r.road_min.round(2).values,
                            "lin_km": r.lin_km.round(3).values, "circuity": r.circuity.round(3).values})
        one.to_csv(tabs / f"trips_{s}.csv", index=False)
        table[table.Scenario == s].round(3).to_csv(tabs / f"summary_{s}.csv", index=False)
        gpd.GeoDataFrame(one, geometry=pts, crs="EPSG:4326").to_file(geo_dir / f"trips_{s}.geojson", driver="GeoJSON")
        allg[f"{s}_fstp"] = r.fstp.values; allg[f"{s}_km"] = r.road_km.round(3).values
        allg[f"{s}_min"] = r.road_min.round(2).values; allg[f"{s}_circ"] = r.circuity.round(3).values
    allg["bypassed_A1"] = res["A1"].fstp.values != res["A2"].fstp.values
    gpd.GeoDataFrame(allg, geometry=pts, crs="EPSG:4326").to_file(geo_dir / "trips_all_scenarios.geojson", driver="GeoJSON")
    fac = pd.DataFrame([{"name": k, "lat": v[0], "lon": v[1],
                         **{f"active_{s}": k in ACTIVE[s] for s in SCENARIO_ORDER}} for k, v in FACILITIES.items()])
    gpd.GeoDataFrame(fac, geometry=gpd.points_from_xy(fac.lon, fac.lat), crs="EPSG:4326").to_file(
        geo_dir / "facilities.geojson", driver="GeoJSON")
    summary = {"meta": {"n_trips": int(len(df)), "benchmark": {"citation": CITE, "reference": CITE_FULL,
                                                                 "linear_mean_km_existing": 6.4, "linear_mean_km_projected": 5.4},
                        "speeds_kph": SPEEDS_KPH, "congestion_multipliers": CONGESTION_MULTIPLIERS,
                        "cost_params": dict(round_trip=ROUND_TRIP_FACTOR, fuel_l_100km=FUEL_L_PER_100KM,
                                            fuel_ugx_l=FUEL_PRICE_UGX_PER_L, other_ugx_km=OTHER_COST_UGX_PER_KM,
                                            ugx_per_usd=UGX_PER_USD)},
               "facilities": {k: {"lat": v[0], "lon": v[1]} for k, v in FACILITIES.items()},
               "scenario_facilities": ACTIVE,
               "table": json.loads(table.round(3).to_json(orient="records")),
               "bypass": json.loads(bt.round(3).to_json(orient="records"))}
    (out / "scenario_summary.json").write_text(json.dumps(summary, indent=2))


# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="trips.xlsx")
    ap.add_argument("--outdir", default="outputs")
    ap.add_argument("--graph-cache", default="gkma_drive.graphml")
    ap.add_argument("--refresh-graph", action="store_true", help="force a fresh OSM download")
    ap.add_argument("--boundary-dir", default="boundaries")
    ap.add_argument("--gkma-boundary", default=None, help="optional official GKMA boundary file (geojson/shp/gpkg)")
    ap.add_argument("--basemap", default="street", choices=["street", "topo", "gray", "none"],
                    help="street/topo have blue water; gray is neutral; none = no tiles")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    out = Path(a.outdir)
    for sub in ("maps", "charts", "bypass", "tables", "geojson"):
        (out / sub).mkdir(parents=True, exist_ok=True)

    df = clean_trips(Path(a.data), out / "tables")
    G = build_graph(Path(a.graph_cache), a.refresh_graph)
    nodes, snap_km = snap(G, df.lat.values, df.lon.values)
    far = snap_km > MAX_SNAP_KM
    log.info("Trips > %.1f km from nearest road node: %d", MAX_SNAP_KM, int(far.sum()))
    if DROP_FAR_SNAPS and far.any():
        df, nodes, snap_km = df[~far].reset_index(drop=True), nodes[~far], snap_km[~far]

    km, mins, fac_nodes = route_tables(G, nodes)
    res = build_scenarios(df, km, mins)
    ok = np.all([np.isfinite(res[s].road_km.values) & np.isfinite(res[s].road_min.values) for s in SCENARIO_ORDER], axis=0)
    log.info("Unroutable in at least one scenario (dropped): %d", int((~ok).sum()))
    df, snap_km, nodes = df[ok].reset_index(drop=True), snap_km[ok], nodes[ok]
    res = {s: r[ok].reset_index(drop=True) for s, r in res.items()}

    table = summarise(res)
    bt, byp, ex_km = bypass_table(res)
    export_tables_geo(df, res, table, bt, out, snap_km)
    with pd.option_context("display.width", 250, "display.max_columns", 50):
        print(table.round(2).T.to_string()); print(bt.round(2).to_string(index=False))

    kamp, gkma, gk_label = get_boundaries(Path(a.boundary_dir), a.gkma_boundary)
    geo = build_geo(df, kamp, gkma, gk_label, a.basemap)

    M, C, B = out / "maps", out / "charts", out / "bypass"
    rk = pd.concat([res[s].road_km for s in SCENARIO_ORDER]); cc = pd.concat([res[s].circuity for s in SCENARIO_ORDER]).dropna()
    kmax, cmax = float(rk.quantile(.95)), float(min(cc.quantile(.95), 3.5))     # shared colour scales
    for s in SCENARIO_ORDER:
        map_catchment(res[s], geo, s, M / f"catchment_{s}.png")
        map_values(res[s], geo, s, "road_km", "YlOrRd", 0, kmax, "Road distance to assigned FSTP (km)", M / f"road_km_{s}.png")
        map_values(res[s], geo, s, "circuity", "PuRd", 1, cmax, "Circuity ratio (road / linear)", M / f"circuity_{s}.png")
    map_bypass(res, geo, byp, M / "bypass_all.png")
    for p in BASE_PLANTS:
        map_bypass(res, geo, byp, M / f"bypass_recorded_{p}.png", only_plant=p)
    panel_catchment(res, geo, M / "panel_catchment_all.png")

    for sc in ROUTE_SCENARIOS:                                       # real road paths for sample pickups
        routes = build_routes(G, df, res[sc], nodes, fac_nodes, snap_km, sc)
        export_routes(routes, sc, out)
        map_routes(geo, routes, sc, M / f"routes_{sc}.png")
        for f in ACTIVE[sc]:
            map_routes(geo, routes, sc, M / f"routes_{sc}_{f}.png", facility=f)

    chart_linear_vs_road(table, C / "linear_vs_road.png"); chart_boxplot(res, C / "distance_boxplot.png")
    chart_circuity(res, C / "circuity_hist.png"); chart_share(table, C / "catchment_share.png")
    chart_vkt(table, C / "vkt_change.png"); chart_minutes(table, C / "drive_minutes.png")
    chart_bypass_scatter(res, byp, B / "bypass_scatter.png"); chart_excess_hist(byp, ex_km, B / "excess_hist.png")
    chart_bypass_rate(bt, B / "bypass_rate_by_plant.png")
    log.info("Done. Outputs in %s", out.resolve())


if __name__ == "__main__":
    main()
