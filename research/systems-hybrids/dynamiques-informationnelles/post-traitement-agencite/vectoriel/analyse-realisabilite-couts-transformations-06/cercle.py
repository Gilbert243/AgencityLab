"""Vérification analytique de transformation circulaire avec le pipeline historique non modifié."""
import argparse, csv, importlib.util, json
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('--pipeline',default='../vectoriel/stabilisation/calcul_stable.py')
p.add_argument('--out',default='resultats')
a=p.parse_args()
sp=importlib.util.spec_from_file_location('historique',a.pipeline)
mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
out=Path(a.out);out.mkdir(exist_ok=True,parents=True)
rows=[]
for h in (0.1,0.05,0.025):
    for v in (.2,.5,1.,2.,4.):
        for magnitude in (.32,.92,1.7,2*np.pi/mod.W,3.4,4.212,5.913):
            for sign in (-1,1):
                omega=sign*magnitude
                # Speed chosen according to centered stencil, fixing D independently of omega.
                radius=v*h/abs(np.sin(omega*h))
                t=np.arange(round(4*mod.W/h)+1)*h
                r=np.column_stack((radius*np.cos(omega*t),radius*np.sin(omega*t),np.zeros_like(t)))
                I,scale=mod.integer_positions(r.astype(str))
                z=mod.pipeline(I,scale,h)
                select=np.arange(2*round(mod.W/h),len(t)-1)
                target_orientation=np.exp(1j*abs(omega)*mod.W)
                D=mod.TAU*v/mod.AREF
                expected=mod.PC*np.log((np.e+D)/(np.e+1))*target_orientation
                b_error=float(np.max(np.abs(z['b'][select]-expected)))
                phase_error=float(np.max(np.abs(z['U'][select]-target_orientation)))
                norm_error=float(np.max(np.abs(z['S'][select]-1)))
                rows.append(dict(dt=h,centered_speed=v,omega=omega,radius=radius,
                                 physical_speed=radius*abs(omega),physical_K=mod.MU*(radius*omega)**2/2,
                                 force=mod.MU*radius*omega**2,
                                 expected_b_real=expected.real,expected_b_imag=expected.imag,
                                 observed_b_error=b_error,phase_error=phase_error,norm_error=norm_error))
with (out/'transformations_circulaires.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
res=dict(cases=len(rows),max_errors={k:max(x[k] for x in rows) for k in ('observed_b_error','phase_error','norm_error')})
assert res['max_errors']['observed_b_error']<1e-9
assert res['max_errors']['phase_error']<1e-9
print(json.dumps(res,indent=2))
(out/'manifest_cercle.json').write_text(json.dumps(res,indent=2))
