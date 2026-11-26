# Figures

Drop the PNG (or SVG) outputs from the analysis script here, or your own designed versions.

### Suggested files (produced by `gkma_fsm_4scenarios_v3.py`)

**Maps** (`../maps/` in a full run, or copy selected ones here)

| File | Description |
|------|-------------|
| `catchment_A1.png` … `catchment_D.png` | Trip points coloured by assigned FSTP |
| `road_km_A1.png` … | Continuous road-distance colour scale |
| `circuity_A1.png` … | Circuity ratio |
| `bypass_all.png` | Observed trips that skipped the nearer plant |
| `bypass_recorded_Lubigi.png` / `_Bugolobi.png` | Same, filtered by recorded plant |
| `panel_catchment_all.png` | Six-panel overview of all scenarios |
| `routes_A1.png`, `routes_B.png` | Sample true road paths (4 pickups per plant) |
| `routes_*_Lubigi.png` etc. | Per-plant route close-ups |

**Charts**

| File | Description |
|------|-------------|
| `linear_vs_road.png` | Straight-line vs network mean distance |
| `distance_boxplot.png` | Road-distance distributions |
| `circuity_hist.png` | Circuity density by scenario |
| `catchment_share.png` | Stacked plant shares |
| `vkt_change.png` | Fleet VKT % change vs A1 |
| `drive_minutes.png` | Drive time under congestion multipliers |
| `bypass_scatter.png` | Observed vs optimal distance |
| `excess_hist.png` | Extra km on bypassed trips |
| `bypass_rate_by_plant.png` | Bypass % by recorded plant |

Once files are present you can reference them from the root README with:

```markdown
![Catchment A1](results/figures/catchment_A1.png)
```

or build a simple GitHub Pages site from the `docs/` folder.
