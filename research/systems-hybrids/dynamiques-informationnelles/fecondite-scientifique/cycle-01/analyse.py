"""Cluster bootstrap on test trajectories. Model selection uses validation only."""
import numpy as np,pandas as pd
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
s=pd.read_csv(P/'scores.csv')
p=pd.read_csv(P/'predictions.csv.gz')
rng=np.random.default_rng(291)
rows=[]
for axis,g in s.groupby('axis'):
    id=g[g.scenario=='ID']
    classic=id[id.feature.isin(['C','R'])].sort_values('val_loss').iloc[0].feature
    mixed=id[id.feature.isin(['C+B','R+B'])].sort_values('val_loss').iloc[0].feature
    for scenario in g.scenario.unique():
        d=p[(p.axis==axis)&(p.scenario==scenario)]
        for c,m,label in [('C','C+B','same_classic'),('R','R+B','same_raw'),(classic,mixed,'selected')]:
            a=d[d.feature==c].merge(d[d.feature==m],on=['run','time','y'],suffixes=('_c','_m'),validate='one_to_one')
            for j in ['c','m']:
                pr=a['p_'+j].clip(1e-8,1-1e-8);a['loss_'+j]=-a.y*np.log(pr)-(1-a.y)*np.log1p(-pr)
            u=a.groupby('run')[['loss_c','loss_m']].sum().to_numpy()
            ix=rng.integers(len(u),size=(2000,len(u))); z=u[ix].sum(axis=1)
            ci=np.quantile(100*(1-z[:,1]/z[:,0]),[.025,.975])
            gain=100*(1-u[:,1].sum()/u[:,0].sum())
            rows.append(dict(axis=axis,scenario=scenario,comparison=label,classic=c,mixed=m,gain_percent=gain,ci_low=ci[0],ci_high=ci[1],runs=len(u)))
r=pd.DataFrame(rows);r.to_csv(P/'comparaisons.csv',index=False)
print(r.to_string(index=False))
sel=r[r.comparison=='selected'];fig,ax=plt.subplots(figsize=(9,4))
labels=[f'{a} / {b}' for a,b in zip(sel.axis,sel.scenario)]
v=sel.gain_percent.to_numpy(); ax.barh(labels,v,color=np.where(v>=0,'#287D70','#A83D43'))
ax.errorbar(v,labels,xerr=[v-sel.ci_low,sel.ci_high-v],fmt='none',color='black',capsize=3)
ax.axvline(0,color='black',lw=.8);ax.axvline(10,color='grey',ls='--');ax.set_xlabel('Réduction relative de log-loss (%) — positive = avantage de b')
fig.tight_layout();fig.savefig(P/'comparaisons.png',dpi=130)
