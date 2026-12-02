from pathlib import Path
import pandas as pd
import numpy as np
import folium
from folium.plugins import MarkerCluster
p=Path(__file__).resolve().parent
x=pd.read_csv(p/'DisasterIQ_regional_features.csv',dtype={'GEOID':str})
assert x.GEOID.str.fullmatch(r'\d{11}').all() and x.GEOID.is_unique
ok=x.mmi.notna() & x.RPL_THEMES.between(0,1) & x.E_TOTPOP.gt(0)
assert (ok==x.eligible).all()
h=((x.mmi-4)/4).clip(0,1)
r=(h*(.5+.5*x.RPL_THEMES)).where(ok)
assert np.allclose(r,x.priority_score_scenario,equal_nan=True)
def segment(r):
 return pd.cut(r,[-np.inf,.25,.5,.75,np.inf],right=False,labels=['Low','Moderate','High','Critical']).astype('string').fillna('Unknown')
x['priority_segment']=segment(r)
x['coverage_status']=np.select([x.mmi.isna(),~ok],['Outside ShakeMap','Missing or invalid inputs'],default='Eligible')
x.to_csv(p/'disasteriq_risk_segments.csv',index=False)
summary=x.groupby('priority_segment').agg(tracts=('GEOID','size'),known_population=('E_TOTPOP','sum')).reset_index(); print(summary.to_string(index=False))
rows=[]
for a in [0,.25,.5,.75,1]:
 s=segment((h*((1-a)+a*x.RPL_THEMES)).where(ok)); rows.append({'vulnerability_weight':a,'changed_vs_baseline':int((s!=x.priority_segment).sum()),**s.value_counts().to_dict()})
pd.DataFrame(rows).fillna(0).to_csv(p/'risk_sensitivity.csv',index=False)
m=folium.Map(location=[35.77,-117.6],zoom_start=7,tiles='OpenStreetMap')
colors={'Low':'green','Moderate':'orange','High':'darkred','Critical':'red','Unknown':'gray'}
for label,color in colors.items():
 layer=folium.FeatureGroup(name=label,show=label!='Unknown').add_to(m)
 cluster=MarkerCluster().add_to(layer) if label in ['Low','Unknown'] else layer
 for t in x[x.priority_segment==label].itertuples():
  folium.CircleMarker([t.latitude,t.longitude],radius=4 if label in ['Low','Unknown'] else 7,color=color,fill=True,fill_opacity=.8,tooltip=f'{t.GEOID} | {label} | MMI {t.mmi:.2f} | SVI {t.RPL_THEMES:.3f} | Score {t.priority_score_scenario:.3f}').add_to(cluster)
folium.LayerControl().add_to(m)
m.get_root().html.add_child(folium.Element('<div style="position:fixed;top:10px;left:55px;z-index:9999;background:white;padding:10px;color:black">DisasterIQ | Ridgecrest 2019 | Experimental priority, not validated risk<br>Tract reference points; Unknown layer hidden by default</div>'))
m.save(p/'california_risk_map.html')
