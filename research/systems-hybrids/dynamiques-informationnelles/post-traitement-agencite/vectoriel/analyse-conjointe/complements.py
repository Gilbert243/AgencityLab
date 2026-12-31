"""Diagnostics temporels, circulaires et conditionnels."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from analyse import KEY, AG, enrich, analysis_subset

def run_complements(out):
 out=Path(out);d=analysis_subset(enrich(pd.read_parquet(out/'observations_fusionnees.parquet')))
 rows=[];partial=[];phase=[]
 for (c,e,r),g in d.groupby(KEY[:3],sort=False):
  g=g.sort_values('t_s');dt=round(float(np.median(np.diff(g.t_s))),10)
  aa=['M','O','D','S','J','b_abs_W_nat']; pp=['velocity_m_s','power_electric_W','power_joule_W','omega_rad_s']
  for sec in np.arange(-10,10.01,.5):
   k=round(sec/dt)
   h=pd.concat([g[aa],g[pp].shift(-k)],axis=1).dropna()
   if len(h)<30:continue
   v=h.rank().corr().loc[aa,pp]
   for ag in aa:
    for phys in pp:
     q=v.loc[ag,phys]
     if np.isfinite(q):rows.append((c,e,r,sec,ag,phys,q))
  ctrl=['velocity_m_s','acceleration_m_s2','omega_rad_s','alpha_rad_s2','road_slope_sine']
  for subset,h in [('drive',g[g['mode']=='drive']),('drive_robust',g[(g['mode']=='drive')&~g.sensitive])]:
   if len(h)<50:continue
   for phys in ['power_electric_W','power_joule_W','power_mechanical_W','temperature_K','current_motor_A','motor_force_N']:
    # Partial rank correlation: residualize each response on mechanical controls.
    for ag in AG:
     a=h[ctrl+[phys,ag]].dropna().rank()
     if len(a)<50 or a[phys].nunique()<2 or a[ag].nunique()<2:continue
     C=a[ctrl].to_numpy(float);C=(C-C.mean(0))/np.maximum(C.std(0),1e-12)
     C=np.column_stack([np.ones(len(C)),C,C*C])
     y=a[[phys,ag]].to_numpy(float);err=y-C@np.linalg.lstsq(C,y,rcond=None)[0]
     if np.std(err[:,0])<1e-8 or np.std(err[:,1])<1e-8:continue
     partial.append((c,e,r,subset,ag,phys,np.corrcoef(err.T)[0,1]))
  for mode,h in g.groupby('mode'):
   h=h[h.phase_defined]
   if len(h)<5:continue
   z=np.exp(1j*h.Theta.to_numpy());a=z.mean()
   phase.append((c,e,r,mode,len(h),float(np.angle(a)),float(abs(a)),float(h.b_re_W_nat.mean()),float(h.b_im_W_nat.mean())))
 cols=['campagne','experience','robot','lag_s','agency','physical','r']
 t=pd.DataFrame(rows,columns=cols);t.to_csv(out/'decalages_par_trajectoire.csv.gz',index=False,compression='gzip')
 s=t.groupby(['campagne','lag_s','agency','physical']).r.agg(median='median',q25=lambda x:x.quantile(.25),q75=lambda x:x.quantile(.75),n='size').reset_index();s.to_csv(out/'decalages_synthese.csv',index=False)
 p=pd.DataFrame(partial,columns=['campagne','experience','robot','subset','agency','physical','r']);p.to_csv(out/'correlations_partielles.csv.gz',index=False,compression='gzip')
 ps=p.groupby(['campagne','subset','agency','physical']).r.agg(median='median',q25=lambda x:x.quantile(.25),q75=lambda x:x.quantile(.75),n='size').reset_index();ps.to_csv(out/'correlations_partielles_synthese.csv',index=False)
 pd.DataFrame(phase,columns=['campagne','experience','robot','mode','n','mean_angle','resultant_length','mean_b_re','mean_b_im']).to_csv(out/'orientation_par_mode.csv',index=False)
 sns.set_theme(style='whitegrid')
 fig,axs=plt.subplots(2,2,figsize=(12,7),sharex=True,sharey=True)
 for i,c in enumerate(['001','002']):
  for j,phy in enumerate(['velocity_m_s','power_electric_W']):
   ax=axs[i,j]
   for ag in ['D','M','O','S','b_abs_W_nat']:
    h=s[(s.campagne==c)&(s.agency==ag)&(s.physical==phy)]
    ax.plot(h.lag_s,h['median'],label=ag)
   ax.axvline(0,color='k',lw=.7);ax.set(title=c+' — '+phy,xlabel='Décalage physique (s), positif = futur',ylabel='Spearman médian')
 axs[0,0].legend(ncol=3,fontsize=8);fig.tight_layout();fig.savefig(out/'06_decalages.png',dpi=155);plt.close(fig)
 fig,axs=plt.subplots(2,2,figsize=(12,8))
 for i,c in enumerate(['001','002']):
  h=d[(d.campagne==c)&d.phase_defined&~d.sensitive];h=h.sample(min(15000,len(h)),random_state=42)
  for mode,a in h.groupby('mode'):
   axs[i,0].scatter(a.b_re_W_nat,a.b_im_W_nat,s=4,alpha=.25,label=mode)
   axs[i,1].hist(a.Theta,bins=np.linspace(-np.pi,np.pi,37),density=True,histtype='step',label=mode)
  axs[i,0].set(xlabel='Re(b) (W·nat)',ylabel='Im(b) (W·nat)',title=c+' — plan complexe');axs[i,0].legend(fontsize=8)
  axs[i,1].set(xlabel='Θ (rad)',ylabel='Densité',title=c+' — phase définie, stable aux tests');axs[i,1].legend(fontsize=8)
 fig.tight_layout();fig.savefig(out/'07_orientation.png',dpi=155);plt.close(fig)
 print('COMPLEMENTS DONE',len(t),len(p),flush=True)
if __name__=='__main__':
 import sys
 run_complements(sys.argv[1])
