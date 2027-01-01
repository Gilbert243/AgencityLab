"""Qualification of ordinal and sign constraints on observed physical variables and final agency outputs.
No positions, velocities, force derived from position, or construction auxiliaries are included.
"""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from scipy.stats import kendalltau
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent);args=p.parse_args();o=args.out;o.mkdir(parents=True,exist_ok=True)
K0=6.;PC=6.; # m=12kg, Aref=1m, tau=1s; static reference K0 (J)
KEY=['campagne','experience','robot']
PHYS={'K':'kinetic_translation_J','Kr':'kinetic_rotation_J','F_motor':'motor_force_N','tau_motor':'turn_torque_N_m','Temp':'temperature_K','voltage':'voltage_motor_V','I':'current_motor_A','P_elec':'power_electric_W','P_mec':'power_mechanical_W','P_Joule':'power_joule_W','P_drag':'power_drag_W','Qdot':'heat_flux_W'}
SOURCE_COLS=KEY+['t_s','mass_kg','mode','crm_history_complete','derivative_centered','orientation_defined','b_re_W_nat','b_im_W_nat','b_abs_W_nat','Theta']+list(PHYS.values())
d=pd.read_parquet(args.source,columns=SOURCE_COLS)
keys=json.loads((args.prior/'resultats'/'manifest.json').read_text())['groups'];d=d.merge(pd.DataFrame(keys,columns=KEY),on=KEY,validate='many_to_one');assert len(keys)==38 and (d.mass_kg==12).all()
d=d.rename(columns={v:k for k,v in PHYS.items()})
points=[];windows=[];raw=[]
for key,g in d.groupby(KEY,sort=True):
 g=g.sort_values('t_s').reset_index(drop=True);t=g.t_s.to_numpy();h=round(float(np.median(np.diff(t))),10)
 g['group']='|'.join(key);g['group_id']=g.group.iloc[0]
 good=g.crm_history_complete&g.derivative_centered
 g['q']=np.where(g.orientation_defined,(g.b_re_W_nat*np.cos(g.Theta)+g.b_im_W_nat*np.sin(g.Theta))/PC,np.nan)
 g['re']=g.b_re_W_nat/PC;g['im']=g.b_im_W_nat/PC;g['mod']=g.b_abs_W_nat/PC
 g['proj04']=(11.02579*g.re+8.09289*g.im)/np.hypot(11.02579,8.09289)
 g['Knorm']=g.K/K0
 # Distinguish prior five seconds only; constant-speed approximation is not assumed.
 n=round(5/h)+1;g['Kspan']=(g.K.rolling(n).max()-g.K.rolling(n).min())/K0
 g['rest5']=g.K.rolling(n).max()<=1e-8
 g['steady5']=(g.Kspan<=.01)&(g.K>=.1*K0)
 g['regime']=np.select([g.rest5,g.steady5,g['mode']=='turn',g['mode']=='wait',g.K<=1e-8],['rest5','steady5','turn','wait','rest_other'],default='other')
 # only native observations with common cadence .5 s for pooled point qualification
 ii=np.flatnonzero(good&(abs(t/.5-np.rint(t/.5))<1e-6))
 cols=KEY+['group','t_s','mode','regime','orientation_defined','q','re','im','mod','proj04','K','Knorm','Kspan']+[c for c in PHYS if c!='K']
 z=g.loc[ii,cols].copy();z['scale']='point';points.append(z)
 for T in (10,30):
  for a in np.arange(10,t[-1]-T+1e-7,T):
   i=int(round(a/h));j=int(round((a+T)/h))
   if j>=len(g) or not good.iloc[i:j+1].all():continue
   q=g.iloc[i:j+1];tt=t[i:j+1];dur=tt[-1]-tt[0];w=dict(zip(KEY,key),group=g.group.iloc[0],t_s=a,scale=f'{T}s')
   # aggregate q exclusively on fully orientation-defined windows. Also preserve direction-defined coverage.
   w['orientation_defined']=bool(q.orientation_defined.all());w['orientation_coverage']=float(np.mean(q.orientation_defined))
   for c in ['q','re','im','mod','proj04','K','Knorm']+[c for c in PHYS if c!='K']:
    v=q[c].to_numpy();w[c]=float(np.trapezoid(v,tt)/dur) if np.isfinite(v).all() else np.nan
   w['Kspan']=(q.K.max()-q.K.min())/K0
   w['regime']='rest5' if q.K.max()<=1e-8 else 'steady5' if w['Kspan']<=.01 and q.K.min()>=.1*K0 else 'turn' if (q['mode']=='turn').mean()>=.5 else 'wait' if (q['mode']=='wait').mean()>=.5 else 'other'
   windows.append(w)
