import pandas as pd, numpy as np, geopandas as gpd, h5py
from scipy.interpolate import RegularGridInterpolator
from pathlib import Path
p=Path(__file__).parent
s=pd.read_csv(p/'CALIFORNIA.csv',dtype={'FIPS':str}); g=gpd.read_file(p/'tl_2018_06_tract.zip'); g=g.merge(s[['FIPS','COUNTY','E_TOTPOP','RPL_THEMES','RPL_THEME1','RPL_THEME2','RPL_THEME3','RPL_THEME4']],left_on='GEOID',right_on='FIPS',how='left',validate='1:1'); g['latitude']=g.INTPTLAT.astype(float);g['longitude']=g.INTPTLON.astype(float)
with h5py.File(p/'shake_result.hdf') as f:
 for imt,col in [('MMI','mmi'),('PGA','pga_g'),('PGV','pgv_cm_s')]:
  a=f[f'arrays/imts/GREATER_OF_TWO_HORIZONTAL/{imt}/mean']; m=a.attrs; lat=np.linspace(m['ymax'],m['ymin'],m['ny']); lon=np.linspace(m['xmin'],m['xmax'],m['nx']); v=RegularGridInterpolator((lat,lon),a[:],bounds_error=False,fill_value=np.nan)(g[['latitude','longitude']].values);g[col]=v if imt=='MMI' else np.exp(v)
for c in ['RPL_THEMES','RPL_THEME1','RPL_THEME2','RPL_THEME3','RPL_THEME4']:g[c]=g[c].where(g[c].between(0,1))
g['E_TOTPOP']=g.E_TOTPOP.where(g.E_TOTPOP>=0);g['event_id']='ci38457511';g['hazard_band']=pd.cut(g.mmi,[-np.inf,4,6,7,np.inf],right=False,labels=['MMI <4','MMI 4–<6','MMI 6–<7','MMI >=7']).astype('string');g['eligible']=g.mmi.notna() & g.RPL_THEMES.notna() & g.E_TOTPOP.gt(0);g['priority_score_scenario']=((g.mmi-4).clip(0,4)/4*(0.5+0.5*g.RPL_THEMES)).where(g.eligible)
cols=['event_id','GEOID','COUNTY','latitude','longitude','E_TOTPOP','RPL_THEMES','RPL_THEME1','RPL_THEME2','RPL_THEME3','RPL_THEME4','mmi','pga_g','pgv_cm_s','hazard_band','eligible','priority_score_scenario'];g[cols].to_csv(p/'DisasterIQ_regional_features.csv',index=False)
print('coverage',g.mmi.notna().sum(),'eligible',g.eligible.sum(),'missing svi',g.RPL_THEMES.isna().sum());print(g.groupby('hazard_band').agg(tracts=('GEOID','size'),population=('E_TOTPOP','sum')).to_string());print(g.loc[g.eligible].nlargest(5,'priority_score_scenario')[['GEOID','COUNTY','mmi','RPL_THEMES','priority_score_scenario']].to_string(index=False))
