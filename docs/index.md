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
| B Schoebitz et al. (2017) vision (+2 plants) | 5.26 | −36 % | 46,349 |
| C ~2026 footprint (operational plants) | 5.74 | −30 % | 50,560 |
| D 2030 masterplan | **4.83** | **−41 %** | **42,529** |

## Figures

### Catchments by scenario

Each point is one emptying trip, coloured by the plant it is assigned to.

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/panel_catchment_all.png"><img src="assets/figures/maps/panel_catchment_all.png" alt="All scenarios side by side." width="100%"></a><br>
<em>All scenarios side by side. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/catchment_A1.png"><img src="assets/figures/maps/catchment_a1.png" alt="Catchment A1" width="100%"></a><br>
<em>Catchment A1 (click for full resolution)</em></p>

### Real road routes for sample pickups

Solid lines are shortest paths on the OpenStreetMap drivable network; dotted lines are straight-line distances.

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1.png"><img src="assets/figures/maps/routes_a1.png" alt="Scenario A1: sample pickups routed to Lubigi and Bugolobi on real roads (solid) vs straight line (dotted)." width="100%"></a><br>
<em>Scenario A1: sample pickups routed to Lubigi and Bugolobi on real roads (solid) vs straight line (dotted). (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/routes_A1_Lubigi.png"><img src="assets/figures/maps/routes_a1_lubigi.png" alt="Routes A1 Lubigi" width="100%"></a><br>
<em>Routes A1 Lubigi (click for full resolution)</em></p>

### Bypassed trips (A1 vs A2)

Trips that went to a farther plant than necessary in the observed 2015 data.

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_all.png"><img src="assets/figures/maps/bypass_all.png" alt="Blue: went to the nearest plant. Red: bypassed a nearer plant." width="100%"></a><br>
<em>Blue: went to the nearest plant. Red: bypassed a nearer plant. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_rate_by_plant.png"><img src="assets/figures/charts/bypass_rate_by_plant.png" alt="Share of trips at each recorded plant that bypassed a nearer one." width="100%"></a><br>
<em>Share of trips at each recorded plant that bypassed a nearer one. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/bypass_recorded_Lubigi.png"><img src="assets/figures/maps/bypass_recorded_lubigi.png" alt="Bypass recorded Lubigi" width="100%"></a><br>
<em>Bypass recorded Lubigi (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/bypass_scatter.png"><img src="assets/figures/charts/bypass_scatter.png" alt="Observed vs optimal road distance per trip; the diagonal means no excess." width="100%"></a><br>
<em>Observed vs optimal road distance per trip; the diagonal means no excess. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/excess_hist.png"><img src="assets/figures/charts/excess_hist.png" alt="Extra road kilometres on bypassed trips." width="100%"></a><br>
<em>Extra road kilometres on bypassed trips. (click for full resolution)</em></p>

### Distance, circuity, time and load

Scenario comparisons.

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/catchment_share.png"><img src="assets/figures/charts/catchment_share.png" alt="Share of trips handled by each plant, by scenario." width="100%"></a><br>
<em>Share of trips handled by each plant, by scenario. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/circuity_hist.png"><img src="assets/figures/charts/circuity_hist.png" alt="Circuity (road / straight-line) distributions by scenario." width="100%"></a><br>
<em>Circuity (road / straight-line) distributions by scenario. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/distance_boxplot.png"><img src="assets/figures/charts/distance_boxplot.png" alt="Distribution of trip road distances by scenario." width="100%"></a><br>
<em>Distribution of trip road distances by scenario. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/drive_minutes.png"><img src="assets/figures/charts/drive_minutes.png" alt="Drive time at free-flow speeds and with x1.5 / x2 traffic multipliers." width="100%"></a><br>
<em>Drive time at free-flow speeds and with x1.5 / x2 traffic multipliers. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/linear_vs_road.png"><img src="assets/figures/charts/linear_vs_road.png" alt="Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark." width="100%"></a><br>
<em>Mean straight-line vs road distance, with the Schoebitz et al. (2017) benchmark. (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Charts/vkt_change.png"><img src="assets/figures/charts/vkt_change.png" alt="Change in fleet vehicle-kilometres relative to the observed 2015 trips (A1)." width="100%"></a><br>
<em>Change in fleet vehicle-kilometres relative to the observed 2015 trips (A1). (click for full resolution)</em></p>

### Trip-level maps

Road distance and circuity of every trip, on shared colour scales.

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/circuity_A1.png"><img src="assets/figures/maps/circuity_a1.png" alt="Circuity A1" width="100%"></a><br>
<em>Circuity A1 (click for full resolution)</em></p>

<p><a href="https://github.com/paulepa7/gkma-fsm-haulage-assessment/blob/main/results/figures/Maps/road_km_A1.png"><img src="assets/figures/maps/road_km_a1.png" alt="Road km A1" width="100%"></a><br>
<em>Road km A1 (click for full resolution)</em></p>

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
