import requests,json
from pathlib import Path
url='https://services1.arcgis.com/O1JpcwDW8sjYuddV/arcgis/rest/services/Annual_Average_Daily_Traffic_Historical_TDA/FeatureServer/0/query'
q=dict(where="COUNTY='Miami-Dade' AND YEAR_=2025",outFields='ROADWAY,AADT,DESC_FRM,DESC_TO',outSR=4326,
       geometryPrecision=4,maxAllowableOffset=.00025,returnGeometry='true',f='json')
j=requests.get(url,params=q,timeout=100).json()
assert not j.get('exceededTransferLimit') and j['features']
data=[[r['attributes'][k] for k in ('ROADWAY','AADT','DESC_FRM','DESC_TO')]+[r['geometry']['paths']] for r in j['features'] if r.get('geometry')]
Path('data/network.json').write_text(json.dumps(data,separators=(',',':')))
print(len(data),data[0][:4])
