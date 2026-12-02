import numpy as np
import pandas as pd
from scipy.optimize import linprog

def simulate(x, capacity=.5, affected=.2, floor=.2):
    a=x.loc[x.eligible & x.E_TOTPOP.gt(0) & x.mmi.gt(5)].copy()
    d=np.ceil(a.E_TOTPOP.to_numpy()*affected*np.clip((a.mmi.to_numpy()-5)/3,0,1)); w=1+3*a.priority_score_scenario.to_numpy()
    s=np.floor(d.sum()*capacity)
    if not len(d) or not d.sum(): raise ValueError('No positive demand')
    if floor*d.sum()>s+1e-8: raise ValueError('Minimum coverage exceeds capacity')
    a['scenario_kits']=d; rows=[]
    for method in ['proportional','priority','fairness']:
        if method=='proportional': y=d*s/d.sum()
        else:
            r=linprog(-w,A_ub=np.ones((1,len(d))),b_ub=[s],bounds=list(zip(d*(floor if method=='fairness' else 0),d)),method='highs')
            if not r.success: raise ValueError(r.message)
            y=r.x
        assert np.all(y>=-1e-7) and np.all(y<=d+1e-7) and np.isclose(y.sum(),s)
        a[method+'_allocated']=y
        rows.append(dict(method=method,demand=d.sum(),supply=s,weighted_unmet=np.dot(w,d-y),min_coverage=(y/d).min(),unserved_tracts=int((y<1e-7).sum())))
    b=pd.DataFrame(rows); b['improvement_pct']=100*(1-b.weighted_unmet/b.weighted_unmet.iloc[0]) if b.weighted_unmet.iloc[0]>0 else 0
    return a,b
