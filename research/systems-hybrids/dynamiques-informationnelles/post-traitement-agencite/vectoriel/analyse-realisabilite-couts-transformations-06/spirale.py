"""Qualification numérique indépendante de la cible exacte à coût tendant vers zéro."""
import argparse, csv, importlib.util, math
from pathlib import Path
import numpy as np

def run(stable, out):
    spec=importlib.util.spec_from_file_location('stable',stable)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    e=math.e; S0=1.2
    target=-math.log1p(S0/e)*np.exp(1j*math.pi/4)*mod.PC
    rows=[]
    for h in (.25,.125,.0625):
      n=round(mod.W/h); j=2*n+1
      t=(np.arange(j+2)-j)*h
      for eps in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
        S=S0+eps
        delta=math.acos(S/math.sqrt(2))
        omega=delta/mod.W
        k=math.atanh(math.tan(delta/n)/math.tan(2*delta))/h
        lam=k+1j*omega
        d1=np.sinh(lam*h)/h
        d2=2*(np.cosh(lam*h)-1)/(h*h)
        c1=mod.TAU/mod.AREF*abs(d1)
        c2=mod.TAU**3/mod.AREF**2*np.real(d1.conjugate()*d2)
        D=e*eps/(e+S0)
        a=math.sqrt(2*D*D/(c1*c1+math.sqrt(c1**4+4*c2*c2*D*D)))
        z=a*np.exp(lam*t)
        raw=np.column_stack((z.real,z.imag,np.zeros_like(t)))
        pos,scale=mod.integer_positions(raw)
        p=mod.pipeline(pos,scale,h)
        b=complex(p['b'][j]); err=abs(b-target)
        # Independent physical model: ideal force m r'' plus passive viscous drag gamma.
        gamma=1.
        z_end=a*np.exp(lam*t[-1]); speedmax=abs(lam*z_end)
        Kmax=.5*mod.MU*speedmax**2
        fmax=abs((mod.MU*lam**2+gamma*lam)*z_end)
        # Power of actuator = (m k + gamma)*|v|²>0
        work=(mod.MU*k+gamma)*abs(lam*a)**2*(np.exp(2*k*t[-1])-np.exp(2*k*t[0]))/(2*k)
        rows.append(dict(dt=h,eps=eps,k=k,omega=omega,a_at_target=a,
          M=float(p['M'][j]),O=float(p['O'][j]),S=float(p['S'][j]),D=float(p['D'][j]),
          b_re=b.real,b_im=b.imag,target_re=target.real,target_im=target.imag,abs_error=err,
          maximum_K_J=Kmax,maximum_force_N=fmax,actuator_work_J=work))
        assert err<1e-10,(h,eps,err)
    with open(out,'w',newline='') as f:
      writer=csv.DictWriter(f,fieldnames=rows[0]); writer.writeheader();writer.writerows(rows)
    print('target',target,'checks',len(rows),'max error',max(r['abs_error'] for r in rows))
    print([r for r in rows if r['dt']==.125 and r['eps'] in (.1,1e-6)])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stable',required=True);p.add_argument('--out',default='spirale.csv');a=p.parse_args();run(a.stable,a.out)
