"""Independent closed-form continuum check of the no-closure example."""
from pathlib import Path
import sympy as S
import json
u=S.symbols('u', real=True)
w=S.Rational(5,2)
mass=S.Integer(12)
def centered(f):return S.simplify(f-S.integrate(f,(u,-w,0))/w)
def dot(f,g):return S.simplify(sum(S.integrate(a*c,(u,-w,0)) for a,c in zip(f,g))/w)
def corr(f,g):return S.simplify(dot(f,g)/S.sqrt(dot(f,f)*dot(g,g)))
out=[]
for amplitude in [1,2,5]:
 for speed in [0,3]:
  recent=[centered(amplitude*u**3),centered(-speed*u)]
  old=[centered(amplitude*(u-w)**3),centered(-speed*(u-w))]
  old_v=[centered(3*amplitude*(u-w)**2),centered(S.Integer(-speed))]
  M,O=corr(recent,old),corr(recent,old_v)
  structure=S.sqrt(M**2+O**2)
  d=S.Integer(speed) # at t0: v=(0,-speed), a=0; tau=Aref=1.
  j=S.log((S.E+d)/(S.E+structure))
  re=S.simplify(j*M/structure);im=S.simplify(j*O/structure)
  row=dict(amplitude=amplitude,boost_speed_m_s=speed,local_force_N=0,local_kinetic_J=int(mass*d*d/2),M_exact=str(M),O_exact=str(O),beta_re=float(re.evalf(25)),beta_im=float(im.evalf(25)),Theta=float(S.atan2(O,M).evalf(25)))
  out.append(row)
z=[x for x in out if x['boost_speed_m_s']==0];assert max(abs(x['beta_re']-z[0]['beta_re']) for x in z)<1e-15;assert max(abs(x['beta_im']-z[0]['beta_im']) for x in z)<1e-15
z=[x for x in out if x['boost_speed_m_s']==3];assert abs(z[0]['Theta']-z[1]['Theta'])>1e-4
print(json.dumps(out,indent=2));(Path(__file__).resolve().parent/'resultats/continuous_boost_review.json').write_text(json.dumps(out,indent=2)+'\n')
