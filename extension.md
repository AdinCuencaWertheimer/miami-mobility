# Miami Mobility | Road volume, bottlenecks and weather

## Where are the bottlenecks?

The [SIS inventory](https://www.arcgis.com/home/item.html?id=5fb6aab6edff4bab8879332746ab0e4d) ranks SR-826 north at 103rd Street first among ten mapped Miami-Dade entries, with 1,602 vehicle-hours of delay. Southbound I-95 at the HOV lane follows with 1,474. The reporting period is unspecified. The list excludes turnpikes and locations overlapping selected projects. This is a published selection, not a ranking computed from traveler traces. US-1 cannot be ranked from this inventory.

The offline SVG uses 1,848 simplified 2025 [FDOT road features](https://www.arcgis.com/home/item.html?id=96c6f10bac1b4dd59115d5a5627bbd95). Width encodes annual average daily traffic. The coral overlay follows the selected geometry. Number markers are offset for readability. Clicking a line reveals its endpoints and average daily traffic.

## Can a model improve on the previous traffic count?

We retrieved 8,768 Miami-Dade records spanning 2021–25. We kept positive counts, taking the median per site, roadway and year so repeated sections did not receive extra weight. Each eligible pair had four consecutive years. Three annual counts and the two differences predicted the following year. Training used 1,644 pairs ending in 2024. We then predicted 2025 for 1,657 pairs using only 2022–24 values. Existing sites can recur, so this measures future volumes at monitored sites, not generalization to newly built roads.

| Method | Mean absolute error in vehicles per day |
|---|---:|
| Repeat 2024 | 1,254 |
| Ridge | 1,322 |
| Random forest | 1,489 |
| XGBoost | 1,966 |

Errors are unweighted across site-road pairs. A single test year and potentially carried-forward traffic estimates constrain the comparison. The results favor a simple planning benchmark. See [pair-level predictions](volume.csv).

## Does rain improve monthly forecasts?

We summed 731 daily ERA5 precipitation estimates near Miami International Airport from [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). These are grid estimates, not airport gauge measurements. Across the 24 months of 2024–25, Pearson correlations with monthly TomTom congestion were −0.55 in the center and −0.27 in the metro area. Seasonality can drive these associations. They do not establish that rain relieves traffic.

For each 2025 month, tree models used only previous-month precipitation, lagged congestion, the trailing three-month mean and calendar harmonics. Random forest errors averaged 2.10 and 1.80 percentage points for center and metro respectively. XGBoost scored 2.17 and 1.45. Repeating last year's month produced 1.77 and 1.26. Changing model and features together cannot isolate the contribution of precipitation. The limited series cannot support storm-level claims.

The main congestion source is [TomTom International BV](https://www.tomtom.com/traffic-index/miami-fl-traffic/). The road, weather and city series describe different scales. No segment speed was imputed from a city average.
