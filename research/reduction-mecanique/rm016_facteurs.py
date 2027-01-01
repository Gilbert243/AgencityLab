import numpy as np, pandas as pd, json, hashlib
from pathlib import Path
from scipy.constants import c, G, hbar, k
from scipy.stats import linregress
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
Pp=c**5/G; tp=np.sqrt(hbar*G/c**5); mp=np.sqrt(hbar*c/G)
mass=dict(Mercure=.330103e24, Vénus=4.86731e24, Terre=5.97217e24, Mars=.641691e24,Jupiter=1898.125e24)
a=pd.read_csv(p/'rm012_points.csv'); a['group']=a.planet; a['m']=a.planet.map(mass);a['tau']=1.5e11/c;a['Pc']=a.m*c*c/a.tau;a['campaign']='RM012'
b=pd.read_csv(p/'rm013_points.csv');b['group']=b.case;b['m']=1000.;b['tau']=1.5e11/c;b['Pc']=b.m*c*c/b.tau;b['campaign']='RM013'
d=pd.read_csv(p/'rm014_samples.csv'); d['group']=d.split;d['variant']='state';d['m']=1.;d['tau']=1.;d['Pc']=5e-5;d['campaign']='RM014';d['b_re']=d.beta_9_re*d.Pc;d['b_im']=d.beta_9_im*d.Pc
x=pd.concat([a,b,d],ignore_index=True);x['B']=np.hypot(x.b_re,x.b_im);x['Fg']=x.B/Pp;x['Fq']=hbar*x.B/(x.m*x.m*c**4);x['alpha']=G*x.m*x.m/(hbar*c);x['beta_abs']=x.B/x.Pc;x['eta']=x.Pc*x.tau/(x.m*c*c);x['collapse']=x.Fg*mp/x.m*x.tau/tp/x.eta
def stat(z):
 z=np.asarray(z);return dict(n=len(z),min=float(z.min()),median=float(np.median(z)),max=float(z.max()),mean=float(z.mean()),cv=float(z.std()/z.mean()) if z.mean() else None,zero=int((z==0).sum()))
rows=[]
for (cam,var,grp),z in x.groupby(['campaign','variant','group']):
 rows.append(dict(campaign=cam,variant=var,group=grp,m=float(z.m.iloc[0]),Pc=float(z.Pc.iloc[0]),tau=float(z.tau.iloc[0]),**{s:stat(z[s]) for s in ['B','Fg','Fq','beta_abs']}))
planet=x[(x.campaign=='RM012')&(x.variant=='state')].groupby('group').agg(m=('m','first'), Fg=('Fg','median'),Fq=('Fq','median'),beta=('beta_abs','median')).reset_index()
fit={s:dict(slope=float(linregress(np.log10(planet.m),np.log10(planet[s])).slope),r2=float(linregress(np.log10(planet.m),np.log10(planet[s])).rvalue**2)) for s in ['Fg','Fq']}
periodic=x[((x.campaign=='RM012')|( (x.campaign=='RM013')&x.group.isin(['cercle','ellipse_0.1','comete_0.6','comete_0.95'])))&(x.variant=='state')].copy()
# physically fixed asymptotic beta, no fitted coefficients; signed error on periodic cases
beta_star=np.log1p(1/np.e)
periodic['pred_rel']=abs(periodic.beta_abs-beta_star)/periodic.beta_abs
per_group=periodic.groupby(['campaign','group']).pred_rel.agg(['median','max']).reset_index().to_dict('records')
# infer G using the constant Fg of Earth (median), or constant Fq of Earth + known alpha (which already uses G)
Fearth=float(planet.loc[planet.group=='Terre','Fg'].iloc[0]); planet['G_ratio_if_Fearth']=Fearth/planet.Fg
# independent kinematic gravity conditional: approximate D=v/c (for periodic state). Use vis-viva known semimajor axis.
semia=dict(Mercure=57.9e9,Vénus=108.2e9,Terre=149.6e9,Mars=228e9,Jupiter=778.5e9)
mu=1.32712440041279419e20
a=a[a.variant=='state'].copy(); a['K']=np.e*np.expm1(a.b_re/a.Pc+np.log1p(1/np.e)); a['mu_hat']=(c*a.K)**2/(2/a.r_m-1/a.planet.map(semia)); a['mu_error']=abs(a.mu_hat/mu-1)
inv=a.groupby('planet').mu_error.agg(['median','max']).reset_index().to_dict('records')
rel=np.abs(x.Fg-x.alpha*x.Fq)/np.maximum(x.Fg,np.finfo(float).tiny)
out=dict(constants=dict(c=c,G=G,hbar=hbar,mp=mp,tp=tp,Pp=Pp),sources={f:hashlib.sha256((p/f).read_bytes()).hexdigest() for f in ['rm012_points.csv','rm013_points.csv','rm014_samples.csv']},n=len(x),rows=rows,global_Fg=stat(x.Fg),global_Fq=stat(x.Fq),identity_max=float(rel.max()),collapse_max=float(np.max(abs(x.collapse-x.beta_abs))),planet_fit=fit,planet_medians=planet.to_dict('records'),periodic_approx=per_group,inv=inv)
print('n',len(x),'constants',out['constants'],'global',out['global_Fg'],out['global_Fq'],'err',out['identity_max'],out['collapse_max'])
for row in rows:
 print(row['campaign'],row['variant'],row['group'],row['Fg']['n'], 'Fg',f"{row['Fg']['median']:.5e}",'Fq',f"{row['Fq']['median']:.5e}",'beta',f"{row['beta_abs']['median']:.6g}",'CV',row['Fg']['cv'],'zero',row['Fg']['zero'])
