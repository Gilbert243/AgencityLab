"""Three energy-balanced reduced plants; controller enabling experiments.
No new definition of agency. Run python study.py (numpy, scipy).
"""
import csv,json,math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
OUT=Path(__file__).parent
TA=293.15
FAMILIES={
'motor':dict(m=1.2,k=4.,d=.8,L=.15,R=2.,alpha=.0039,Cth=15.,h=.6,kap=1.1,C0=.4,a=.6,g=0.),
'electrostatic':dict(m=.8,k=3.,d=.65,L=.12,R=1.5,alpha=.0039,Cth=11.,h=.55,kap=0.,C0=.7,a=1.1,g=0.),
'thermoelastic':dict(m=1.,k=3.,d=.9,L=.2,R=2.2,alpha=.0039,Cth=12.,h=.4,kap=0.,C0=.4,a=.6,g=.5)
}
def simulate(family,A,B,dist=1.,step=.05,tol=2e-9,joint=0.):
 p=FAMILIES[family]; m,k,d,L,R,Cth,h,kap,C0,a,g=(p[x] for x in ['m','k','d','L','R','Cth','h','kap','C0','a','g'])
 def rhs(t,x,extra=False):
  q,v,i,Q,T,W=x; r=R*(1+p['alpha']*(T-TA)); th=T-TA
  # Identical baseline and external signals under every controller intervention.
  force=-.28*dist*math.sin(math.pi*(t-2)/4)**2 if 2<t<6 else 0.
  ext_heat=.20*dist*math.sin(math.pi*(t-3)/4)**2 if 3<t<7 else 0.
  # A: position feedback via voltage; B: thermal feedback via heat removal.
  # Signed heat flux, external refrigerator not modelled: net heat removal is counted.
  u=.85+.12*math.sin(1.5*t)+A*3.5*(.12-q)+joint*A*B*math.sin(math.pi*t/8)**2
  P=ext_heat-B*1.8*th
  cap=(Q*(1-a*q)/C0) if family=='electrostatic' else 0.
  fcap=a*Q**2/(2*C0) if family=='electrostatic' else 0.
  qdot=v; vdot=(kap*i+fcap+g*th-k*q-d*v+force)/m
  idot=(u-r*i-kap*v-cap)/L; Qdot=i if family=='electrostatic' else 0.
  Tdot=(r*i*i+d*v*v+P-h*th-g*T*v)/Cth
  if extra:return u,P,force,r
  return [qdot,vdot,idot,Qdot,Tdot,u*i+force*v+P-h*th]
 t=np.arange(0,8+step/2,step)
 sol=solve_ivp(rhs,(0,8),[0,0,0,0,TA,0],t_eval=t,rtol=tol,atol=tol/100,max_step=.05)
 assert sol.success
 q,v,i,Q,T,W=sol.y; U=Cth*(T-TA)+g*TA*q
 Hcap=Q**2*(1-a*q)/(2*C0) if family=='electrostatic' else np.zeros_like(q)
 Hem=L*i*i/2+Hcap
 H=m*v*v/2+k*q*q/2+U+Hem
 assert np.min(T)>0 and (family!='electrostatic' or np.min(1-a*q)>0)
 err=np.max(abs(H-W))
 # Ieff: mechanical q,v; thermal T,U with fixed material (U thermoelastic includes reversible coupling);
 # electric field proxy Q for capacitor or resistive voltage, magnetic proxy i.
 r=R*(1+p['alpha']*(T-TA))
 electric=Q if family=='electrostatic' else r*i
 # Outputs: task-relevant endpoint q, peak T−TA, terminal E_M; scales fixed before experiment.
 y=np.array([q[-1]/.1,np.max(T-TA)/.25,Hem[-1]/.1])
 return y,float(err),np.array([np.max(abs(q)),np.max(abs(i)),np.max(abs(T-TA))]),(t,np.stack([q,v,T-TA,electric,i,Hem],1))
