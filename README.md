# Miami Mobility

**When would leaving earlier or later shorten a drive in Miami?** Open [Miami Mobility.html](Miami%20Mobility.html) in a browser. The standalone planner works offline. Select central Miami or the metro area, weekday, departure hour, trip length and flexibility. The highlight minimizes modeled drive time, not arrival time.

![Planner](research/preview.png)

[Research findings](research/findings.md) · [Monthly predictions](research/backtest.csv) · [Area profiles](data/profiles.json)

## How it works

The interactive planner uses 336 typical weekday-hour profiles across two geographic areas. The separate forecasting experiment uses 48 monthly congestion values. No GPS or external requests are needed. The county map independently displays published road volumes and bottlenecks. [Road, weather and model findings](research/extension.md)

The [TomTom International BV Miami Traffic Index](https://www.tomtom.com/traffic-index/miami-fl-traffic/) is the source of the 2024 and 2025 aggregate measures. The JSON stores hours from Monday to Sunday, midnight through 23:00, as [congestion percent, km/h]. Monthly values are January 2024 to December 2025. Retain attribution and check TomTom's terms before public redistribution. See [noncommercial attribution terms](https://www.tomtom.com/traffic-index/press/).

## Rebuild and check

With Python 3.12 and Google Chrome installed, run from the project root in PowerShell.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/build.py
.\.venv\Scripts\python.exe tests/check.py
~~~

The build uses the included snapshot. To re-extract, save the original public 2025 Miami page HTML as work/miami and run python src/extract.py first. The extraction depends on the 2025 page structure and intentionally expects those dates. The checks exercise phone and desktop layouts, compute known trips and perturb future values to test for leakage.

Created with AI assistance. This is an independent educational analysis.

For optional refreshes run src/roads.py, src/network.py and src/weather.py from the root before rebuilding. Public sources may change. The pinned analysis uses the included files. The site release contains index.html and preview.png for static hosting.
