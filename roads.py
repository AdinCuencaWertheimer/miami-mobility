"""Public Florida traffic counts and SIS bottleneck inventory."""
from pathlib import Path
import requests,json,csv
def query(service,fields,geometry=False):
    result=[]
    while True:
        r=requests.get(service+'/query',params=dict(where="County='Miami-Dade'",outFields=fields,
            returnGeometry=str(geometry).lower(),outSR=4326,geometryPrecision=5,
            resultOffset=len(result),resultRecordCount=2000,orderByFields='OBJECTID' if geometry else 'FID',f='json'),timeout=90)
        r.raise_for_status()
        j=r.json()
        if 'error' in j: raise ValueError(j)
        result.extend(j['features'])
        if not j.get('exceededTransferLimit'):break
    return result
sis=query('https://services.arcgis.com/4qIOeADCgonipFEW/arcgis/rest/services/SIS_Bottlenecks_WFL1/FeatureServer/1','Rank,Facility,Vehicle_Hours_Delay,Avg__Max__Length__miles_,LOTTR',True)
print([s['attributes'] for s in sis],flush=True)
Path('data/sis.json').write_text(json.dumps(sis))
counts=query('https://services1.arcgis.com/O1JpcwDW8sjYuddV/arcgis/rest/services/Annual_Average_Daily_Traffic_Historical_TDA/FeatureServer/0','YEAR_,COSITE,ROADWAY,AADT,BEGIN_POST,END_POST')
with open('data/counts.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(counts[0]['attributes']))
    w.writeheader()
    w.writerows(row['attributes'] for row in counts)
print(len(counts),set(row['attributes']['YEAR_'] for row in counts))
