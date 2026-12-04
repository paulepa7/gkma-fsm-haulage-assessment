# Road-network analysis of faecal sludge haulage in Greater Kampala Metropolitan Area (GKMA)

**Re-evaluating 2015 emptying trips using real drivable road network under current and planned treatment-plant scenarios**

[Key findings](#key-findings) · [Scenarios](#scenarios) · [Results tables](#results) · [Bypass analysis](#bypass) · [How to reproduce](#reproduce) · [Data & citation](#data-citation) · [License](#license)

This work builds on a study by [Schoebitz et al. (2017)](https://doi.org/10.3390/su9020194)

---

## What this is

In 2015, GPS trackers on faecal-sludge trucks recorded 5,653 emptying events across Greater Kampala. Schoebitz et al. (2017) analysed service coverage and assesed the reduction in faecal sludge haulage distance using **straight-line (Euclidean) distances** based on a three plant configurationan adopted from the Kampala sanitation program report developed by Fichtner Water & Transportation in association with M&E Associates in 2008.

This repository re-runs the same trips on the **actual OpenStreetMap drivable network**. It quantifies:

- How much longer real road distances are than straight-line distances (circuity)
- How often trucks bypassed a nearer plant (and the extra kilometres that created)
- Fleet vehicle-kilometres (VKT) and estimated haulage cost under five plant configurations, from the observed 2015 pattern to a 2030 master-plan footprint target

The original GPS data are openly available (CC-BY) via the [openwashdata/fslogisticskampala](https://github.com/openwashdata/fslogisticskampala) package and the supplementary materials of the 2017 paper.

The drivable road network was downloaded from OpenStreetMap using the OSMnx Python library on 23rd November, 2026 for the GKMA bounding box, run in Google Colab, and saved as gkma_drive.graphml for reuse across scenarios.

---

## Key findings

- **5,509** cleaned trips analysed across **5 scenarios**.
- **Circuity is stable.** Mean road/straight-line ratio is 1.30 to 1.37 across scenarios, so roads are roughly 30 to 37 % longer than the straight line.
- **37.8 % of trips bypassed a nearer plant** in 2015. Lubigi-recorded trips had a 51.7 % bypass rate and account for about 87 % of the excess kilometres.
- **Routing every trip to the nearest of the two existing plants (A2)** cuts fleet VKT by 15.9 %, with no new infrastructure.
- **The vision of Schoebitz et al. (Scenario B)** cuts fleet VKT by about 26.8 %.
- **The approximate 2026 operating configuration (Scenario C)** gives the lowest distance and cost: −30 % VKT, and 54.5 % of trips in this scenario were under 5 km.
- **The 2030 master plan (D)** gives only −4.9 % VKT against scenario A1 , and is 11 % worse than simply routing to the nearest existing plant (A2). This raises the need to consider complementary decentralised collection arrangements, including faecal sludge transfer stations, alongside opportunities for expanding sewerage connections in suitable urban areas.

![Change in fleet vehicle-km relative to observed 2015 trips](docs/assets/figures/charts/vkt_change.png)

*Change in fleet vehicle-km against the observed 2015 trips (A1). Scenario C is lowest; D recovers most of the distance.*

![Blue: went to the nearest plant. Red: bypassed a nearer plant](docs/assets/figures/maps/bypass_all.png)

*Blue trips went to the nearest plant. Red trips bypassed a nearer one.*

| Metric | A1 (observed) | A2 (Routed to nearest plant) | B (Schoebitz et al. (2017) future vision) | C (2026 footprint) | D (2030 masterplan) |
|--------|---------------|-----------------------|----------------------|--------------------|---------------------|
| Mean road distance (km) | 8.21 | 6.90 | 6.00 | **5.74** | 7.80 |
| Median road distance (km) | 7.05 | 5.90 | 4.97 | **4.82** | 7.1 |
| Mean drive time (min) | 15.5 | 13.3 | 13.4 | **12.0** | 15.6 |
| Fleet VKT one-way (km) | 45,233 | 38,042 | 33,090 | **31,643** | 43,014 |
| VKT change vs A1 | — | −16 % | −27 % | **−30 %** | −4.9 % |
| Est. haulage cost (USD) | 72,274 | 60,786 | 52,873 | **50,560** | 68,730 |

---

## Scenarios

| Code | Description | Active plants |
|------|-------------|---------------|
| **A1** | Observed 2015 assignments | Lubigi, Bugolobi |
| **A2** | Same two plants, each trip routed to the nearer one | Lubigi, Bugolobi |
| **B** | Future vision from Schoebitz et al. (2017) | Lubigi, Kinawataka, Nalukolongo |
| **C** | Approximate 2026 operational configuration | Lubigi, Bugolobi, Nalukolongo, Busukuma |
| **D** | 2030 Greater Kampala master-plan configuration | Lubigi, Nalukolongo, Busukuma, Kajjansi, Mukono-Katikolo |

Plant coordinates and scenario definitions are hard-coded in `code/gkma_fsm_4scenarios_v5.py` and can be edited there.

**Note:** In the Greater Kampala master plan, Bugolobi is expected to become a wastewater treatment plant, with no faecal sludge delivered there. The 2008 Kampala sanitation programme had considered Kinawataka as the site of an FSTP for eastern Kampala. A wastewater screening and grit removal facility was built there instead, so another site was needed, and the idea of an FSTP at Mukono-Katikolo was adopted.

---

### FSTP Catchment shares

| Plant              | A1    | A2    | B     | C     | D     |
|--------------------|-------|-------|-------|-------|-------|
| Lubigi             | 61.0 %| 35.7 %| 27.0 %| 21.3 %| 49.1 %|
| Bugolobi           | 39.0 %| 64.3 %| 0.00 %| 46.9 %| —     |
| Nalukolongo        | —     | —     | 40.2 %| 30.6 %| 40.7 %|
| Kinawataka         | —     | —     | 32.8 %| —     | —     |
| Busukuma           | —     | —     | —     | 1.2 % | 1.6 % |
| Kajjansi           | —     | —     | —     | —     | 2.7 % |
| Mukono-Katikolo    | —     | —     | —     | —     | 5.9 % |

![Share of trips handled by each plant, by scenario](docs/assets/figures/charts/catchment_share.png)

![Scenario A1 catchments](docs/assets/figures/maps/catchment_a1.png)

*Each point is one emptying trip, coloured by the plant it is assigned to.*

![Scenario A2 catchments](docs/assets/figures/maps/catchment_a2.png)

*Each point is one emptying trip, coloured by the plant it is assigned to.*

![Scenario B catchments](docs/assets/figures/maps/catchment_b.png)

*Each point is one emptying trip, coloured by the plant it is assigned to.*

![Scenario C catchments](docs/assets/figures/maps/catchment_c.png)

*Each point is one emptying trip, coloured by the plant it is assigned to.*

![Scenario D catchments](docs/assets/figures/maps/catchment_d.png?v=2)

*Scenario D. With Bugolobi retired, most trips fall to Lubigi and Nalukolongo, and the new plants serve few trips.*

## Results

### Scenario comparison (full table)

See [`results/tables/scenario_comparison.csv`](results/tables/scenario_comparison.csv) or the human-readable digest below.

<details>
<summary>Click to expand full summary table</summary>

```
Scenario                          A1            A2             B             C             D
N trips                         5509          5509          5509          5509          5509
Linear mean km                  6.53          5.44          4.83          4.55          6.22
Linear median km                5.49          4.56          3.95          3.74          5.87
Road mean km                    8.21           6.9          6.01          5.74          7.81
Road median km                  7.05           5.9          4.97          4.82           7.1
Road Q1 km                      4.79          4.35          3.34          3.43          4.11
Road Q3 km                      9.89          7.96          7.31          6.53         10.99
Road IQR km                      5.1          3.61          3.97           3.1          6.88
Mean circuity                   1.36          1.37          1.31          1.34           1.3
Median circuity                 1.27          1.29          1.24          1.25          1.26
Mean drive min                 15.47          13.3         13.38         12.01         15.62
Median drive min               13.33         11.61         11.64         10.39         13.41
Mean drive min x1.5             23.2         19.94         20.08         18.02         23.43
Mean drive min x2.0            30.93         26.59         26.77         24.02         31.24
Fleet VKT one-way km        45232.51      38042.38      33090.43      31642.96      43014.75
Fleet VKT round-trip km     90465.02      76084.76      66180.86      63285.92      86029.49
VKT % vs A1                      0.0         -15.9        -26.84        -30.04          -4.9
VKT % vs A2                     18.9           0.0        -13.02        -16.82         13.07
Est. haulage cost UGX    267414613.3  224906540.35  195630624.83  187073194.16  254303185.14
Est. haulage cost USD       72274.22      60785.55      52873.14      50560.32      68730.59
```

</details>

### Distance distributions

| Scenario | p10 (km) | p90 (km) | max (km) | % > 10 km | % < 5 km | circuity p90 | % circuity > 1.5 |
|----------|----------|----------|----------|-----------|----------|--------------|------------------|
| A1       | 3.05     | 14.38    | 45.98    | 24.6 %    | 27.2 %   | 1.66         | 18.0 %           |
| A2       | 2.81     | 10.77    | 45.98    | 12.6 %    | 36.3 %   | 1.72         | 20.3 %           |
| B        | 2.30     | 9.94     | 41.74    | 9.9 %     | 50.1 %   | 1.66         | 19.4 %           |
| C        | 2.12     | 9.83     | 36.90    | 9.7 %     | 54.5 %   | 1.74         | 21.1 %           |
| D        | 2.55     | 14.16    | 36.90    | 31.6 %    | 34.9 %   | 1.62         | 16.4 %           |

---

## Bypass analysis (A1 vs A2)

37.8 % of the 5,509 trips went to the farther of the two existing plants.

| Recorded plant | Trips | Bypassed | Bypass rate | Mean excess km | Total excess km | Mean excess min |
|----------------|-------|----------|-------------|----------------|-----------------|-----------------|
| **All**        | 5,509 | 2,080    | **37.8 %**  | 3.46           | 7,190           | 5.8             |
| Lubigi         | 3,360 | 1,736    | **51.7 %**  | 3.61           | 6,274           | 5.7             |
| Bugolobi       | 2,149 | 344      | 16.0 %      | 2.66           | 916             | 5.8             |

- No vehicle used both plants which makes the fleets appear plant-loyal. However, this is because the trucks were designated to the respective plants.

Per-trip savings relative to A1:

| Scenario | % of trips improved | Mean saving (improved trips) | Mean saving (all trips) | Mean minutes saved |
|----------|---------------------|------------------------------|-------------------------|--------------------|
| A2       | 37.7 %              | 3.46 km                      | 1.31 km                 | 2.2                |
| B        | 63.0 %              | 4.18 km                      | 2.20 km                 | 2.1                |
| C        | 53.0 %              | 4.65 km                      | 2.47 km                 | 3.5                |
| D        | 44.6 %              | 4.93 km                      | 0.40 km                 | -0.2               |

---
## Figures

<sub>Click any image for the full-resolution version.</sub>

### Highlights

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_all.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/bypass_all.png" alt="Blue: went to the nearest plant. Red: bypassed a nearer plant" width="100%"></a><br><sub>Blue: went to the nearest plant. Red: bypassed a nearer plant</sub></td></tr></table>

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/linear_vs_road.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/linear_vs_road.png" alt="Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark" width="100%"></a><br><sub>Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark</sub></td></tr></table>

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/vkt_change.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/vkt_change.png" alt="Change in fleet vehicle-km relative to observed 2015 trips (A1)" width="100%"></a><br><sub>Change in fleet vehicle-km relative to observed 2015 trips (A1)</sub></td></tr></table>

### Catchments by scenario

Each point is one emptying trip, coloured by the plant it is assigned to.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_A1.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/catchment_a1.png" alt="Scenario A1: Observed 2015 assignments (Lubigi & Bugolobi)" width="100%"></a><br><sub>Scenario A1: Observed 2015 assignments (Lubigi & Bugolobi)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_A2.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/catchment_a2.png" alt="Scenario A2: Optimal routing to existing plants" width="100%"></a><br><sub>Scenario A2: Optimal routing to existing plants</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_b.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/catchment_b.png" alt="Scenario B: Schoebitz et al. (2017) future vision (3 plants)" width="100%"></a><br><sub>Scenario B: Schoebitz et al. (2017) future vision (3 plants)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_C.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/catchment_c.png" alt="Scenario C: Approximate 2026 operational footprint (4 plants)" width="100%"></a><br><sub>Scenario C: Approximate 2026 operational footprint (4 plants)</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_d.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/catchment_d.png" alt="Scenario D: 2030 Greater Kampala master-plan footprint (5 plants)" width="100%"></a><br><sub>Scenario D: 2030 Greater Kampala master-plan footprint (5 plants)</sub></td><td width="50%"></td></tr></table>

### Real road routes for sample pickups

Solid lines are shortest paths on the OpenStreetMap drivable network; dotted lines are straight-line distances.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_a1.png" alt="Scenario A1: All sample pickups on real roads (solid) vs straight line (dotted)" width="100%"></a><br><sub>Scenario A1: All sample pickups on real roads (solid) vs straight line (dotted)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1_Bugolobi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_a1_bugolobi.png" alt="Scenario A1: Sample pickups routed to Bugolobi" width="100%"></a><br><sub>Scenario A1: Sample pickups routed to Bugolobi</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1_Lubigi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_a1_lubigi.png" alt="Scenario A1: Sample pickups routed to Lubigi" width="100%"></a><br><sub>Scenario A1: Sample pickups routed to Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_b.png" alt="Scenario B: All sample pickups routed on real roads" width="100%"></a><br><sub>Scenario B: All sample pickups routed on real roads</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Bugolobi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_b_bugolobi.png" alt="Scenario B: Sample pickups routed to Bugolobi" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Bugolobi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Kinawataka.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_b_kinawataka.png" alt="Scenario B: Sample pickups routed to Kinawataka" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Kinawataka</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Lubigi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_b_lubigi.png" alt="Scenario B: Sample pickups routed to Lubigi" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Nalukolongo.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/routes_b_nalukolongo.png" alt="Scenario B: Sample pickups routed to Nalukolongo" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Nalukolongo</sub></td></tr></table>

### Bypassed trips (A1 vs A2)

Trips that went to a farther plant than necessary in the observed 2015 data.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_rate_by_plant.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/bypass_rate_by_plant.png" alt="Share of trips at each recorded plant that bypassed a nearer one" width="100%"></a><br><sub>Share of trips at each recorded plant that bypassed a nearer one</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_recorded_Bugolobi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/bypass_recorded_bugolobi.png" alt="Bypassed trips recorded at Bugolobi" width="100%"></a><br><sub>Bypassed trips recorded at Bugolobi</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_recorded_Lubigi.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/maps/bypass_recorded_lubigi.png" alt="Bypassed trips recorded at Lubigi" width="100%"></a><br><sub>Bypassed trips recorded at Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_scatter.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/bypass_scatter.png" alt="Observed vs optimal road distance per trip" width="100%"></a><br><sub>Observed vs optimal road distance per trip</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/excess_hist.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/excess_hist.png" alt="Extra road kilometres on bypassed trips" width="100%"></a><br><sub>Extra road kilometres on bypassed trips</sub></td><td width="50%"></td></tr></table>

### Distance, circuity, time and load

Scenario comparisons.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/catchment_share.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/catchment_share.png" alt="Share of trips handled by each plant, by scenario" width="100%"></a><br><sub>Share of trips handled by each plant, by scenario</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/circuity_hist.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/circuity_hist.png" alt="Circuity (road / straight-line) by scenario" width="100%"></a><br><sub>Circuity (road / straight-line) by scenario</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/distance_boxplot.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/distance_boxplot.png" alt="Distribution of trip road distances by scenario" width="100%"></a><br><sub>Distribution of trip road distances by scenario</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/drive_minutes.png"><img src="https://raw.githubusercontent.com/paulepa7/gkma-fsm-haulage-assessment/main/docs/assets/figures/charts/drive_minutes.png" alt="Drive time at free-flow speeds and with x1.5 / x2 traffic" width="100%"></a><br><sub>Drive time at free-flow speeds and with x1.5 / x2 traffic</sub></td></tr></table>

---

## How to reproduce

### Requirements

```bash
pip install osmnx contextily geopandas networkx matplotlib pandas openpyxl pyproj shapely
```

(Or use the exact environment you ran the original analysis in.)

### Data

The original trip file is the open `trips.xlsx` / `trips.csv` from:

- [openwashdata/fslogisticskampala](https://github.com/openwashdata/fslogisticskampala) (recommended)
- Supplementary material of Schoebitz et al. (2017)

Place it as `trips.xlsx` (or edit the `--data` argument).

### Run

```bash
python code/gkma_fsm_4scenarios_v3.py \
  --data trips.xlsx \
  --outdir results \
  --graph-cache gkma_drive.graphml \
  --basemap street
```

First run downloads and caches the OSM drive network for the GKMA bounding box (several minutes). Subsequent runs load the cache instantly.

Outputs land in:

```
results/
  maps/          catchment_*, road_km_*, circuity_*, bypass_*, routes_*
  charts/        linear_vs_road, distance_boxplot, …
  bypass/        bypass_scatter, excess_hist, …
  tables/        scenario_comparison.csv, bypass_summary.csv, trips_*.csv, …
  geojson/       trips_*.geojson, facilities.geojson, routes_*.geojson
  scenario_summary.json
```

## Data & citation

### Source data

Schoebitz, L., Bischoff, F., Lohri, C. R., Niwagaba, C. B., Siber, R., & Strande, L. (2017).  
*GIS analysis and optimisation of faecal sludge logistics at city-wide scale in Kampala, Uganda.*  
Sustainability, 9(2), 194. https://doi.org/10.3390/su9020194  

Data package (CC-BY):  
https://github.com/openwashdata/fslogisticskampala  

### This analysis

If you use the code, tables or derived results, please cite both the original paper and this repository:

```
Edwin Paul Kyabaggu (2026). Road-network analysis of faecal sludge haulage in Greater Kampala Metropolitan Area: comparing observed 2015 trips with alternative treatment plant configurations.
https://github.com/paulepa7/gkma-fsm-haulage-assessment
```


### Cost parameters used

| Parameter                    | Value          |
|-----------------------------|----------------|
| Round-trip factor           | 2.0            |
| Fuel consumption            | 28 L / 100 km  |
| Fuel price                  | 5,200 UGX / L  |
| Other operating cost        | 1,500 UGX / km |
| Exchange rate               | 3,700 UGX / USD|


---

## License

- **Code**: MIT (see `LICENSE`)
- **Derived tables & figures**: CC-BY 4.0 
- **Original GPS data**: CC-BY 4.0 (openwashdata / Eawag)

You are free to reuse, adapt and republish with attribution.

---

## Repository layout

```
gkma-fsm-haulage/
├── README.md                 ← this file (landing page)
├── LICENSE
├── code/
│   └── gkma_fsm_4scenarios_v3.py
├── results/
│   ├── summary_digest.txt
│   ├── tables/               ← CSVs ready for further analysis
│   └── figures/              ← drop maps & charts here
├── data/                     ← optional local copy of trips.xlsx (gitignored if large)
└── docs/                     ← optional GitHub Pages source
```

---

*Built with OSMnx + NetworkX on the OpenStreetMap road network. Benchmark against Schoebitz et al. (2017).*
