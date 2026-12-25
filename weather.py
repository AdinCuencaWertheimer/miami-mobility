from pathlib import Path
import requests
r=requests.get('https://archive-api.open-meteo.com/v1/archive',params=dict(latitude=25.7959,
    longitude=-80.287,start_date='2024-01-01',end_date='2025-12-31',daily='precipitation_sum',
    timezone='America/New_York',models='era5'),timeout=90)
r.raise_for_status()
values=r.json()['daily']['precipitation_sum']
assert len(values)==731 and None not in values
Path('data/weather.json').write_bytes(r.content)
