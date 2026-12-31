"""Identify maxima and proximity to command instants; do not remove observations."""
import numpy as np,pandas as pd
from pathlib import Path
P=['open','balanced','mechanical_first','thermal_first','electrical_first','balanced_gain']
rows=[]
for p in P:
    d=pd.read_csv(Path('resultats')/(p+'.csv.gz'),usecols=['t_s','m_re','m_im','em_re','em_im','th_UVn_re','th_UVn_im'])
    for k in ['m','th_UVn','em']:
        a=np.hypot(d[k+'_re'],d[k+'_im']);j=int(a.idxmax());t=d.t_s.iloc[j]
        rows.append(dict(program=p,component=k,time_s=t,max_abs_W=a.iloc[j],distance_command_s=abs(t-round(t/.1)*.1)))
pd.DataFrame(rows).to_csv('resultats/pics.csv',index=False)
