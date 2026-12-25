# Miami Mobility | When does a flexible departure help?

## Findings

Thursday at 5 PM had the highest typical congestion in the 2025 weekly profiles. Travel time exceeded free-flow travel time by 92.0% in central Miami and 92.9% across the metro area. A 92% increase means a trip taking 10 minutes in free flow would take about 19 minutes under the same conditions. It does not mean a 92% drop in speed.

For a hypothetical ten-mile central Miami trip, the Thursday 5 PM speed of 24.5 km/h implies 39 minutes. At 7 PM, 32.8 km/h implies 29 minutes. That ten-minute difference is a saving in driving time for someone free to leave later. It excludes the two hours between departures.

## Could machine learning beat a seasonal rule?

Each area had 24 monthly observations. We predicted January through December 2025 one month at a time. At each step we refit a ridge regression with fixed penalty 2 on all earlier usable rows. Predictors were the preceding month, trailing three-month average and sine and cosine of the month. We compared it to repeating the previous month or the year-earlier month. No future observation enters a training feature. The loss is the mean absolute difference between predicted and observed congestion percentages.

| Area | Year earlier | Previous month | Ridge |
|---|---:|---:|---:|
| City center | 1.77 pp | 3.47 pp | 2.63 pp |
| Metro | 1.26 pp | 2.77 pp | 1.97 pp |

Repeating last year's month had the smallest error for both areas. The app shows that rule as a conditional 2026 scenario. Because this comparison informed the choice, another year would be needed for independent confirmation. Twelve test months and overlapping geographic areas provide limited evidence about generalization.

## What the data cannot tell us

The planner uses area averages from the [Miami Traffic Index](https://www.tomtom.com/traffic-index/miami-fl-traffic/). Estimated minutes equal 60 × miles × 1.609344 / departure-hour speed in km/h. Speed is held fixed throughout each trip. A distance divided by average speed need not equal average travel time. Whole-hour comparisons omit variation within an hour, individual roads, incidents, holidays, storms and route choice. The monthly forecast errors do not measure trip-level accuracy.

The profiles identify time windows of high congestion. Mapping individual bottlenecks would require segment-level speeds and road geometry. A useful follow-up would compare these area estimates with repeated observed trip durations on specific corridors.
