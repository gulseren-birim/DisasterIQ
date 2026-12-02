from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from engine import simulate
st.set_page_config(page_title='DisasterIQ',layout='wide')
st.title('DisasterIQ | California earthquake response')
st.caption('2019 Ridgecrest · Retrospective research prototype · Not for operational decisions')
@st.cache_data
def load(): return pd.read_csv(Path(__file__).parent/'data/disasteriq_risk_segments.csv',dtype={'GEOID':str})
x=load()
st.sidebar.header('Scenario assumptions')
capacity=st.sidebar.slider('Supply / modeled demand',30,100,50)/100
affected=st.sidebar.slider('Maximum affected fraction',5,50,20)/100
floor=st.sidebar.slider('Minimum regional coverage',0,30,20)/100
st.sidebar.caption('Continuous kit equivalents; no transport or depot constraints.')
t1,t2,t3,t4=st.tabs(['Regional intelligence','Allocation simulator','Benchmark','Methodology'])
with t1:
    c=st.columns(3); c[0].metric('Census tracts',len(x)); c[1].metric('Eligible',int(x.eligible.sum())); c[2].metric('Unknown',int((~x.eligible).sum()))
    selected=st.multiselect('Priority classes',sorted(x.priority_segment.unique()),default=sorted(x.priority_segment.unique()))
    z=x[x.priority_segment.isin(selected)].dropna(subset=['latitude','longitude'])
    st.plotly_chart(px.scatter_mapbox(z,lat='latitude',lon='longitude',color='priority_segment',hover_name='GEOID',hover_data=['COUNTY','mmi','RPL_THEMES','priority_score_scenario'],zoom=5,mapbox_style='open-street-map',height=600,color_discrete_map={'Critical':'#b91c1c','High':'#ea580c','Moderate':'#ca8a04','Low':'#15803d','Unknown':'#64748b'}),use_container_width=True)
    st.dataframe(z[['GEOID','COUNTY','mmi','RPL_THEMES','priority_segment']],hide_index=True)
with t2:
    try: a,b=simulate(x,capacity,affected,floor)
    except ValueError as e: st.error(str(e)); st.stop()
    c=st.columns(3); c[0].metric('Modeled kits',f'{a.scenario_kits.sum():,.0f}'); c[1].metric('Supply',f'{b.supply.iloc[0]:,.0f}'); c[2].metric('Tracts with demand',len(a))
    cols=['GEOID','COUNTY','scenario_kits','proportional_allocated','priority_allocated','fairness_allocated']
    st.plotly_chart(px.bar(a,x='GEOID',y=cols[2:],barmode='group'),use_container_width=True)
    st.dataframe(a[cols],hide_index=True); st.download_button('Download scenario CSV',a.to_csv(index=False),'scenario.csv')
with t3:
    st.plotly_chart(px.bar(b,x='method',y='weighted_unmet',color='method'),use_container_width=True); st.dataframe(b,hide_index=True)
    st.download_button('Download benchmark CSV',b.to_csv(index=False),'benchmark.csv')
with t4:
    st.markdown('**Sources:** USGS Ridgecrest ShakeMap, Census TIGER/Line 2018, California SVI (vintage pending confirmation). Reference-point sampling, not population-weighted exposure. Unknown regions are excluded from allocation. Demand is a scenario, not observed aid need. Priority weights and fairness floor are experimental. No historical outcome validation or trained ML model.')
