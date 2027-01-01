"""Kinetic-cycle mixed line integrals and causal-order tests; no theory recalc."""
from pathlib import Path
import argparse, json, hashlib
import numpy as np,pandas as pd
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
KEY=['campagne','experience','robot']
BCOLS=['b_re_W_nat','b_im_W_nat','b_abs_W_nat']
KC='kinetic_translation_J'
FIELDS=[KC,*BCOLS,'power_mechanical_W','power_electric_W','power_joule_W','power_drag_W','heat_flux_W','temperature_K','motor_work_J','gross_draw_J','regenerated_J','joule_loss_J','drag_loss_J','stop_loss_J','entropy_production_J_K']
# Frozen before run: cycles sampled at crossing of median positive K within trajectory,
# require amplitude >= (trajectory q75-q25)/2 and >=1J, >=5 s, closed endpoints via interpolation.
def load(source,manifest):
    d=pd.read_parquet(source,columns=KEY+['t_s','crm_history_complete','derivative_centered','orientation_defined']+FIELDS)
    d.campagne=d.campagne.astype(str).str.zfill(3)
    kept=pd.DataFrame(json.loads(manifest.read_text())['groups'],columns=KEY)
    return d.merge(kept,on=KEY,validate='many_to_one').sort_values(KEY+['t_s'])
def cadence(g,dt):
    t=g.t_s.to_numpy(); n=np.rint(t/dt).astype(int); good=np.abs(t-n*dt)<1e-6
    g=g.loc[good].copy();g.t_s=n[good]*dt
    assert not g.t_s.duplicated().any()
    return g
def find_cycles(g):
    t=g.t_s.to_numpy();K=g[KC].to_numpy(); vals=K[K>0]; lo,q,hi=np.quantile(vals,[.25,.5,.75]); amp_min=max(1.,(hi-lo)/2)
    # Each interval above threshold, boundaries interpolated; closed upward→downward excursion.
    above=K>q
    up=np.flatnonzero(above[1:]&~above[:-1])+1
    down=np.flatnonzero(~above[1:]&above[:-1])+1
    out=[]
    for u in up:
      ds=down[down>u]
      if not len(ds): continue
      v=ds[0]
      if K[u:v].max()-q<amp_min:continue
      ws=(q-K[u-1])/(K[u]-K[u-1]);we=(q-K[v-1])/(K[v]-K[v-1])
      a=t[u-1]+ws*(t[u]-t[u-1]);z=t[v-1]+we*(t[v]-t[v-1])
      if z-a<5:continue
      if not g.iloc[u-1:v+1].crm_history_complete.all() or not g.iloc[u-1:v+1].derivative_centered.all():continue
      # No orientation is used in integral; b remains valid at undefined Theta, per stable formula.
      out.append((u,v,ws,we,a,z,q,amp_min))
    return out
def poly(y,u,v,ws,we):
    return np.concatenate(([y[u-1]+ws*(y[u]-y[u-1])],y[u:v],[y[v-1]+we*(y[v]-y[v-1])]),axis=0)
def calc(g,cycle,bshift=None):
    u,v,ws,we,a,z,q,amp_min=cycle
    t=poly(g.t_s.to_numpy(),u,v,ws,we); K=poly(g[KC].to_numpy(),u,v,ws,we);K[0]=K[-1]=q
    # bshift only for controls, roll whole trajectory along time, preserving serial structure.
    b0=g[BCOLS].to_numpy() if bshift is None else bshift
    b=np.column_stack([poly(b0[:,j],u,v,ws,we) for j in range(3)])
    delta=np.diff(K); mid=(b[1:]+b[:-1])/2
    num=np.sum(mid*delta[:,None],axis=0);den=float(np.sum(mid[:,2]*np.abs(delta)))
    assert np.linalg.norm(num[:2])<=den+1e-9; assert abs(num[2])<=den+1e-9
    row={'start_s':a,'end_s':z,'duration_s':z-a,'K_threshold_J':q,'amplitude_J':K.max()-q,'variation_K_J':np.abs(delta).sum(),'area_re_J_W_nat':num[0],'area_im_J_W_nat':num[1],'area_abs_J_W_nat':num[2],'denom_J_W_nat':den,'H_re':num[0]/den if den>0 else np.nan,'H_im':num[1]/den if den>0 else np.nan,'H_abs':num[2]/den if den>0 else np.nan,'H_complex':np.linalg.norm(num[:2])/den if den>0 else np.nan}
    # Closed excursion energy counters are actual archives. No estimated kinetic from position.
    for k in ['motor_work_J','gross_draw_J','regenerated_J','joule_loss_J','drag_loss_J','stop_loss_J','entropy_production_J_K']:
      w=poly(g[k].to_numpy(),u,v,ws,we);row['delta_'+k]=w[-1]-w[0]
    rg=row['delta_gross_draw_J'];rec=row['delta_regenerated_J']; denom=rg+rec
    row['recovery_fraction']=rec/denom if denom>0 else np.nan
    # Asymmetry comparator for signed classical work using actual sampled power (trapezoid),
    # not identical to accumulated motor work because integration conventions differ.
    P=poly(g.power_mechanical_W.to_numpy(),u,v,ws,we)
    work=float(np.trapezoid(P,t));gross=float(np.trapezoid(abs(P),t))
    row['mechanical_work_signed_fraction']=work/gross if gross>0 else np.nan
    row['kinetic_power_control']=float(np.sum((K[1:]+K[:-1])/2*delta)) # telescopes for closed cycle
    return row
