"""Cible constante non nulle, coût de maintien arbitrairement faible, validation numérique."""
import argparse, csv, importlib.util, math
import numpy as np

def run(stable, out):
    spec=importlib.util.spec_from_file_location('stable',stable)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    e=math.e; m0=(math.sqrt(5)-1)/2; S0=math.sqrt(2)*m0
    target=-math.log1p(S0/e)*np.exp(1j*math.pi/4)*mod.PC
    rows=[]
    for h in (.25,.125,.0625):
      n=round(mod.W/h); j=2*n+1; T=10.
      t=(np.arange(j+round(T/h)+2)-j)*h
      for eps in (5e-2,1e-2,1e-3,1e-4,1e-5,1e-6):
        S=S0+eps; m=S/math.sqrt(2)
        u=(1-m)**2/(2*(1-m)-m*m)
        delta=math.acos(1-(1-m)/u)
        omega=delta/mod.W
        tw=h*np.arange(n); zc=np.exp(1j*omega*tw)
        Wc=np.sum(abs(zc-zc.mean())**2)
        Wl=np.sum((tw-tw.mean())**2)
        c=math.sqrt(Wc/Wl*(1-u)/u)
        D=e*eps/(e+S0)
        amp=D*mod.AREF/(mod.TAU*math.hypot(math.sin(omega*h)/h,c))
        raw=amp*np.column_stack((np.cos(omega*t),np.sin(omega*t),c*t))
        pos,scale=mod.integer_positions(raw); p=mod.pipeline(pos,scale,h)
        sl=slice(j,-1)
        err=float(np.max(abs(p['b'][sl]-target)))
        # Ideal point mass m_phys, optional isotropic drag gamma=1 kg/s.
        speed=amp*math.hypot(omega,c); K=.5*mod.MU*speed**2
        F_conservative=mod.MU*amp*omega**2; gamma=1.
        F_drag=gamma*speed; F_act=math.hypot(F_conservative,F_drag)
        Wdrag=gamma*speed**2*T # centripetal force performs zero work
        rows.append(dict(dt=h,T=T,eps=eps,u=u,omega=omega,c_m_s_per_m=c,a_m=amp,
          observations=len(p['b'][sl]),b_re=float(p['b'][j].real),b_im=float(p['b'][j].imag),
          theta=float(p['Theta'][j]),S=float(p['S'][j]),D=float(p['D'][j]),
          target_re=target.real,target_im=target.imag,max_complex_error=err,
          K_J=K,centripetal_force_N=F_conservative,force_with_drag_N=F_act,
          maintaining_work_without_drag_J=0.,maintaining_work_with_drag_J=Wdrag))
        assert err<1e-10,(h,eps,err)
    with open(out,'w',newline='') as f:
      writer=csv.DictWriter(f,fieldnames=rows[0]); writer.writeheader();writer.writerows(rows)
    print('target',target,'modulus',abs(target),'checks',len(rows),'observations',sum(r['observations'] for r in rows),'max error',max(r['max_complex_error'] for r in rows))
    print([r for r in rows if r['dt']==.125 and r['eps'] in (.05,1e-6)])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stable',required=True);p.add_argument('--out',default='helice.csv');a=p.parse_args();run(a.stable,a.out)