point=pd.concat(points,ignore_index=True);win=pd.DataFrame(windows)
point.to_csv(o/'points_selected.csv.gz',index=False,compression={'method':'gzip','mtime':0});win.to_csv(o/'windows_selected.csv.gz',index=False,compression={'method':'gzip','mtime':0})
# Fixed K0 and 2 K0 are theory-scaled references, not candidate thresholds derived from pooled data.
# q direction undefined abstains; q=0 exact or numerical ties are not counted positive/negative.
EPS=1e-9;bins=[-1.e-12,1.e-10,.5,1.,1.5,2.,3.,5.,30.]
signrows=[];grouprows=[]
for scale,frame in [('point',point),('10s',win[win.scale=='10s']),('30s',win[win.scale=='30s'])]:
 z=frame.assign(bin=pd.cut(frame.Knorm,bins=bins),q_state=np.select([~np.isfinite(frame.q),frame.q>EPS,frame.q< -EPS],['undefined','positive','negative'],default='zero'))
 for (camp,reg,bin),x in z.groupby(['campagne','regime','bin'],observed=True):
  s=x.q_state.value_counts();signrows.append(dict(scale=scale,campagne=camp,regime=reg,Kbin=str(bin),n=len(x),groups=x.group.nunique(),positive=int(s.get('positive',0)),negative=int(s.get('negative',0)),undefined=int(s.get('undefined',0)),zero=int(s.get('zero',0)),median_q=float(x.q.median())))
 # threshold tests, exact failure counts for direct classical K; no fitted q response
 for (camp,group),x0 in z.groupby(['campagne','group']):
  for reg in ('all','steady5','other','rest5','turn','wait'):
   x=x0 if reg=='all' else x0[x0.regime==reg]
   for name,choose,expected in [('low<=K0',x.Knorm<=1,'negative'),('high>=2K0',x.Knorm>=2,'positive'),('low<=1.5K0',x.Knorm<=1.5,'negative'),('high>1.5K0',x.Knorm>1.5,'positive')]:
    y=x[choose];defined=y[y.q_state!='undefined'];s=defined.q_state.value_counts();
    if len(y):
     grouprows.append(dict(scale=scale,campagne=camp,group=group,regime=reg,condition=name,expected=expected,n=len(y),defined=len(defined),wrong=int(len(defined)-s.get(expected,0)),undefined=len(y)-len(defined)))
pd.DataFrame(signrows).to_csv(o/'sign_bins.csv',index=False);gp=pd.DataFrame(grouprows);gp.to_csv(o/'sign_trajectory.csv',index=False)
# Empirical sign constraints calibrated solely on training camp; threshold intervals with ≤1% group-averaged violation.
# If only one class occurs per group that is OK, but report actual coverage per group and out of range.
def fit_rule(x,expected):
 # Kbar normalized sign. Physical direction: lower K→negative, higher K→positive.
 x=x[np.isfinite(x.q)]
 vals=np.unique(np.quantile(x.Knorm,np.linspace(0,1,201)))
 # absolute cuts on scalar K computed on training only. Group-balanced weight.
 w=1/x.groupby('group').q.transform('size');w=w/x.group.nunique()
 wrong=(x.q>=-EPS).to_numpy() if expected=='negative' else (x.q<=EPS).to_numpy()
 arr=x.Knorm.to_numpy();w=w.to_numpy()
 candidates=[]
 for c in vals:
  m=arr<=c if expected=='negative' else arr>=c
  if m.sum()<50:continue
  coverage=w[m].sum();failure=(w[m]*wrong[m]).sum()/coverage
  if failure<=.01:candidates.append((coverage,c,failure))
 if not candidates:return None
 return max(candidates)
