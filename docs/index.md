---
layout: default
title: Faecal Sludge Haulage · Greater Kampala
---

# Faecal Sludge Haulage in Greater Kampala

Re-evaluating the 2015 GPS emptying trips on the real OpenStreetMap road network under five treatment-plant scenarios.

This page mirrors the [repository README](https://github.com/paulepa7/gkma-fsm-haulage). Replace the placeholder username and enable GitHub Pages (Settings → Pages → Source: `/docs`).

## Quick numbers

- **5,509** cleaned trips (2015)
- **37.8 %** of trips bypassed a nearer plant
- **−41 %** fleet VKT under the 2030 seven-plant configuration
- Mean road distance falls from **8.2 km** (observed) to **4.8 km** (2030 plan)

## Scenarios at a glance

| Scenario | Mean road km | Fleet VKT change vs observed | Est. cost (USD) |
|----------|--------------|------------------------------|-----------------|
| A1 Observed | 8.21 | — | 72,274 |
| A2 Optimal routing to nearest plant | 6.90 | −16 % | 60,786 |
| B Schoebitz et al. (2017) vision (3 plants) | 6.01 | −26.8 % | 52,873 |
| C ~2026 footprint (operational plants) | **5.74** | **−30 %** | **50,560** |
| D 2030 masterplan | 7.81 | −4.9 % | 68,730 |

## Figures

<sub>Click any image for the full-resolution version.</sub>

### Highlights

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_all.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/bypass_all.png" alt="Blue: went to the nearest plant. Red: bypassed a nearer plant" width="100%"></a><br><sub>Blue: went to the nearest plant. Red: bypassed a nearer plant</sub></td></tr></table>

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/linear_vs_road.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/linear_vs_road.png" alt="Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark" width="100%"></a><br><sub>Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark</sub></td></tr></table>

<table><tr><td width="100%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/vkt_change.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/vkt_change.png" alt="Change in fleet vehicle-km relative to observed 2015 trips (A1)" width="100%"></a><br><sub>Change in fleet vehicle-km relative to observed 2015 trips (A1)</sub></td></tr></table>

### Catchments by scenario

Each point is one emptying trip, coloured by the plant it is assigned to.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_A1.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/catchment_a1.png" alt="Scenario A1: Observed 2015 assignments (Lubigi & Bugolobi)" width="100%"></a><br><sub>Scenario A1: Observed 2015 assignments (Lubigi & Bugolobi)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_A2.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/catchment_a2.png" alt="Scenario A2: Optimal routing to existing plants" width="100%"></a><br><sub>Scenario A2: Optimal routing to existing plants</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_B.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/catchment_b.png" alt="Scenario B: Schoebitz et al. (2017) future vision (3 plants)" width="100%"></a><br><sub>Scenario B: Schoebitz et al. (2017) future vision (4 plants)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_C.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/catchment_c.png" alt="Scenario C: Approximate 2026 operational footprint (4 plants)" width="100%"></a><br><sub>Scenario C: Approximate 2026 operational footprint (4 plants)</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_D.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/catchment_d.png" alt="Scenario D: 2030 Greater Kampala master-plan footprint (7 plants)" width="100%"></a><br><sub>Scenario D: 2030 Greater Kampala master-plan footprint (7 plants)</sub></td><td width="50%"></td></tr></table>

### Real road routes for sample pickups

Solid lines are shortest paths on the OpenStreetMap drivable network; dotted lines are straight-line distances.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_a1.png" alt="Scenario A1: All sample pickups on real roads (solid) vs straight line (dotted)" width="100%"></a><br><sub>Scenario A1: All sample pickups on real roads (solid) vs straight line (dotted)</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1_Bugolobi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_a1_bugolobi.png" alt="Scenario A1: Sample pickups routed to Bugolobi" width="100%"></a><br><sub>Scenario A1: Sample pickups routed to Bugolobi</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1_Lubigi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_a1_lubigi.png" alt="Scenario A1: Sample pickups routed to Lubigi" width="100%"></a><br><sub>Scenario A1: Sample pickups routed to Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_b.png" alt="Scenario B: All sample pickups routed on real roads" width="100%"></a><br><sub>Scenario B: All sample pickups routed on real roads</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Bugolobi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_b_bugolobi.png" alt="Scenario B: Sample pickups routed to Bugolobi" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Bugolobi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Kinawataka.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_b_kinawataka.png" alt="Scenario B: Sample pickups routed to Kinawataka" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Kinawataka</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Lubigi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_b_lubigi.png" alt="Scenario B: Sample pickups routed to Lubigi" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_B_Nalukolongo.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/routes_b_nalukolongo.png" alt="Scenario B: Sample pickups routed to Nalukolongo" width="100%"></a><br><sub>Scenario B: Sample pickups routed to Nalukolongo</sub></td></tr></table>

### Bypassed trips (A1 vs A2)

Trips that went to a farther plant than necessary in the observed 2015 data.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_rate_by_plant.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/bypass_rate_by_plant.png" alt="Share of trips at each recorded plant that bypassed a nearer one" width="100%"></a><br><sub>Share of trips at each recorded plant that bypassed a nearer one</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_recorded_Bugolobi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/bypass_recorded_bugolobi.png" alt="Bypassed trips recorded at Bugolobi" width="100%"></a><br><sub>Bypassed trips recorded at Bugolobi</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_recorded_Lubigi.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/maps/bypass_recorded_lubigi.png" alt="Bypassed trips recorded at Lubigi" width="100%"></a><br><sub>Bypassed trips recorded at Lubigi</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_scatter.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/bypass_scatter.png" alt="Observed vs optimal road distance per trip" width="100%"></a><br><sub>Observed vs optimal road distance per trip</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/excess_hist.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/excess_hist.png" alt="Extra road kilometres on bypassed trips" width="100%"></a><br><sub>Extra road kilometres on bypassed trips</sub></td><td width="50%"></td></tr></table>

### Distance, circuity, time and load

Scenario comparisons.

<table><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/catchment_share.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/catchment_share.png" alt="Share of trips handled by each plant, by scenario" width="100%"></a><br><sub>Share of trips handled by each plant, by scenario</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/circuity_hist.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/circuity_hist.png" alt="Circuity (road / straight-line) by scenario" width="100%"></a><br><sub>Circuity (road / straight-line) by scenario</sub></td></tr><tr><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/distance_boxplot.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/distance_boxplot.png" alt="Distribution of trip road distances by scenario" width="100%"></a><br><sub>Distribution of trip road distances by scenario</sub></td><td width="50%" valign="top"><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/drive_minutes.png"><img src="https://paulepa7.github.io/gkma-fsm-haulage-assessment/assets/figures/charts/drive_minutes.png" alt="Drive time at free-flow speeds and with x1.5 / x2 traffic" width="100%"></a><br><sub>Drive time at free-flow speeds and with x1.5 / x2 traffic</sub></td></tr></table>

## Full results & code

See the main repository for:

- Complete tables (CSV)
- Python script that regenerates every map, chart and statistic
- Detailed bypass analysis and per-plant catchments
- Citation and license information

**Paper this work builds on**  
Schoebitz et al. (2017) *Sustainability* https://doi.org/10.3390/su9020194  

**Open source data**  
https://github.com/openwashdata/fslogisticskampala (CC-BY)
