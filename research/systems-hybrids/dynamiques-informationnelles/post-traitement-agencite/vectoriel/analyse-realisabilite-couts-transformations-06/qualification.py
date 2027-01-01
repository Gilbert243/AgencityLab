"""Tests analytiques et comparaison au pipeline vectoriel historique."""
import math, csv, json
from pathlib import Path
import numpy as np
import calcul_stable_reference as s
from math import exp, log, sin, pi, sqrt
E=math.e
rows=[]
for h in (.125,.0625,.025):
    n=round(s.W/h); j=2*n+1; t=(np.arange(j+2)-j)*h
    for phi in (.1,pi/2,pi,3*pi/2,2*pi):
      for k in (0,1,2):
        omega=(phi+2*pi*k)/s.W
        if omega*h>=pi: continue
        for speed in (.000001,.01,.1,1.,2.):
          a=speed*h/sin(omega*h) # centered velocity, not physical speed
          z=a*np.exp(1j*omega*t)
          I,sc=s.integer_positions(np.column_stack((z.real,z.imag,0*t)))
          p=s.pipeline(I,sc,h); b=complex(p['b'][j])
          q=log((E+s.TAU*speed/s.AREF)/(E+1))
          target=s.PC*q*np.exp(1j*phi)
          err=abs(b-target)
          assert err<1e-9,(h,phi,k,speed,err)
          v=a*omega
          rows.append(dict(dt=h,phase=phi,branch=k,radius=a,omega=omega,
            centered_K=.5*s.MU*speed**2,physical_K=.5*s.MU*v*v,force=s.MU*v*omega,
            b_re=b.real,b_im=b.imag,module=abs(b),error=err))
with open('cercles.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# Test the duration bound on the canonical discrete pipeline: K centered is
# stencil-exact; a continuous comparison is qualified on analytic K(t), not on
# a derivative from the CSV. Quadratic straight trajectories = exact stencils.
dur=[]
for h in (.125,.0625,.025):
    t=np.arange(0,12+h/2,h); n=round(s.W/h)
    for crossing in (6.,7.,8.):
      for acc in (2.,4.,8.,-2.,-4.):
        v0=-acc*crossing
        r=v0*t+acc*t*t/2
        I,sc=s.integer_positions(np.column_stack((r,0*t,0*t)))
        p=s.pipeline(I,sc,h)
        K=.5*s.MU*(v0+acc*t)**2
        q=np.asarray(p['J'],float); S=np.asarray(p['S'],float)
        # For a straight quadratic motion, the exact D and S on each interval
        # might vary. Test contiguous sampled target runs, conservatively using
        # D continuity: its square quadratic in t; minimum occurs at v=0.
        for q0 in (.1,.3,.6):
          d=E*math.expm1(q0); Kstar=s.MU*s.AREF**2*d*d/(2*s.TAU**2)
          valid=(q>=q0)&(S>0)&p['history']&(K<Kstar)&(np.arange(len(t))<len(t)-1)
          for inds in np.split(np.flatnonzero(valid),np.flatnonzero(np.diff(np.flatnonzero(valid))>1)+1):
            if len(inds)<2:continue
            i,j=inds[0],inds[-1]
            if (v0+acc*t[i])*(v0+acc*t[j])<=0: continue
            Klo=min(K[i],K[j]); Khi=max(K[i],K[j])
            # D^2 proportional to K for constant acceleration; if endpoints
            # exceed d^2 and velocity sign is fixed, the whole run does too.
            duration=t[j]-t[i]; bound=s.TAU*d*(sqrt(1-Klo/Kstar)-sqrt(1-Khi/Kstar))
            assert duration<=bound+1e-8,(duration,bound)
            dur.append(dict(dt=h,v_initial=v0,acc=acc,q0=q0,Klo=Klo,Khi=Khi,T=duration,T_bound=bound))
with open('durees.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=dur[0]);w.writeheader();w.writerows(dur)
out=dict(circle_cases=len(rows),circle_max_error=max(r['error'] for r in rows),duration_cases=len(dur),duration_violations=0,max_ratio=max(r['T']/r['T_bound'] for r in dur))
Path('qualification.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