rules=[];rgroup=[]
for scale,frame in [('point',point),('10s',win[win.scale=='10s']),('30s',win[win.scale=='30s'])]:
 for reg in ('all','steady5'):
  y=frame if reg=='all' else frame[frame.regime==reg]
  for train in ('001','002'):
   tr=y[y.campagne==train];te=y[y.campagne!=train]
   if len(tr)==0 or len(te)==0:continue
   for expect in ('positive','negative'):
    fit=fit_rule(tr,expect)
    if fit is None:
     rules.append(dict(scale=scale,regime=reg,train=train,expect=expect,rule_found=False));continue
    a,c,v=fit;w=te[(te.Knorm>=c if expect=='positive' else te.Knorm<=c)&np.isfinite(te.q)]
    for group,g in te.groupby('group'):
     s=w[w.group==group];wrong=(s.q<=EPS).sum() if expect=='positive' else (s.q>=-EPS).sum()
     rgroup.append(dict(scale=scale,regime=reg,train=train,expect=expect,threshold_J=c*K0,group=group,n=len(g),eligible=len(s),wrong=int(wrong)))
    s=(w.q<=EPS).sum() if expect=='positive' else (w.q>=-EPS).sum()
    rules.append(dict(scale=scale,regime=reg,train=train,expect=expect,rule_found=True,threshold_J=c*K0,train_balanced_coverage=a,train_balanced_error=v,test_eligible=len(w),test_n=len(te),test_groups=w.group.nunique(),test_wrong=int(s),test_pooled_error=float(s/len(w)) if len(w) else np.nan))
pd.DataFrame(rules).to_csv(o/'transfer_thresholds.csv',index=False);pd.DataFrame(rgroup).to_csv(o/'transfer_thresholds_by_group.csv',index=False)
# Order rather than fitted equality: within-trajectory Kendall τ-b and adjacent disjoint window direction concordance.
# Use scales 10/30 seconds, independent of point frequency; τ-b handles ties, no p-values with dependent trajectory history.
# Classical K is a comparator for other physical targets; P_drag is comparator for K (not independent if model drag law).
specs={'K':'K','Kr':'Kr','F_abs':'F_motor','tau_abs':'tau_motor','P_elec_abs':'P_elec','P_mec_abs':'P_mec','P_Joule':'P_Joule','P_drag':'P_drag','Temp':'Temp','Qdot':'Qdot'}
r=[]
for scale,frame in [('point',point),('10s',win[win.scale=='10s']),('30s',win[win.scale=='30s'])]:
 for (camp,group),g0 in frame.groupby(['campagne','group']):
  for reg in ('all','steady5','other','turn','wait'):
   g=g0 if reg=='all' else g0[g0.regime==reg]
   if len(g)<10:continue
   for target,field in specs.items():
    x=g[field].abs() if target.endswith('_abs') else g[field]
    for f in ('q','re','im','mod','proj04','K','P_drag'):
     if specs[target]==f:continue
     y=g[f];ok=np.isfinite(x)&np.isfinite(y);x1=x[ok].to_numpy();y1=y[ok].to_numpy()
     if len(x1)<10:continue
     tau=kendalltau(x1,y1).statistic
     # orientation-defined coverage for q compared with others can differ; report same-support second score as well
     mask=ok&np.isfinite(g.q);same=kendalltau(x[mask],y[mask]).statistic if mask.sum()>=10 else np.nan
     # Adjacent windows only when actual consecutive time labels are available, no pairing across discarded time intervals.
     dt=.5 if scale=='point' else float(scale[:-1]);tt=g.t_s.to_numpy()[ok]
     valid=(np.diff(tt)<=dt+1e-7)&(np.diff(tt)>=dt-1e-7)
     dx=np.diff(x1);dy=np.diff(y1)
     # Consider substantial changes >=1% of within-group range, or above numerical floor to avoid ties.
     tx=max(1e-9,.01*np.ptp(x1));ty=max(1e-9,.01*np.ptp(y1))
     joint=valid&(abs(dx)>tx)&(abs(dy)>ty);n=int(joint.sum());agree=int(((dx*dy>0)&joint).sum())
     r.append(dict(scale=scale,campagne=camp,group=group,regime=reg,target=target,feature=f,n=len(x1),kendall_tau=float(tau),same_support_n=int(mask.sum()),kendall_same=float(same),adjacent_n=n,adjacent_agree=agree,adjacent_fraction=float(agree/n) if n else np.nan))
