from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import linprog
p=Path(__file__).resolve().parent
x=pd.read_csv(p/'disasteriq_risk_segments.csv',dtype={'GEOID':str})
assert x.GEOID.is_unique
# Scenario only: 3-day kits, assumed affected fraction ramps from MMI 5 to 8, max 20%.
ok=x.eligible & x.E_TOTPOP.gt(0) & x.mmi.ge(5)
a=x.loc[ok].copy(); d=np.ceil(a.E_TOTPOP.to_numpy()*.2*np.clip((a.mmi.to_numpy()-5)/3,0,1)); w=1+3*a.priority_score_scenario.to_numpy(); n=len(d)
a['scenario_kits']=d; a['priority_weight']=w
rows=[]
for ratio in [.3,.5,.7,.9]:
 s=np.floor(d.sum()*ratio)
 for method in ['proportional','priority','fairness']:
  if method=='proportional': y=d*s/d.sum()
  else:
   r=linprog(-w,A_ub=np.ones((1,n)),b_ub=[s],bounds=list(zip(d*(.2 if method=='fairness' else 0),d)),method='highs'); assert r.success; y=r.x
  assert np.all(y>=-1e-7) and np.all(y<=d+1e-7) and np.isclose(y.sum(),s)
  coverage=y[d>0]/d[d>0]
  rows.append(dict(capacity_ratio=ratio,method=method,demand=d.sum(),supply=s,allocated=y.sum(),weighted_unmet=np.dot(w,d-y),min_coverage=coverage.min(),unserved_tracts=int((y[d>0]<1e-7).sum())))
  if ratio==.5: a[method+'_allocated']=y
b=pd.DataFrame(rows); b['improvement_pct']=100*(1-b.weighted_unmet/b.groupby('capacity_ratio').weighted_unmet.transform('first'))
a.to_csv(p/'disasteriq_aid_allocation.csv',index=False); b.to_csv(p/'disasteriq_allocation_benchmark.csv',index=False)
print('tracts',n,'positive',sum(d>0),'demand',d.sum(),'population',a.E_TOTPOP.sum()); print(b.to_string(index=False))
