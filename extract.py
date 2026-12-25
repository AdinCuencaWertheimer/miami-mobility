"""Rebuild the 2025 snapshot from a saved public Miami Traffic Index page."""
import calendar, html, json
from pathlib import Path
s=html.unescape(Path('work/miami').read_text(encoding='utf8'))
decoder=json.JSONDecoder()
def read(key):
    obj=decoder.raw_decode(s.split('"'+key+'":[0,{"metro":',1)[1].join(['{"metro":','']))[0]
    return obj

def rows(area,k):
    return {r['time'][1]:[r['c'][1],r['v'][1]] for _,r in area[k][1]}

out={}
for zone in ('center','metro'):
    now,prior=[read(k)[zone][1]['all'][1] for k in ('traffic','trafficPrevious')]
    week=rows(now,'weekHour')
    months={**rows(prior,'monthly'),**rows(now,'monthly')}
    series=[months[f'{year}-{m:02d}-01T00:00'][0] for year in (2024,2025) for m in range(1,13)]
    hours=[[week[f'{day.upper()}-{h}'] for h in range(24)] for day in calendar.day_name]
    assert len(week)==168 and all(v>0 and c>=0 for day in hours for c,v in day)
    out[zone]=dict(hours=hours,monthly=series)
    print(zone,series,max((c,d,h) for d,day in enumerate(hours) for h,(c,v) in enumerate(day)))
Path('data/profiles.json').write_text(json.dumps(out),encoding='utf8')
