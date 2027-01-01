"""Independent analytic reversal comparator using the unmodified archived pipeline."""
import csv, hashlib, importlib.util, math, argparse
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--stable', type=Path, required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
spec=importlib.util.spec_from_file_location('hist',a.stable);s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
rows=[]
for m in (3,12,48):
 for v in (Q(1,2),Q(2),Q(4)):
  for dt in (Q(1,10),Q(1,20),Q(1,40)):
   t_rev=2*v/Q(2); f=2*m
   tt=[i*dt for i in range(int(-6/dt),int((t_rev+7)/dt)+1)]
   qq=[v*t if t<=0 else v*t-t*t if t<=t_rev else -v*(t-t_rev) for t in tt]
   # Exact integer lattice (all denominators divide this common multiple).
   scale=1
   for q in qq: scale=math.lcm(scale,q.denominator)
   I=np.array([[int(q*scale)] for q in qq],dtype=object)
   r=s.pipeline(I,scale,float(dt));i=tt.index(-dt);j=tt.index(t_rev+Q(6))
   b0,b1=complex(r['b'][i]),complex(r['b'][j]);theta0,theta1=float(r['Theta'][i]),float(r['Theta'][j])
   expected=s.PC*math.log((math.e+float(v))/(math.e+1))
   assert abs(b0-b1)<1e-12 and abs(b0-expected)<1e-12 and theta0==theta1==0
   # Analytic work integral for constant -F: first half brakes; second accelerates.
   delta_p=2*m*v; gross=m*v*v/2
   rows.append(dict(mass_kg=m,speed_m_s=float(v),dt_s=float(dt),force_N=f,pre_b_re=b0.real,post_b_re=b1.real,pre_theta=theta0,post_theta=theta1,terminal_velocity_pre=float(v),terminal_velocity_post=-float(v),reversal_s=float(t_rev),impulse_abs_Ns=float(delta_p),work_net_J=0,work_positive_J=float(gross),work_extracted_J=float(gross),keep_work_J=0,keep_impulse_Ns=0))
a.out.parent.mkdir(exist_ok=True,parents=True)
with a.out.open('w') as f: w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(f'rows={len(rows)}, exact b symmetry checked; archived sha256={hashlib.sha256(a.stable.read_bytes()).hexdigest()}')
