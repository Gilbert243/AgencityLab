import json,numpy as np
from pathlib import Path
p=Path('/tmp/rm018_summary.json')
d=json.loads(p.read_text())
E=np.e
ref=[]
for n in range(1,13):
 def b(t):
  x=.5/n*np.sin(n*t);v=.5*np.cos(n*t);a=-n*n*x;j=-n*n*v
  D=np.sqrt(v*v+a*a+(v*a+a*j)**2)
  return np.log((E+D)/(E+1))
 h=1e-5/max(1,(n/3)**2)
 c=(2*b(0)-5*b(-h)+4*b(-2*h)-b(-3*h))/h**2
 th=(.5**2*(n**4-n*n)+n**4*(n*n-1)**2*.5**4)/(.5*(E+.5))
 ref.append(dict(n=n,h=h,b_ddot_backward=c,theory=th,relative_error=abs(c/th-1) if th else None))
d['curvature_refinement']=ref
# Re-use the exact source functions, not a new model. Load definitions through before the test loop.
src=Path('/tmp/rm018.py').read_text()
exec(src.split('m=2.;Pc=1.')[0])
exec(src[src.index('c=299792458.'):src.index('mus=np.linspace')])
rows=np.loadtxt('/tmp/rm018_gravity.csv',delimiter=',',skiprows=1)
refined=[]
for mu in [.4,.495,.5,.505,.6,1.]:
 a=rows[np.isclose(rows[:,0],mu,atol=1e-12,rtol=0)]
 b=np.array(orbit(mu,N=1024))
 refined.append(dict(mu=mu,max_beta_error=float(np.max(np.hypot(a[:,2]-b[:,2],a[:,3]-b[:,3]))),max_delta_beta_error=float(np.max(np.hypot(a[:,5]-b[:,5],a[:,6]-b[:,6])))))
d['convergence']=refined
p.write_text(json.dumps(d,indent=2))
print('curvature',max(r['relative_error'] for r in ref if r['relative_error'] is not None))
print('convergence',refined)