print('fit',fit,'planet G ratios',planet.to_string(index=False));print('periodic',per_group);print('mu inversion',inv)
json.dump(out,open(p/'rm016_results.json','w'),indent=2,ensure_ascii=False)
from scipy.stats import spearmanr
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
r=pd.read_csv(p/'rm016_robots.csv');o=pd.read_csv(p/'rm016_oscillators.csv');f=pd.read_csv(p/'rm016_pairs.csv')
cols=['K','Temp','voltage','I','P_elec','P_mec','P_Joule','P_drag','Qdot','F_motor','tau_motor','mod','re','im','t_s']
q=pd.concat([f[['group']+[s+'_'+k for k in cols]].rename(columns={s+'_'+k:k for k in cols}) for s in ['plus','minus']],ignore_index=True)
q=q.drop_duplicates(['group','t_s']).copy()
q['Fg']=q['mod']/Pp; q['Fq']=hbar*q['mod']/(12**2*c**4)
def corr(a,b):
 if np.std(a)==0 or np.std(b)==0:return None
 return {'pearson':float(np.corrcoef(a,b)[0,1]),'spearman':float(spearmanr(a,b).statistic)}
def centered(z,k):return z[k]-z.groupby('group')[k].transform('mean')
features=['K','Temp','voltage','I','P_elec','P_mec','P_Joule','P_drag','Qdot','F_motor','tau_motor']
cor={k:{'raw':corr(q[k],q['mod']),'within_group':corr(centered(q,k),centered(q,'mod')),'paired_delta':corr(f['plus_'+k]-f['minus_'+k],f.plus_mod-f.minus_mod)} for k in features}
def cv(features):
 pred=np.zeros(len(q));base=np.zeros(len(q));y=q['mod'].to_numpy()
 for train,test in LeaveOneGroupOut().split(q,groups=q.group):
  base[test]=y[train].mean(); model=make_pipeline(StandardScaler(),Ridge(alpha=1));model.fit(q.iloc[train][features],y[train]);pred[test]=model.predict(q.iloc[test][features])
 return dict(mae=float(np.mean(abs(pred-y))),baseline_mae=float(np.mean(abs(base-y))),rmse=float(np.sqrt(np.mean((pred-y)**2))),baseline_rmse=float(np.sqrt(np.mean((base-y)**2))))
rstats=[]
for group,z in r.groupby('robot'):
 rstats.append(dict(robot=group,mean_b=stat(z.mean_abs_b),Fg=stat(z.mean_abs_b/Pp),Fq=stat(hbar*z.mean_abs_b/(12**2*c**4))))
ostats=[]
for m,z in o.groupby('mass_kg'):
 ostats.append(dict(m=float(m),b=stat(z.b_abs),Fg=stat(z.b_abs/Pp),Fq=stat(hbar*z.b_abs/(m*m*c**4))))
og=o.groupby(['dt','period_s','amplitude_m','eta_m']).b_abs.agg(['min','max'])
hist=dict(robots=rstats,robot_all=dict(Fg=stat(r.mean_abs_b/Pp),Fq=stat(hbar*r.mean_abs_b/(12**2*c**4)),beta=stat(r.mean_abs_b/6)),oscillators=ostats,matched_oscillator_groups=len(og),max_oscillator_mass_effect=float((og['max']-og['min']).abs().max()),paired=dict(n_pairs=len(f),n_unique=len(q),n_groups=q.group.nunique(),Fg=stat(q.Fg),Fq=stat(q.Fq),temp=stat(q.Temp),n_same_K=int(np.sum(f.Kdelta_J==0)),n_same_temp=int(np.sum(f.plus_Temp==f.minus_Temp)),n_different_b=int(np.sum((f.plus_re!=f.minus_re)|(f.plus_im!=f.minus_im))),correlations=cor,cv_temp=cv(['Temp']),cv_all=cv(features),cv_no_temp=cv([s for s in features if s!='Temp'])))
out['historical']=hist
out['sources'].update({f:hashlib.sha256((p/f).read_bytes()).hexdigest() for f in ['rm016_robots.csv','rm016_oscillators.csv','rm016_pairs.csv']})
json.dump(out,open(p/'rm016_results.json','w'),indent=2,ensure_ascii=False)
print('HISTORICAL',json.dumps(hist,indent=2,ensure_ascii=False))
# RM011: vectorized re-execution of the archived JS formulas, 513 points each regime.
from scipy.optimize import brentq
def dyn(t,e):
 M=t if e!=1 else t+np.pi/2-1
 E=M.copy() if e!=1 else np.full_like(M,np.pi)
 for _ in range(18): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 assert np.max(abs(E-e*np.sin(E)-M))<1e-12
 r=1-e*np.cos(E);vr=e*np.sin(E)/r;v2=2/r-1 if e!=1 else vr*vr
 w=v2+r**(-4);wd=-2*vr/r**2*(1+2/r**3);return np.sqrt(w),wd/(2*np.sqrt(w)),np.sqrt(w+wd*wd/4)
