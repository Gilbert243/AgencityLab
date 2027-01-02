import json, numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
p=Path(__file__).parent
exec((p/'rm019.py').read_text().split('# fixed material')[0])
k=np.array([3.,5.,7.]);r=np.array([.5,1.,2.]);A=mat(k,r)
B=np.linalg.svd(np.ones((1,3)))[2][1:].T
# fixed three-branch material, 720 directions modulo reflection, same q=v=a=0
N=720;t=np.arange(N)*np.pi/N;z=1e-4*(np.cos(t)[:,None]*B[:,0]+np.sin(t)[:,None]*B[:,1])
w=.5
bb=np.array([calc(trajectory(A,s),0,w,512) for s in z])
j=z@(1/r)/m
energy=np.sum(z*z/k,axis=1)/2
F=np.c_[bb.real,bb.imag]
# Angular-nearest interpolation of b, with calibrated lookup; no future information.
train=np.arange(0,N,2);test=np.arange(1,N,2)
tree=cKDTree(F[train]);di,nb=tree.query(F[test],k=2)
idx=train[nb[:,0]]
err_angle=np.minimum(abs(t[test]-t[idx]),np.pi-abs(t[test]-t[idx]))
# Known |jerk|, estimate energy from direction (jerk inferred from b cusp in exact limit)
pred=energy[idx]*(j[test]/j[idx])**2; keep=abs(j[test])>=.1*np.max(abs(j))
err=abs(pred/energy[test]-1)
# Look for far-separation but almost same b; exact closest pair at least 5 degrees apart.
diff=np.abs(t[:,None]-t[None,:]);diff=np.minimum(diff,np.pi-diff)
dist=np.abs(bb[:,None]-bb[None,:]);dist[diff<np.deg2rad(5)]=np.inf
a,b=np.unravel_index(np.argmin(dist),dist.shape)
# physical raw history baseline: two normalized velocity readings, same past, solve linear B coefficients.
R=np.vstack([(expm(A*tt)[1,2:]@B) for tt in [-.5,-.25]])
coeff=np.linalg.solve(R,np.array([(expm(A*tt)[1,2:]@z.T) for tt in [-.5,-.25]])).T
zest=coeff@B.T
raw=np.sum(zest*zest/k,axis=1)/2
res=dict(n=N,train=len(train),test=len(test),window=w,min_far_beta_dist=float(dist[a,b]),far_angle_deg=float(np.rad2deg(diff[a,b])),far_pair_beta=[bb[a].real,bb[a].imag,bb[b].real,bb[b].imag],angle_median_deg=float(np.rad2deg(np.median(err_angle))),angle_max_deg=float(np.rad2deg(err_angle.max())),energy_relative_error_median=float(np.median(err[keep])),energy_relative_error_p90=float(np.quantile(err[keep],.9)),energy_relative_error_max=float(np.max(err[keep])),energy_kept=int(keep.sum()),raw_max_energy_error=float(np.max(abs(raw/energy-1))),raw_condition=float(np.linalg.cond(R)))
# robustness feature noise only
rng=np.random.default_rng(1903);noise={}
for sig in [1e-5,1e-4,1e-3]:
 ee=[]
 for _ in range(50):
  _,i=tree.query(F[test]+rng.normal(0,sig,F[test].shape)); ix=train[i]
  ep=energy[ix]*(j[test]/j[ix])**2;ee.extend(abs(ep[keep]/energy[test][keep]-1))
 noise[str(sig)]={'median':float(np.median(ee)),'p90':float(np.quantile(ee,.9))}
res['noise']=noise
# Actual cusp estimate on each held-out direction, not merely true jerk.
Hhat=np.array([estimate(k,r,s,w,.0001)[3] for s in z[test]])
pred_actual=energy[idx]*j2(Hhat)/j[idx]**2
err_actual=abs(pred_actual/energy[test]-1)
res['joint_actual_cusp']={'median':float(np.median(err_actual[keep])),'p90':float(np.quantile(err_actual[keep],.9)),'max':float(np.max(err_actual[keep]))}

d=json.loads((p/'rm019_summary.json').read_text());d['direction']=res;(p/'rm019_summary.json').write_text(json.dumps(d,indent=2))
np.savetxt(p/'rm019_direction.csv',np.column_stack((t,z,j,energy,F)),delimiter=',',header='angle,z1,z2,z3,jerk,energy,beta_re,beta_im',comments='')
print(json.dumps(res,indent=2))