def run(source,manifest,out):
    out.mkdir(parents=True,exist_ok=True); d=load(source,manifest); rows=[];controls=[]
    rng=np.random.default_rng(20270101)
    for key,g0 in d.groupby(KEY,sort=True):
      for dt in (.5,1.,2.):
        g=cadence(g0,dt)
        if len(g)<100:continue
        cy=find_cycles(g)
        if not cy:continue
        b0=g[BCOLS].to_numpy()
        for i,c in enumerate(cy):
          a=calc(g,c);rows.append(dict(zip(KEY,key),cadence_s=dt,cycle=i,**a))
        # 12 circular shifts, at least max(30s,5% run length): preserves within b coordinate
        # series incl actual b_abs. Descriptive controls; not independent randomization p-values.
        low=max(int(30/dt),int(.05*len(g))); shifts=rng.integers(low,len(g)-low,size=12)
        for j,s in enumerate(shifts):
          shifted=np.roll(b0,int(s),axis=0)
          for i,c in enumerate(cy):
            rr=calc(g,c,shifted)
            controls.append(dict(zip(KEY,key),cadence_s=dt,cycle=i,control=j,shift_steps=int(s),**{k:rr[k] for k in ['H_re','H_im','H_abs','H_complex']}))
    f=pd.DataFrame(rows);h=pd.DataFrame(controls)
    f.to_csv(out/'cycles.csv',index=False);h.to_csv(out/'cycle_shift_controls.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    assert f.kinetic_power_control.abs().max()<1e-10
    assert f.H_complex.max()<=1+1e-12
    # Report robust per-trajectory medians then cross group.
    summary=[];per=[]
    for key,g in f.groupby(KEY+['cadence_s']):
      row=dict(zip(KEY+['cadence_s'],key),cycles=len(g))
      for x in ['H_re','H_im','H_abs','H_complex']:
        row[x+'_median']=g[x].median(); row[x+'_positive']=np.mean(g[x]>0)
      # association of loop diagnostic with independent physical cycle budgets, within trajectory
      for x in ['H_re','H_im','H_complex']:
       for y in ['recovery_fraction','mechanical_work_signed_fraction','delta_entropy_production_J_K','delta_motor_work_J']:
        z=g[[x,y]].dropna()
        rho=spearmanr(z[x],z[y]).statistic if len(z)>=5 and z[x].nunique()>1 and z[y].nunique()>1 else np.nan
        row[x+'__'+y+'_rho']=rho
      per.append(row)
    per=pd.DataFrame(per);per.to_csv(out/'cycles_per_trajectory.csv',index=False)
    gp=h.groupby(KEY+['cadence_s','control'])[['H_re','H_im','H_abs','H_complex']].median().reset_index()
    gp=gp.groupby(KEY+['cadence_s'])[['H_re','H_im','H_abs','H_complex']].median().reset_index()
    mm=per.merge(gp,on=KEY+['cadence_s'],suffixes=('','_shift'))
    mm.to_csv(out/'cycles_shift_per_trajectory.csv',index=False)
    for key,g in mm.groupby(['campagne','cadence_s']):
      row=dict(zip(['campagne','cadence_s'],key),trajectories=len(g),cycles=int(g.cycles.sum()))
      for x in ['H_re','H_im','H_abs','H_complex']:
       row[x+'_median_of_trajectories']=g[x+'_median'].median();row[x+'_shift_median_of_trajectories']=g[x].median();row[x+'_trajectory_positive']=int((g[x+'_median']>0).sum())
      for x in [x for x in mm.columns if x.endswith('_rho')]:
       vals=g[x].dropna();row[x+'_median']=vals.median();row[x+'_n']=len(vals);row[x+'_positive']=int((vals>0).sum())
      summary.append(row)
    sm=pd.DataFrame(summary);sm.to_csv(out/'cycles_summary.csv',index=False)
    # Matched cycles across changing samplings: nearest start/end within 2 seconds, same group, threshold discrepancy <=1J.
    matches=[]
    for key,g in f.groupby(KEY):
      base=g[g.cadence_s==.5]
      for dt in [1.,2.]:
       other=g[g.cadence_s==dt];used=set()
       for i,r in base.iterrows():
        candidates=other[(abs(other.start_s-r.start_s)<=2)&(abs(other.end_s-r.end_s)<=2)&(abs(other.K_threshold_J-r.K_threshold_J)<=1)]
        candidates=candidates[~candidates.index.isin(used)]
        if not len(candidates):continue
        j=(abs(candidates.start_s-r.start_s)+abs(candidates.end_s-r.end_s)).idxmin();s=other.loc[j];used.add(j)
        matches.append(dict(zip(KEY,key),cadence_s=dt,base_cycle=r.cycle,other_cycle=s.cycle,**{x+'_base':r[x] for x in ['H_re','H_im','H_abs','H_complex']},**{x+'_other':s[x] for x in ['H_re','H_im','H_abs','H_complex']}))
    mt=pd.DataFrame(matches);mt.to_csv(out/'cycle_cadence_matches.csv',index=False)
    ca=[]
    for key,g in mt.groupby(['campagne','cadence_s']):
      z=dict(zip(['campagne','cadence_s'],key),pairs=len(g))
      for x in ['H_re','H_im','H_abs','H_complex']:
        a=g[x+'_base']; b=g[x+'_other'];z[x+'_median_abs_change']=abs(a-b).median();z[x+'_sign_agreement']=float((np.sign(a)==np.sign(b)).mean())
      ca.append(z)
    pd.DataFrame(ca).to_csv(out/'cycle_cadence_summary.csv',index=False)
    result={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_trajectories':int(d.groupby(KEY).ngroups),'observations_source_dedup':len(d),'cycles_total':len(f),'shift_control_cycles':len(h),'matched_cadence_pairs':len(mt),'max_exact_kinetic_cycle_control':float(f.kinetic_power_control.abs().max()),'max_H_complex':float(f.H_complex.max()),'qualification':'Closed excursions in same archived simulator. No physical law, no p-values; serial temporal dependence.'}
    (out/'manifest_cycles.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2));print(sm.iloc[:,:16].to_string(index=False));print(pd.DataFrame(ca).to_string(index=False))
    fig,axs=plt.subplots(2,2,figsize=(12,8))
    for ax,name in zip(axs.flat,['H_re','H_im','H_abs','H_complex']):
      for i,(c,color) in enumerate([('001','#356d8e'),('002','#a85f3d')]):
        q=mm[(mm.campagne==c)&(mm.cadence_s==.5)]
        ax.scatter(np.full(len(q),i-.13),q[name+'_median'],color=color,s=16,alpha=.65,label='Observed' if i==0 else None)
        ax.scatter(np.full(len(q),i+.13),q[name],color='grey',s=16,alpha=.45,label='Circular shifts' if i==0 else None)
      ax.axhline(0,ls='--',c='grey',lw=.75);ax.set_xticks([0,1],['001','002']);ax.set_ylabel(name+' per-trajectory median');ax.legend()
    fig.tight_layout();fig.savefig(out/'cycle_hysteresis.png',dpi=150);plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--manifest',required=True,type=Path);p.add_argument('--out',default=Path(__file__).parent/'resultats',type=Path);a=p.parse_args();run(a.source,a.manifest,a.out)
