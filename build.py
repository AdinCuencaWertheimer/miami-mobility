"""Rolling one-month forecasts. Each origin sees only prior months."""
from pathlib import Path
import json,csv
import numpy as np
from sklearn.linear_model import Ridge

def features(s,i):
    phase=2*np.pi*i/12
    return [s[i-1],np.mean(s[i-3:i]),np.sin(phase),np.cos(phase)]

def forecast(s,i):
    x=[features(s,t) for t in range(3,i)]
    model=Ridge(alpha=2).fit(x,s[3:i])
    return [s[i-12],s[i-1],round(float(model.predict([features(s,i)])[0]),3)]

def build():
    from analysis import volume,precipitation,extra
    rain=precipitation()
    data=json.loads(Path('data/profiles.json').read_text())
    with open('research/backtest.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['area','month','actual','year_ago','previous','ridge','forest_rain','xgb_rain'])
        for area,d in data.items():
            s=d['monthly']
            pred=[forecast(s,i)+extra(s,i,rain,features) for i in range(12,24)]
            for i,p in enumerate(pred):
                w.writerow([area,f'2025-{i+1:02}',s[i+12],*p])
            d['errors']=np.abs(np.array(pred)-np.array(s[12:])[:,None]).mean(axis=0).round(3).tolist()
            print(area,d['errors'],d['hours'][3][15:20])
            d['correlation']=round(float(np.corrcoef(rain,s)[0,1]),2)
            print(d['correlation'])
    data['rain']=rain
    data['volume']=volume()
    print(data['volume'])
    for key in ['network','sis']:
        data[key]=json.loads(Path('data/'+key+'.json').read_text())
    page=Path('src/template.html').read_text(encoding='utf8')
    page=page.replace('__MAP__',Path('src/map.html').read_text(encoding='utf8')).replace('__JS__',Path('src/map.js').read_text(encoding='utf8'))
    Path('Miami Mobility.html').write_text(page.replace('__DATA__',json.dumps(data).replace('</','<\\/')),encoding='utf8')
if __name__=='__main__':
    build()


