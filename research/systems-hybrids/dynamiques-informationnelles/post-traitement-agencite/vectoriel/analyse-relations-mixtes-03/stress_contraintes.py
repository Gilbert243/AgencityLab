"""Sensitivity and practical scope of the mixed inverse constraint; no modification of b."""
from pathlib import Path
import argparse,json
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
KEY=['campagne','experience','robot']; E=np.e

def interval_point(D,j,th):
 s=D+(E+D)*np.expm1(-j);m=s*np.cos(th);o=s*np.sin(th);valid=(s>=-1e-12)&(s>0)&(abs(m)<=1+1e-12)&(abs(o)<=1+1e-12)
 rad=np.sqrt(np.maximum(0,(1-m*m)*(1-o*o)));return m*o-rad,m*o+rad,valid

def product_interval(a0,a1,b0,b1):
 zz=np.stack([a0*b0,a0*b1,a1*b0,a1*b1]);return zz.min(0),zz.max(0)
def minabs(a,b):return np.where((a<=0)&(b>=0),0,np.minimum(abs(a),abs(b)))
def robust_interval(D,j,th,eps):
 slo=np.maximum(0,(E+np.maximum(0,D-eps))*np.exp(-(j+eps))-E);shi=np.maximum(0,(E+D+eps)*np.exp(-(j-eps))-E)
 mc=np.cos(th);os=np.sin(th);m0,m1=product_interval(slo,shi,np.maximum(-1,mc-eps),np.minimum(1,mc+eps));o0,o1=product_interval(slo,shi,np.maximum(-1,os-eps),np.minimum(1,os+eps))
 m0,m1=np.clip(m0,-1,1),np.clip(m1,-1,1);o0,o1=np.clip(o0,-1,1),np.clip(o1,-1,1)
 c0,c1=product_interval(m0,m1,o0,o1);rad=np.sqrt(np.maximum(0,(1-minabs(m0,m1)**2)*(1-minabs(o0,o1)**2)))
 return np.maximum(-1,c0-rad),np.minimum(1,c1+rad)

