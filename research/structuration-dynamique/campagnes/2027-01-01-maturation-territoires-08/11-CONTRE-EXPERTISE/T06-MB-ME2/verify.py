import numpy as np, json
from itertools import product
rng=np.random.default_rng(1701)
tests=[]
for n,m,rank,gamma in product([3,5],[3,4],[0,1,2],[0.2,1.0,3.0]):
    # Diagonal A0 puts its kernel and image in coordinate form; no illusory rank test.
    A0=np.zeros((m,n)); A0[:rank,:rank]=np.eye(rank)
    A1=rng.normal(size=(m,n))
    D=rng.normal(size=(n,n)); W=rng.normal(size=(n,n)); L0=D.T@D+W-W.T
    E=A1[rank:,rank:]
    Rlim=np.zeros((n,n))
    Rlim[rank:,rank:]=np.linalg.inv(np.eye(n-rank)+L0[rank:,rank:]+gamma*E.T@E)
    err=[]
    for t in [1e-2,1e-3,1e-4]:
        A=A0+t*A1
        lam=gamma/t**2
        M=L0+lam*A.T@A
        # Scaled block closure: external x and internal scaled flux w.
        B=np.block([[np.eye(n)+L0,A.T/t],[A/t,-np.eye(m)/gamma]])
        R=np.linalg.solve(B,np.vstack((np.eye(n),np.zeros((m,n)))))[:n]
        err.append(float(np.linalg.norm(R-Rlim,2)))
        assert np.allclose(R,np.linalg.solve(np.eye(n)+M,np.eye(n)),rtol=2e-6,atol=1e-7)
    assert err[-1]<0.003
    tests.append(err)
I=np.eye(2); J=np.array([[0.,-1.],[1.,0.]])
spectra={}
for k in [0.,0.5,1.,2.,10.]:
    inv=np.linalg.inv(I+k*J)
    G=np.block([[np.zeros((2,2)),I,np.zeros((2,2))],[-I,-I,-2*I],[-2*inv,np.zeros((2,2)),-inv]])
    eig=np.linalg.eigvals(G)
    assert np.max(eig.real)>0
    if k>0:
        assert not any((z.real>0 and abs(z.imag)<1e-8) for z in eig)
    spectra[str(k)]=[[float(z.real),float(z.imag)] for z in sorted(eig,key=lambda z:(z.real,z.imag))]
print(json.dumps({"resolvent_tests":len(tests),"max_error_by_t":np.max(tests,axis=0).tolist(),"spectra":spectra,"status":"PASS","material_experiments":0},indent=2))
