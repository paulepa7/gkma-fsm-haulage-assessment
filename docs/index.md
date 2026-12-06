# Road-network analysis of faecal sludge haulage in Greater Kampala Metropolitan Area

**Re-evaluating 2015 emptying trips using the real drivable road network under current and planned treatment-plant scenarios**

[Key findings](#key-findings) · [Scenarios](#scenarios) · [Results](#results) · [License](#license)


This work builds on the study by [Schoebitz et al. (2017)](https://doi.org/10.3390/su9020194).

---

## What this is

In 2015, GPS trackers on faecal-sludge emptying trucks recorded 5,653 emptying events across Greater Kampala that delivered sludge to the Lubigi and Bugolobi faecal sludge treatment plants (FSTPs). Schoebitz et al. (2017) analysed service coverage and the potential reduction in haulage distance using **straight-line (Euclidean) distances** under a three-plant configuration taken from the 2008 Kampala sanitation programme.

This repository re-runs the same trips on the **actual OpenStreetMap drivable road network** under five FSTP configuration scenarios. It quantifies:

- How much longer real road distances are than straight-line distances (circuity)
- How often trucks bypassed a nearer plant (and the extra kilometres that created)
- Fleet vehicle-kilometres (VKT) and estimated haulage cost under five plant configurations, from the observed 2015 pattern to a 2030 master-plan footprint

The original GPS data are openly available (CC-BY) via the [openwashdata/fslogisticskampala](https://github.com/openwashdata/fslogisticskampala) package and the supplementary materials of the 2017 paper.

The drivable road network was downloaded from OpenStreetMap with OSMnx (23rd November 2026) for the GKMA bounding box and saved as `gkma_drive.graphml` for reuse across scenarios.

---

## Key findings

- **5,509** emptying trips happened within the Greater Kampala Metropolitan Area and were analysed across **5 scenarios**.
- **Circuity is stable.** Mean road / straight-line ratio is 1.30–1.37 across scenarios (roads are roughly 30–37 % longer than the straight line).
- **37.8 % of trips bypassed a nearer plant** in 2015. Lubigi-recorded trips had a 51.7 % bypass rate and account for ~87 % of the excess kilometres.
- **Routing every trip to the nearest of the two existing plants (A2)** cuts fleet VKT by 15.9 % with no new infrastructure.
- **The vision of Schoebitz et al. (Scenario B)** having FSTPs in Lubigi, Nakukolongo and Kinawataka cuts fleet VKT by about 26.8 %.
- **The approximate 2026 operating configuration (Scenario C)**, comprising the original Lubigi and Bugolobi FSTPs alongside the additional Nalukolongo and Busukuma FSTPs, delivers the best overall haulage performance. It records the lowest mean road distance (5.74 km), the lowest estimated haulage cost (UGX 187.1 million) and a 30.0% reduction in one-way fleet vehicle-kilometres (VKT) relative to the recorded 2015 disposal assignments (A1). It should also be noted that about 54.5% of trips are within 5 km of their assigned facility. The allocation results show that Bugolobi receives the largest share of trips (46.9%), while Nalukolongo handles 30.6%, making it the most significant of the additional facilities. This modelled configuration highlights how strategically locating planned FSTPs can improve haulage efficiency within GKMA.
- **The 2030 master plan (Scenario D)**, comprising Lubigi, Nalukolongo, Busukuma, Kajjansi and Mukono-Katikolo, performs less favourably than the approximate 2026 operating configuration. The mean road distance increases from 5.74 km to 7.81 km, while one-way fleet VKT increases by approximately 36.0% and estimated haulage costs rise from UGX 187.1 million to UGX 254.3 million. Although Scenario D achieves a 4.9% reduction in VKT relative to the recorded 2015 disposal assignments (A1), it results in 13.1% higher VKT than assigning trips to the nearest of the two original facilities (A2). The results raise questions about whether the proposed master plan configuration without FS delivery to Bugolobi will improve haulage efficiency over the current 2026 operational arrangement. They also point to the need to consider complementary decentralised collection arrangements, particularly strategically located faecal sludge transfer stations, alongside opportunities to expand sewerage connections in suitable urban areas.

![Linear Distance vs Road Distance](assets/figures/charts/linear_vs_road.png)

*Real road distances are longer than Euclidean distances, as expected.*

![Change in fleet vehicle-km relative to observed 2015 trips](assets/figures/charts/vkt_change.png)

*Change in fleet vehicle-km against the observed 2015 trips (A1). Scenario C is lowest; D recovers most of the distance.*

![Blue: went to the nearest plant. Red: bypassed a nearer plant](assets/figures/maps/bypass_all.png)

*Blue trips went to the nearest plant. Red trips bypassed a nearer one.*

---

## Overview of modelled results

| Metric                        | A1 (observed) | A2 (nearest plant) | B (Schoebitz vision) | C (2026 footprint) | D (2030 masterplan) |
|-------------------------------|---------------|--------------------|----------------------|--------------------|---------------------|
| Mean road distance (km)       | 8.21          | 6.90               | 6.00                 | **5.74**           | 7.80                |
| Median road distance (km)     | 7.05          | 5.90               | 4.97                 | **4.82**           | 7.1                 |
| Mean drive time (min)         | 15.5          | 13.3               | 13.4                 | **12.0**           | 15.6                |
| Fleet VKT one-way (km)        | 45,233        | 38,042             | 33,090               | **31,643**         | 43,014              |
| VKT change vs A1              | —             | −16 %              | −27 %                | **−30 %**          | −4.9 %              |
| Est. haulage cost (USD)       | 72,274        | 60,786             | 52,873               | **50,560**         | 68,730              |

---

## Scenarios

| Code | Description                                      | Active plants                                      |
|------|--------------------------------------------------|----------------------------------------------------|
| **A1** | Observed 2015 assignments                      | Lubigi, Bugolobi                                   |
| **A2** | Same two plants, each trip to the nearer one   | Lubigi, Bugolobi                                   |
| **B**  | Future vision from Schoebitz et al. (2017)     | Lubigi, Kinawataka, Nalukolongo                    |
| **C**  | Approximate 2026 operational configuration     | Lubigi, Bugolobi, Nalukolongo, Busukuma            |
| **D**  | 2030 Greater Kampala master-plan configuration | Lubigi, Nalukolongo, Busukuma, Kajjansi, Mukono-Katikolo |

Plant coordinates and scenario definitions are hard-coded in `code/gkma_fsm_4scenarios_v5.py` and can be edited there.

**Note:** In the Greater Kampala master plan, Bugolobi is expected to become a wastewater treatment plant (no faecal sludge). The 2008 programme had considered Kinawataka; a screening/grit facility was built there instead, and Mukono-Katikolo was later adopted.

### FSTP catchment shares

| Plant            | A1     | A2     | B      | C      | D      |
|------------------|--------|--------|--------|--------|--------|
| Lubigi           | 61.0 % | 35.7 % | 27.0 % | 21.3 % | 49.1 % |
| Bugolobi         | 39.0 % | 64.3 % | —      | 46.9 % | —      |
| Nalukolongo      | —      | —      | 40.2 % | 30.6 % | 40.7 % |
| Kinawataka       | —      | —      | 32.8 % | —      | —      |
| Busukuma         | —      | —      | —      | 1.2 %  | 1.6 %  |
| Kajjansi         | —      | —      | —      | —      | 2.7 %  |
| Mukono-Katikolo  | —      | —      | —      | —      | 5.9 %  |

![Share of trips handled by each plant, by scenario](assets/figures/charts/catchment_share.png)

![Scenario A1 catchments](assets/figures/maps/catchment_a1.png)  
*Each point is one emptying trip, coloured by the plant it is assigned to.*

![Scenario A2 catchments](assets/figures/maps/catchment_a2.png)

![Scenario B catchments](assets/figures/maps/catchment_b.png)

![Scenario C catchments](assets/figures/maps/catchment_c.png)

![Scenario D catchments](assets/figures/maps/catchment_d.png)  
*With Bugolobi retired, most trips fall to Lubigi and Nalukolongo; the new plants serve few trips.*

---

## Results

### Scenario comparison (full table)

See [`results/tables/scenario_comparison.csv`](../results/tables/scenario_comparison.csv) or expand the digest below.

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

No vehicle used both plants (fleets appear plant-loyal), consistent with trucks being designated to specific plants.

**Per-trip savings relative to A1**

| Scenario | % of trips improved | Mean saving (improved trips) | Mean saving (all trips) | Mean minutes saved |
|----------|---------------------|------------------------------|-------------------------|--------------------|
| A2       | 37.7 %              | 3.46 km                      | 1.31 km                 | 2.2                |
| B        | 63.0 %              | 4.18 km                      | 2.20 km                 | 2.1                |
| C        | 53.0 %              | 4.65 km                      | 2.47 km                 | 3.5                |
| D        | 44.6 %              | 4.93 km                      | 0.40 km                 | −0.2               |

---

## Figures

### Real road routes for sample pickups

Solid lines = shortest paths on the OpenStreetMap drivable network; dotted lines = straight-line distances.

![Scenario A1: all sample pickups](assets/figures/maps/routes_a1.png)  
*Scenario A1 – all sample pickups on real roads (solid) vs straight line (dotted).*

![Scenario A1 – Bugolobi](assets/figures/maps/routes_a1_bugolobi.png)  
*Sample pickups routed to Bugolobi.*

![Scenario A1 – Lubigi](assets/figures/maps/routes_a1_lubigi.png)  
*Sample pickups routed to Lubigi.*

![Scenario B – all sample pickups](assets/figures/maps/routes_b.png)  
*Scenario B – all sample pickups on real roads.*

![Scenario B – Kinawataka](assets/figures/maps/routes_b_kinawataka.png)

![Scenario B – Nalukolongo](assets/figures/maps/routes_b_nalukolongo.png)

### Bypassed trips (A1 vs A2)

![Bypassed trips recorded at Bugolobi](assets/figures/maps/bypass_recorded_bugolobi.png)

![Bypassed trips recorded at Lubigi](assets/figures/maps/bypass_recorded_lubigi.png)

### Distance, circuity, time and load

|  |  |
|--|--|
| ![Catchment share](assets/figures/charts/catchment_share.png)<br>*Share of trips by plant* | ![Circuity histogram](assets/figures/charts/circuity_hist.png)<br>*Circuity (road / straight-line)* |
| ![Distance boxplot](assets/figures/charts/distance_boxplot.png)<br>*Road distance distributions* | ![Drive minutes](assets/figures/charts/drive_minutes.png)<br>*Drive time (free-flow and with traffic factors)* |

---

## Limitations

- 2015 emptying trips data is reused for 2026 and 2030. Trip locations are the 2015 emptying events. Population growth and changes in service coverage are not modelled.
- Plant capacity is not modelled: Each trip goes to the nearest active plant regardless of throughput limits or queuing.
- Free-flow speeds: Drive times use free-flow road speeds. x1.5 and x2.0 traffic multipliers are reported as sensitivities, not measurements.
- Present-day road network: The current OpenStreetMap network is applied to 2015 trips, so roads built after 2015 are available to all scenarios.
- A Simple cost model has been adopted: Cost includes fuel and a per-km operating cost only obtained from existing literature abour faecal sludge haulage business models. Labour, tipping fees, and capital costs of new plants are excluded.
- Scenarios C and D are approximate and the plant sets adopted therein are best estimates of the 2026 operating and 2030 master-plan configurations. The location coordinates are editable in the script incase more accurate data is obtained.

---

## How to reproduce

### Requirements

```bash
pip install osmnx contextily geopandas networkx matplotlib pandas openpyxl pyproj shapely
```

### Data

Original trip file (`trips.xlsx` / `trips.csv`) from:

- [openwashdata/fslogisticskampala](https://github.com/openwashdata/fslogisticskampala) (recommended)
- Supplementary material of Schoebitz et al. (2017)

Place it as `trips.xlsx` .

### Run

```bash
python code/gkma_fsm_4scenarios_v3.py \
  --data trips.xlsx \
  --outdir results \
  --graph-cache gkma_drive.graphml \
  --basemap street
```

First run downloads and caches the OSM drive network for the GKMA bounding box ( this takes several minutes). Subsequent runs load the cache instantly.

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

---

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
Edwin Paul Kyabaggu (2026). Road-network analysis of faecal sludge haulage in Greater Kampala Metropolitan Area: comparing observed 2015 trips with alternative treatment plant scenarios.
https://github.com/paulepa7/gkma-fsm-haulage-assessment
```

### Cost parameters used

| Parameter              | Value          |
|------------------------|----------------|
| Round-trip factor      | 2.0            |
| Fuel consumption       | 28 L / 100 km  |
| Fuel price             | 5,200 UGX / L  |
| Other operating cost   | 1,500 UGX / km |
| Exchange rate          | 3,700 UGX / USD|

---

## License

- **Code**: MIT (see `LICENSE`)
- **Derived tables & figures**: CC-BY 4.0  
- **Original GPS data**: CC-BY 4.0 (openwashdata / Eawag)

You are free to reuse, adapt and republish with attribution.

---

*Built with OSMnx + NetworkX on the OpenStreetMap road network. Benchmark against Schoebitz et al. (2017).*
