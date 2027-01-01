from pathlib import Path
import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
s=pd.read_csv(p/'steady_scaling_summary.csv',dtype={'campagne':str})
fig,axs=plt.subplots(1,2,figsize=(12,4.6))
for camp,col in [('001','#d07838'),('002','#386e94')]:
 g=s[(s.campagne==camp)&(s.spread_limit_J==.06)&(s.feature=='q')]
 a=g.groupby('gap').agg(lo=('pooled_positive','min'),hi=('pooled_positive','max'),med=('pooled_positive','median')).reset_index()
 axs[0].plot(a.gap,a.med*100,color=col,marker='o',label=camp);axs[0].fill_between(a.gap,a.lo*100,a.hi*100,color=col,alpha=.2)
r=pd.read_csv(p/'steady_scaling_by_group.csv',dtype={'campagne':str});g=r[(r.spread_limit_J==.06)&(r.feature=='q')&(r.gap==1.5)&(r.phase==0)]
axs[1].boxplot([g[g.campagne==c].alpha_median for c in ('001','002')],tick_labels=['001','002']);axs[1].set(xlabel='Campagne',ylabel='Médiane de Δq / Δln K par trajectoire',title='Exposants locaux non transférables')
axs[0].set(xlabel='Rapport cinétique minimal entre deux états',ylabel='Paires strictement ordonnées (%)',title='Ordre signé conditionné par K stable');axs[0].legend();fig.tight_layout();fig.savefig(p/'ordre_echelle.png',dpi=150);plt.close(fig)
d=pd.read_csv(p/'rest_conditional_auc_by_group.csv',dtype={'campagne':str});fig,axs=plt.subplots(1,2,figsize=(11,4.4),sharey=True)
for ax,c in zip(axs,('001','002')):
 rows=d[d.campagne==c];ls=[('b_abs_W_nat','unmatched'),('b_abs_W_nat','age'),('abs_tau','age'),('abs_power','age')]
 ax.boxplot([rows[(rows.feature==f)&(rows.scheme==m)].AUC for f,m in ls],tick_labels=['|b| brut','|b| âge\négal','|couple|\nâge égal','|P méc|\nâge égal']);ax.axhline(.5,color='gray',ls='--');ax.set(title=f'Campagne {c}',ylabel='AUC par trajectoire')
fig.tight_layout();fig.savefig(p/'rotation_confondue.png',dpi=150);plt.close(fig)