def run():
 # response map on grid; one source environment and two changed disturbances.
 grid=[0,.25,.5,.75,1.]
 data={}; trace=[]; maxenergy=0.
 for name in FAMILIES:
  for D in [.6,1.,1.4]:
   for A in grid:
    for B in grid:
     y,e,lim,_=simulate(name,A,B,D);data[name,D,A,B]=y;maxenergy=max(maxenergy,e)
     trace.append([name,D,A,B,*y,e,*lim])
 def single(name,D,A,B):
  z=data[name,D,0,0]; f=data[name,D,1,0]-z; g=data[name,D,0,1]-z
  # quadratic along each axis; four isolated probes plus baseline.
  h1=2*f-4*(data[name,D,.5,0]-z); h2=2*g-4*(data[name,D,0,.5]-z)
  return z+A*f+B*g+(A*A-A)*h1+(B*B-B)*h2
 def interaction(name,D):
  return data[name,D,1,1]-single(name,D,1,1)
 # A conjectured transferable signature: mixed response expressed in local single-probe directions.
 # Fit coefficients on OTHER mechanisms exclusively; local axes are freshly probed.
 def basis(name,D):
  z=data[name,D,0,0]; return np.column_stack([data[name,D,1,0]-z,data[name,D,0,1]-z])
 scores={}; residuals=[]
 for name in FAMILIES:
  others=[n for n in FAMILIES if n!=name]
  coeff=np.linalg.lstsq(np.concatenate([basis(n,1.) for n in others]),np.concatenate([interaction(n,1.) for n in others]),rcond=None)[0]
  for D in [.6,1.,1.4]:
   z=data[name,D,0,0]; f=data[name,D,1,0]-z; g=data[name,D,0,1]-z
   mixed=interaction(name,D)
   err={k:[] for k in ['linear_single','quadratic_single','transfer_other_families','one_local_mixed_probe','mixed_probe_nominal_environment']}
   for A in [.25,.5,.75,1.]:
    for B in [.25,.5,.75,1.]:
     if A==B==1:continue # never evaluate calibration point
     truth=data[name,D,A,B]; a=single(name,D,A,B)
     P={'linear_single':z+A*f+B*g,'quadratic_single':a,
       'transfer_other_families':a+A*B*(basis(name,D)@coeff),
       'one_local_mixed_probe':a+A*B*mixed,
       'mixed_probe_nominal_environment':a+A*B*interaction(name,1.)}
     for key,p in P.items():err[key].append(p-truth)
     residuals.append([name,D,A,B,*truth,*[float(np.linalg.norm(P[key]-truth)) for key in err]])
   scores[name,str(D)]={k:float(np.sqrt(np.mean(np.asarray(v)**2))) for k,v in err.items()}
 # numerical checks on hardest mixed setting with tighter tolerance
 conv={}
 for name in FAMILIES:
  y,e,_,_=simulate(name,1.,1.,1.4,step=.025,tol=2e-11)
  conv[name]={'max_abs_output_difference':float(np.max(abs(y-data[name,1.4,1.,1.]))),'energy_residue_J':e}
 # Exact nonuniqueness witness using a mixed command term; vanishes on axes, differs inside.
 # All single-controller trials identical for any lambda; jointly u' differs.
 result={'n_simulations':len(data)+len(conv),'grid_n':len(data),'max_energy_residue_J':maxenergy,
 'convergence':conv,'mixed_responses':{n:{str(D):interaction(n,D).tolist() for D in [.6,1.,1.4]} for n in FAMILIES},
 'scores_RMSE_scaled':{'|'.join(k):v for k,v in scores.items()},
 'averages_RMSE_scaled':{k:float(np.mean([s[k] for s in scores.values()])) for k in next(iter(scores.values()))}}
 with (OUT/'trials.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['family','dist','A','B','q8_over_0.1m','peak_T_minus_Ta_over_0.25K','EM8_over_0.1J','energy_residue_J','maxabs_q_m','maxabs_i_A','maxabs_temperature_K']);w.writerows(trace)
 with (OUT/'predictions.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['family','dist','A','B','truth_q','truth_T','truth_EM',*next(iter(scores.values()))]);w.writerows(residuals)
 (OUT/'results.json').write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=='__main__':run()
