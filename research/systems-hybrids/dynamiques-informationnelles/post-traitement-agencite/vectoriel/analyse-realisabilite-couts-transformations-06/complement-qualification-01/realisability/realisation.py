"""Restricted harmonic oscillator reachability and robust observation; no new b definition."""
from pathlib import Path
import argparse,importlib.util,json,hashlib
import numpy as np,pandas as pd
from decimal import Decimal
def main(stable,out):
 out.mkdir(parents=True,exist_ok=True);spec=importlib.util.spec_from_file_location('stable',stable);st=importlib.util.module_from_spec(spec);spec.loader.exec_module(st)
 rows=[];witness=[]
 for dt in [.1,.05,.025]:
  for period in [2.,4.,8.]:
   t=np.arange(-10,dt*2.5,dt);idx=int(np.argmin(abs(t)));t=t-t[idx]
   phi=2*np.pi*t/period; template=np.sin(phi) # q=0 at target; derivative nonzero
   # quantize once, then scale exactly with integer arithmetic
   I,sc=st.integer_positions(template.reshape(-1,1))
   I[idx]=0
   p0=st.pipeline(I,sc,dt);S=p0['S'][idx];theta=float(p0['Theta'][idx]);assert S>0
   limiting_beta=complex(np.log(np.exp(np.longdouble(1))/(np.exp(np.longdouble(1))+S))*(np.cos(theta)+1j*np.sin(theta)))
   prev=None
   for exponent in range(0,13):
    a=10.**(-exponent);p=st.pipeline(I,sc*10**exponent,dt);b=complex(p['b'][idx]);j=float(np.real(p['beta'][idx]*np.exp(-1j*p['Theta'][idx])))
    assert abs(float(p['Theta'][idx])-theta)<1e-12
    if prev is not None:assert j<prev+1e-14
    prev=j
    for m in [1,12,48]:
     E=.5*m*(2*np.pi/period)**2*a*a
     for eta in [1e-3,1e-5]:
      # finite history up to derivative support; common reported q/2 gives indistinguishability if a max <= 2 eta
      qmax=a*float(np.max(np.abs(template[:idx+2])));compatible=qmax<=2*eta
      rows.append(dict(dt=dt,period_s=period,amplitude_m=a,mass_kg=m,energy_J=E,theta=theta,b_re=b.real,b_im=b.imag,b_abs=abs(b),limit_b_abs=abs(limiting_beta)*st.PC,limit_error_W_nat=abs(b-st.PC*limiting_beta),eta_m=eta,rest_indistinguishable=bool(compatible),minimax_b_error_W_nat=abs(b)/2 if compatible else 0,energy_detectability_lower_J=.5*m*(2*np.pi/period)**2*(2*eta/float(np.max(abs(template[:idx+2]))))**2))
   rest=st.pipeline(np.zeros_like(I),sc,dt);assert rest['b'][idx]==0
   witness.append(dict(dt=dt,period_s=period,theta=theta,limiting_b_re=limiting_beta.real*st.PC,limiting_b_im=limiting_beta.imag*st.PC,limiting_b_abs=abs(limiting_beta)*st.PC,rest_b_abs=0))
 d=pd.DataFrame(rows);d.to_csv(out/'scenarios.csv',index=False);pd.DataFrame(witness).to_csv(out/'limites.csv',index=False)
 tiny=d[d.amplitude_m==1e-12];amb=d[d.rest_indistinguishable]
 m=dict(rows=len(d),families=len(witness),scalar_distinct_histories=9*13,limiting_b_abs_min=float(tiny.limit_b_abs.min()),limiting_b_abs_max=float(tiny.limit_b_abs.max()),max_limit_error_at_1e_12=float(tiny.limit_error_W_nat.max()),minimax_bound_min=float(tiny.minimax_b_error_W_nat.min()),minimax_bound_max=float(tiny.minimax_b_error_W_nat.max()),ambiguous_rows=len(amb),source_sha256=hashlib.sha256(stable.read_bytes()).hexdigest(),note='Analytic conservative oscillator, sample phase fixed, R=0 loss ideal; not hardware evidence. Energy bound for discrimination not physical production cost. Finite differences preserved.')
 (out/'manifest.json').write_text(json.dumps(m,indent=2));print(json.dumps(m,indent=2))
 import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
 fig,axs=plt.subplots(1,2,figsize=(10,4));g=d[(d.dt==.025)&(d.mass_kg==12)&(d.eta_m==1e-3)]
 for per,h in g.groupby('period_s'):
  axs[0].semilogx(h.energy_J,h.b_abs,'o-',label=f'T={per:g}s');axs[1].semilogx(h.energy_J,h.minimax_b_error_W_nat,'o-',label=f'T={per:g}s')
 axs[0].set(xlabel='Énergie de préparation (J)',ylabel='|b| à la phase fixée (W·nat)',title='Branche non fermée au repos');axs[1].set(xlabel='Énergie de préparation (J)',ylabel='Borne erreur pire cas (W·nat)',title='Bruit borné, mesure ±1 mm')
 for ax in axs: ax.legend(fontsize=8);ax.grid(alpha=.2)
 fig.tight_layout();fig.savefig(out/'frontiere.png',dpi=130)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stable',required=True,type=Path);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats');a=p.parse_args();main(a.stable,a.out)
