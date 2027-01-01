"""Exact cost calibration in passive 3-port devices + synthetic noise test.
No agencity formula or new physical law asserted. Python 3 + numpy.
"""
import numpy as np
import json,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(20270101)
K=np.eye(3)
E=np.eye(3)
probes=np.vstack([E,*[(E[i]+E[j])/np.sqrt(2) for i,j in [(0,1),(0,2),(1,2)]]])
pairs=[(0,1),(0,2),(1,2)]
def cost(D,q,T):
    return .5*q@K@q+q@D@q/T
def calibrate(y):
    # unit horizon; subtract known spring storage 0.5, unit targets.
    z=np.array(y)-.5
    d=np.diag(z[:3])
    for z_ij,(i,j) in zip(z[3:],pairs):
        d[i,j]=d[j,i]=z_ij-(z[i]+z[j])/2
    return d
def rows(D):
    return [cost(D,q,1) for q in probes]
def sample_D():
    U,_=np.linalg.qr(rng.normal(size=(3,3)))
    return U@np.diag(rng.uniform(.5,3,3))@U.T
DA=np.array([[2,1,0],[1,2,0],[0,0,2.]])
DB=np.array([[2,-1,0],[-1,2,0],[0,0,2.]])
qplus=(E[0]+E[1])/np.sqrt(2); qminus=(E[0]-E[1])/np.sqrt(2)
for p in E: assert np.isclose(cost(DA,p,1),cost(DB,p,1))
np.testing.assert_allclose(np.linalg.eigvalsh(DA),np.linalg.eigvalsh(DB))
assert cost(DA,qplus,1)>2>cost(DB,qplus,1)
assert cost(DB,qminus,1)>2>cost(DA,qminus,1)
examples=[]
for label,q in [('x',E[0]),('y',E[1]),('z',E[2]),('x+y',qplus),('x-y',qminus)]:
    examples.append(dict(task=label,cost_A_J=cost(DA,q,1),cost_B_J=cost(DB,q,1),feasible_A=bool(cost(DA,q,1)<=2),feasible_B=bool(cost(DB,q,1)<=2)))
with (ROOT/'exemples.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=examples[0]);w.writeheader();w.writerows(examples)
# Probe design: map symmetric matrices to quadratic forms.
H=np.array([[x*x,y*y,z*z,2*x*y,2*x*z,2*y*z] for x,y,z in probes])
assert np.linalg.matrix_rank(H)==6
# 500 independent model systems; 100 future random unit targets with T in [0.5,2]
err6=[];err3=[];err_noise=[];false3=0;false_noise=0;total=0;max_exact=0
for i in range(500):
    D=sample_D(); y=np.array(rows(D)); dh=calibrate(y)
    # Baseline 3 separate probes assumes no cross coupling.
    d3=np.diag(y[:3]-.5)
    dn=calibrate(y*(1+rng.normal(0,.01,6)))
    Q=rng.normal(size=(100,3));Q/=np.linalg.norm(Q,axis=1)[:,None]
    T=rng.uniform(.5,2,100)
    truth=np.array([cost(D,q,t) for q,t in zip(Q,T)])
    for M,errs in [(dh,err6),(d3,err3),(dn,err_noise)]:
      p=np.array([cost(M,q,t) for q,t in zip(Q,T)]);errs.extend(abs(p-truth)/truth)
      if M is d3: false3+=np.count_nonzero((p<=2)!=(truth<=2))
      if M is dn: false_noise+=np.count_nonzero((p<=2)!=(truth<=2))
    total+=len(truth)
res=dict(systems=500,unseen_tasks=total,seed=20270101,probe_rank=int(np.linalg.matrix_rank(H)),noise='independent relative Gaussian sd=1% on six work readings, synthetic',
         methods={name:{'median_relative_error':float(np.median(x)), 'p95_relative_error':float(np.quantile(x,.95)), 'maximum_relative_error':float(np.max(x))} for name,x in [('six_probes_exact',err6),('three_axis_probes_diagonal_assumption',err3),('six_probes_with_noise',err_noise)]},
         misclassified_budget_2J_three_axes=int(false3),misclassified_budget_2J_six_noisy=int(false_noise))
assert max(err6)<1e-12
(ROOT/'resultats.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps(res,indent=2))
