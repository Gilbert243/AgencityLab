"""Audit a posteriori sur familles identifiées ; aucun nouvel échantillon indépendant."""
import numpy as np,pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from analyse import balanced
out=Path('resultats');d=pd.read_csv(out/'fenetres.csv',dtype={'campagne':str})
norm=pd.read_csv(out/'normalisation.csv',dtype={'train':str})
# Fixed SVD candidate 002 10s rank 1. Convert to SI without refit.
n=norm[(norm.scale=='10s')&(norm.train=='002')].set_index('variable')
c={'K':.75045219,'b_re':-.58980693,'b_im':-.29824370}
coef={q:v/n.loc[q,'sd'] for q,v in c.items()};constant=-sum(coef[q]*n.loc[q,'mean'] for q in c)
slopes={q:-coef[q]/coef['K'] for q in ['b_re','b_im']};intercept=-constant/coef['K']
rows=[]
for T in (10,30):
 for ca in ('001','002'):
  z=d[(d.window_s==T)&(d.campagne==ca)].dropna(subset=list(c))
  for g,y in z.groupby('group'):
   pred=intercept+sum(v*y[q] for q,v in slopes.items());err=y.K-pred
   rows.append(dict(window_s=T,campagne=ca,group=g,n=len(y),mae_J=np.mean(abs(err)),bias_J=np.mean(err),rmse_J=np.sqrt(np.mean(err**2)),Kmean_J=y.K.mean()))
pd.DataFrame(rows).to_csv(out/'audit_formule_K.csv',index=False)
print('K =',intercept,slopes);print(pd.DataFrame(rows).groupby(['window_s','campagne']).agg(mae=('mae_J','median'),max_mae=('mae_J','max'),n=('n','sum')).to_string())
# Refit OLS on training 002 (and reverse), compare compact b representation with real alone
# test both orientation-defined subset and all windows; compare with training mean.
res=[]
for T in (10,30):
 for train in ('001','002'):
  x=balanced(d[(d.window_s==T)&(d.campagne==train)])
  y=balanced(d[(d.window_s==T)&(d.campagne!=train)])
  for cols in (['b_re'],['b_re','b_im'],['b_re','b_im','b_abs']):
   m=LinearRegression().fit(x[cols],x.K);p=m.predict(y[cols]);e=y.K-p
   res.append(dict(window_s=T,train=train,features='|'.join(cols),coef=list(m.coef_),intercept=m.intercept_,mae_J=np.mean(abs(e)),null_mae_J=np.mean(abs(y.K-x.K.mean()))))
pd.DataFrame(res).to_csv(out/'comparaison_reconstruction_K.csv',index=False);print(pd.DataFrame(res).to_string(index=False))
# candidate fixed across campaigns (10 seconds)
fig,ax=plt.subplots(figsize=(8,5))
for ca,color in [('001','#cc7744'),('002','#356ca3')]:
 z=d[(d.window_s==10)&(d.campagne==ca)]
 pred=intercept+sum(v*z[q] for q,v in slopes.items());ax.scatter(z.K,pred,s=6,alpha=.25,label=ca,c=color)
lim=ax.get_xlim();ax.plot(lim,lim,'k--',lw=1);ax.set(xlabel='Énergie cinétique moyenne observée (J)',ylabel='Énergie reconstruite depuis b (J)');ax.legend(title='Campagne');fig.tight_layout();fig.savefig(out/'candidat_K.png',dpi=160)