order=pd.DataFrame(r);order.to_csv(o/'ordinal_by_group.csv',index=False)
agg=order.groupby(['scale','campagne','regime','target','feature']).agg(groups=('kendall_same','count'),median_tau=('kendall_same','median'),min_tau=('kendall_same','min'),positive_groups=('kendall_same',lambda x:int((x>0).sum())),median_adjacent=('adjacent_fraction','median'),adjacent_groups=('adjacent_fraction','count'),adjacent_pairs=('adjacent_n','sum')).reset_index();agg.to_csv(o/'ordinal_summary.csv',index=False)
# fixed sign violation witness table, all native points on common cadence
bad=point[np.isfinite(point.q)&(((point.Knorm>=2)&(point.q<=EPS))|((point.Knorm<=1)&(point.q>=-EPS)))].copy();bad.to_csv(o/'sign_counterexamples.csv.gz',index=False,compression={'method':'gzip','mtime':0})
# Plot sign boundary, qualification groups not p-values.
fig,axs=plt.subplots(2,2,figsize=(12,8))
for ax,camp in zip(axs[0],('001','002')):
 z=point[(point.campagne==camp)&np.isfinite(point.q)];steady=z[z.regime=='steady5'];tr=z[z.regime!='steady5']
 ax.scatter(tr.Knorm,tr.q,s=3,alpha=.13,label='transitoire/autre');ax.scatter(steady.Knorm,steady.q,s=3,alpha=.3,label='K stable 5 s');ax.axhline(0,color='gray');ax.axvline(1,ls='--',color='gray');ax.axvline(2,ls='--',color='gray');ax.set(xlabel='K/K0 (K0=6 J)',ylabel='Re(β exp(−iΘ))',title=f'Campagne {camp}');ax.legend()
for ax,camp in zip(axs[1],('001','002')):
 z=order[(order.scale=='10s')&(order.campagne==camp)&(order.regime=='all')&(order.target=='K')]
 feats=['q','re','im','mod','proj04','P_drag']
 ax.boxplot([z.loc[z.feature==f,'kendall_same'].dropna().to_numpy() for f in feats],tick_labels=feats);ax.axhline(0,color='gray');ax.set(ylabel='Kendall τ intra trajectoire',title=f'10 s, K vs descripteurs — {camp}')
fig.tight_layout();fig.savefig(o/'ordre_et_signes.png',dpi=150);plt.close(fig)
summary={'source_sha256':hashlib.sha256(args.source.read_bytes()).hexdigest(),'points':len(point),'windows':len(win),'groups':len(keys),'sign_bad_witnesses':len(bad),'ordinal_metrics':len(order),'undefined_points':int(point.q.isna().sum()),'rest5_points':int((point.regime=='rest5').sum()),'steady5_points':int((point.regime=='steady5').sum()),'definition':'q=Re((b/Pc)*exp(-iTheta)), only orientation-defined; no CRM intermediates','kinetic_ref_J':K0,'note':'threshold calibration solely train direction; points within trajectories dependent; no p-values or independent physical observations.'}
(o/'manifest.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
