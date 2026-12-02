from pathlib import Path
import sys
import pandas as pd
import numpy as np
p=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(p))
from engine import simulate
x=pd.read_csv(p/"data/disasteriq_risk_segments.csv",dtype={"GEOID":str})
b=pd.read_csv(p/"data/disasteriq_allocation_benchmark.csv")
assert x.GEOID.is_unique and len(x)==8057
for ratio in [.3,.5,.7,.9]:
    _,r=simulate(x,ratio,.2,.2)
    assert np.allclose(r.weighted_unmet,b[b.capacity_ratio==ratio].weighted_unmet)
print("12 benchmark values reproduced")
