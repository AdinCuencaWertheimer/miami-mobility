import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from xgboost import XGBRegressor

def trees():
    return [RandomForestRegressor(n_estimators=60,min_samples_leaf=2,random_state=15),
            XGBRegressor(n_estimators=50,max_depth=2,learning_rate=.07,n_jobs=2,random_state=15)]

def volume():
    raw=pd.read_csv('data/counts.csv',dtype={'COSITE':str,'ROADWAY':str})
    a=raw.query('AADT > 0').groupby(['COSITE','ROADWAY','YEAR_']).AADT.median().unstack()
    def panel(year):
        z=a[[year-3,year-2,year-1,year]].dropna()
        x=z.iloc[:,:3].to_numpy()
        return z,np.column_stack([x,np.diff(x,axis=1)]),z[year].to_numpy()
    _,x,y=panel(2024)
    test,z,truth=panel(2025)
    out=test.copy()
    out['previous']=z[:,2]
    for name,m in zip(['ridge','forest','xgb'],[Ridge(),*trees()]):
        out[name]=m.fit(x,y).predict(z).round()
    out.to_csv('research/volume.csv')
    mae=out[['previous','ridge','forest','xgb']].sub(truth,axis=0).abs().mean().round().tolist()
    return dict(train=len(y),test=len(truth),mae=mae)

def precipitation():
    daily=json.loads(Path('data/weather.json').read_text())['daily']
    dates=pd.to_datetime(daily['time'])
    assert dates.equals(pd.date_range('2024-01-01','2025-12-31'))
    rain=pd.Series(daily['precipitation_sum'],index=dates)
    assert rain.notna().all()
    return rain.resample('MS').sum().round(2).tolist()

def extra(s,i,rain,feature):
    def row(j):
        return [*feature(s,j),rain[j-1]]
    x=[row(j) for j in range(3,i)]
    return [round(float(m.fit(x,s[3:i]).predict([row(i)])[0]),3) for m in trees()]