def corr_rows(x,y):
 x=x-x.mean(axis=1,keepdims=True);y=y-y.mean(axis=1,keepdims=True)
 return np.einsum('ij,ij->i',x,y)/np.sqrt(np.einsum('ij,ij->i',x,x)*np.einsum('ij,ij->i',y,y))
old=[]
ecc=dict(Mercure=.206,Vénus=.007,Terre=.017,Mars=.094,Jupiter=.049)
for name,m in mass.items():
 R=semia[name];tau=np.sqrt(R**3/mu);pc=m*mu/(2*R*tau)
 for mode in ['orbit','radial']:
  e=ecc[name] if mode=='orbit' else 1.;t=np.linspace(0,2*np.pi,513) if mode=='orbit' else np.linspace(2,2*np.pi-np.arccos(.3)+np.sqrt(1-.3**2)-(np.pi/2-1),513)
  w=t[:,None]-1+(np.arange(512)+.5)/512
  now,_,_=dyn(w,e);past,dp,_=dyn(w-1,e); _,_,D=dyn(t,e)
  M=corr_rows(now,past);O=corr_rows(now,dp);S=np.hypot(M,O);B=abs(np.log((np.e+D)/(np.e+S)));Fg=pc*B/Pp
  old.append(dict(name=name,mode=mode,pc=pc,m=m,tau=tau,Fg=stat(Fg),Fq=stat(hbar*pc*B/(m*m*c**4)),beta=stat(B),mean_b_except_last=float(np.mean(B[:-1])*pc)))
out['RM011_reexecuted']=old
exact=[]
for name,z in a.groupby('planet'):
 r=z.r_m.to_numpy();R=semia[name];e=ecc[name];A=2/r-1/R;B=np.maximum(A-R*(1-e*e)/r**2,0);tau=1.5e11/c;D=z.K.to_numpy()
 def solve(i):
  def fun(y):
   u=y*1e20
   return (u*A[i]+tau*tau*u*u/r[i]**4)/c**2+(tau*u*np.sqrt(u*B[i])/(c*c*r[i]**2)*(1+2*tau*tau*u/r[i]**3))**2-D[i]**2
  return brentq(fun,0,100,xtol=1e-13)*1e20
 est=np.array([solve(i) for i in range(len(z))])
 exact.append(dict(name=name,median_relative_error=float(np.median(abs(est/mu-1))),max_relative_error=float(np.max(abs(est/mu-1)))))
out['exact_mu_inversion']=exact
json.dump(out,open(p/'rm016_results.json','w'),indent=2,ensure_ascii=False)
print('OLD',[(z['name'],z['mode'],z['Fg']['median'],z['beta']['median'],z['mean_b_except_last']) for z in old])
print('EXACT',exact)
# All 15 recorded RM014 time-window coordinates; do not pool as independent.
out['RM014_all_coordinates']=[dict(index=i,**stat(np.hypot(d[f'beta_{i}_re'],d[f'beta_{i}_im']))) for i in range(15)]
json.dump(out,open(p/'rm016_results.json','w'),indent=2,ensure_ascii=False)
# First-order dynamical rather than scale-only model: no fitted coefficients.
orb=x[(x.campaign.isin(['RM012','RM013']))&(x.variant=='state')].copy()
pred=np.log1p(orb.v_m_s/(np.e*c)); actual=orb.b_re/orb.Pc+beta_star+1j*orb.b_im/orb.Pc
orb['excess_error']=abs(actual-pred)/pred
orb['signed_error']=abs(actual-pred)/orb.beta_abs
out['speed_correction']=[dict(campaign=cam,group=grp,excess_error=stat(z.excess_error),b_relative_error=stat(z.signed_error),velocity_module_correlation=corr(z.v_m_s,z.beta_abs)) for (cam,grp),z in orb.groupby(['campaign','group'])]
json.dump(out,open(p/'rm016_results.json','w'),indent=2,ensure_ascii=False)
print('speed correction',[(z['group'],z['excess_error']['median'],z['excess_error']['max']) for z in out['speed_correction']])
