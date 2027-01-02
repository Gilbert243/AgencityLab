import numpy as np,json,csv
from pathlib import Path
p=Path(__file__).parent
rng=np.random.default_rng(1902)
def Wbounds(k,r,z,m=1.):
 lam=1/r
 wm=k;wp=k*r
 cm=np.sum(wm*lam)/np.sum(wm);cp=np.sum(wp*lam)/np.sum(wp)
 V=np.sum(wm*(lam-cm)**2);U=np.sum(wp*(lam-cp)**2)
 j=np.dot(lam,z)/m
 E=np.sum(z*z/k)/2;P=np.sum(z*z/(k*r))
 Eb=m*m*j*j/(2*V);Pb=m*m*j*j/U
 zm=m*j*wm*(lam-cm)/V;zp=m*j*wp*(lam-cp)/U
 return j,E,P,Eb,Pb,zm,zp
records=[]
for n in range(2,9):
 for _ in range(200):
  k=rng.uniform(1,10,n);r=rng.uniform(.3,3,n)
  z=rng.normal(size=n)*1e-4;z-=z.mean()
  j,E,P,Eb,Pb,zm,zp=Wbounds(k,r,z)
  if abs(j)<1e-12:continue
  _,Em,_,Emb,_,_,_=Wbounds(k,r,zm)
  _,_,Pm,_,Pmb,_,_=Wbounds(k,r,zp)
  records.append(dict(n=n,energy_ratio=Eb/E,loss_ratio=Pb/P,energy_tight_error=abs(Em/Emb-1),loss_tight_error=abs(Pm/Pmb-1),energy_decomp_error=abs(E-Eb-np.sum((z-zm)**2/k)/2)/E,loss_decomp_error=abs(P-Pb-np.sum((z-zp)**2/(k*r)))/P))
def summarise(z):
 return dict(n=len(z),energy_min_ratio=min(q['energy_ratio'] for q in z),energy_median_ratio=float(np.median([q['energy_ratio'] for q in z])),loss_min_ratio=min(q['loss_ratio'] for q in z),loss_median_ratio=float(np.median([q['loss_ratio'] for q in z])),energy_bound_violations=sum(q['energy_ratio']>1+1e-10 for q in z),loss_bound_violations=sum(q['loss_ratio']>1+1e-10 for q in z),max_energy_tight_error=max(q['energy_tight_error'] for q in z),max_loss_tight_error=max(q['loss_tight_error'] for q in z),max_energy_decomp_error=max(q['energy_decomp_error'] for q in z),max_loss_decomp_error=max(q['loss_decomp_error'] for q in z))
d=json.loads((p/'rm019_summary.json').read_text())
d['bounds']={str(n):summarise([x for x in records if x['n']==n]) for n in range(2,9)}
for x in d['multi']:
 _,_,_,Eb,Pb,_,_=Wbounds(np.array([3.,5.,7.]),np.array([.5,1.,2.]),np.array(x['z']))
 x.update(E_bound=Eb,loss_bound=Pb)
(p/'rm019_summary.json').write_text(json.dumps(d,indent=2,default=lambda v:v.item()))
with (p/'rm019_bounds.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
print(json.dumps(d["bounds"],indent=2,default=lambda v:v.item()))