def run(source,out):
 d=pd.concat([pd.read_parquet(p) for p in sorted(out.glob('contraintes_*.parquet'))],ignore_index=True);rho=d.rho_classic.to_numpy();lo=d.rho_lower.to_numpy();hi=d.rho_upper.to_numpy();mid=(lo+hi)/2
 q=[]
 for k,h in [('all',d),('regular',d[d.regular]),('negative',d[d.negative_contrast])]+[(c,d[d.campagne==c]) for c in ['001','002']]:
  yy=h.rho_classic;pr=(h.rho_lower+h.rho_upper)/2;aa=abs(pr-yy);base0=abs(yy);w=h.rho_upper-h.rho_lower
  q.append(dict(scope=k,n=len(h),width_median=float(w.median()),width_p90=float(w.quantile(.9)),midpoint_mae=float(aa.mean()),midpoint_median_abs_error=float(aa.median()),zero_baseline_mae=float(base0.mean()),zero_baseline_median_abs_error=float(base0.median()),midpoint_error_lt_0_05=int((aa<.05).sum()),width_lt_0_1=int((w<.1).sum()),width_lt_0_5=int((w<.5).sum())))
 pd.DataFrame(q).to_csv(out/'inverse_classique.csv',index=False)
 rng=np.random.default_rng(2027);rows=[];D=d.D_physics.to_numpy();j=d.signed_contrast.to_numpy();th=d.theta.to_numpy()
 # Error bounds are illustrative dimensionless tolerances, not sensor specs or measured noise.
 for eps in [1e-6,1e-3,1e-2,5e-2]:
  for run in range(3):
   Dm=np.maximum(0,D+rng.uniform(-eps,eps,len(d)));jm=j+rng.uniform(-eps,eps,len(d));tm=th+rng.uniform(-eps,eps,len(d));a,b,valid=interval_point(Dm,jm,tm)
   miss=~valid|(rho<a-1e-9)|(rho>b+1e-9);A,B=robust_interval(Dm,jm,tm,eps);missrob=(rho<A-1e-9)|(rho>B+1e-9);assert not missrob.any(),(eps,missrob.sum())
   rows.append(dict(eps=eps,repetition=run,n=len(d),strict_incompatible=int(miss.sum()),strict_domain_invalid=int((~valid).sum()),robust_incompatible=int(missrob.sum()),robust_width_median=float(np.median(B-A)),robust_width_p90=float(np.quantile(B-A,.9)),exact_width_median=float(np.median(hi-lo))))
 s=pd.DataFrame(rows);s.to_csv(out/'robustesse_contraintes.csv',index=False)
 # Audit the false substitution of physical instant kinetic energy sampled by the simulator, rather than position-stencil energy.
 z=pd.read_parquet(source,columns=KEY+['t_s','kinetic_translation_J','mass_kg']);z.campagne=z.campagne.astype(str).str.zfill(3);groups=[]
 for k,g in z.groupby(KEY):
  g=g.sort_values('t_s').copy();g['P_proxy']=np.gradient(g.kinetic_translation_J,g.t_s,edge_order=2);g['D_proxy']=np.sqrt(2*g.kinetic_translation_J/g.mass_kg+(g.P_proxy/g.mass_kg)**2);groups.append(g)
 z=pd.concat(groups,ignore_index=True);z['t_s']=z.t_s.round(9);d['t_s']=d.t_s.round(9);df=d.merge(z[KEY+['t_s','D_proxy']],on=KEY+['t_s'],validate='one_to_one');assert len(df)==len(d)
 a,b,ok=interval_point(df.D_proxy.to_numpy(),df.signed_contrast.to_numpy(),df.theta.to_numpy());miss=(~ok)|(df.rho_classic.to_numpy()<a-1e-9)|(df.rho_classic.to_numpy()>b+1e-9);df['proxy_incompatible']=miss;df['proxy_domain_invalid']=~ok;tab=df.groupby('campagne').agg(n=('rho_classic','size'),proxy_incompatible=('proxy_incompatible','sum'),proxy_domain_invalid=('proxy_domain_invalid','sum')).reset_index();tab.to_csv(out/'substitution_physique.csv',index=False)
 result={'rows':len(d),'exact_interval_midpoint_mae':float(abs(mid-rho).mean()),'zero_baseline_mae':float(abs(rho).mean()),'proxy_incompatible_total':int(miss.sum()),'proxy_domain_invalid':int((~ok).sum()),'robust_all_contain':bool((s.robust_incompatible==0).all()),'warning':'Point-estimate interval derived from exact observable convention; stress bounded illustrative errors, not a measured sensor uncertainty.'};(out/'manifest_stress.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2));print(pd.DataFrame(q).to_string(index=False));print(s.groupby('eps')[['strict_incompatible','robust_width_median','robust_width_p90']].mean().to_string());print(tab.to_string(index=False))
 fig,axs=plt.subplots(1,2,figsize=(11,4.3));g=s.groupby('eps').mean(numeric_only=True);axs[0].semilogx(g.index,100*g.strict_incompatible/g.n,'o-',label='substitution ponctuelle');axs[0].semilogx(g.index,100*g.robust_incompatible/g.n,'s--',label='enveloppe bornée');axs[0].set(xlabel='Perturbation bornée ε',ylabel='Incompatibilités (%)',title='Robustesse des contraintes');axs[0].legend();axs[0].grid(alpha=.2);axs[1].semilogx(g.index,g.robust_width_median,'o-',label='médiane');axs[1].semilogx(g.index,g.robust_width_p90,'s-',label='P90');axs[1].axhline(float(np.median(hi-lo)),ls='--',color='gray',label='sans perturbation, médiane');axs[1].set(xlabel='Perturbation bornée ε',ylabel='Largeur intervalle classique',title='Coût de l’incertitude');axs[1].legend();fig.tight_layout();fig.savefig(out/'03_robustesse.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--out',default=HERE/'resultats',type=Path);a=p.parse_args();run(a.source,a.out)
