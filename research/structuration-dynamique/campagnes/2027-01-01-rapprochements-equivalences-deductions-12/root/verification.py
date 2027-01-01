"""Checks finite-dimensional results in rapport.md; no physical experiments."""
import itertools
import json
import numpy as np
rng=np.random.default_rng(1201)
errs={"gram":0.0,"cost":0.0,"threshold":0.0,"positive_root":0.0,"support":0.0}
cases=0
for n,m in itertools.product(range(1,7), repeat=2):
    for rank in range(1,min(n,m)+1):
        for _ in range(5):
            U,_=np.linalg.qr(rng.normal(size=(m,m)))
            V,_=np.linalg.qr(rng.normal(size=(n,n)))
            M=U[:,:rank] @ np.diag(np.arange(1,rank+1)) @ V[:,:rank].T
            Q,_=np.linalg.qr(rng.normal(size=(n,n)))
            N=M@Q
            G=M@M.T
            y=M@rng.normal(size=n)
            w=rng.normal(size=m)
            e=np.linalg.norm(M.T@w)-np.linalg.norm(N.T@w)
            c=np.linalg.norm(np.linalg.pinv(N)@y)**2
            errs["gram"]=max(errs["gram"],float(np.max(np.abs(G-N@N.T))))
            errs["cost"]=max(errs["cost"],abs(c-float(y@np.linalg.pinv(G)@y)))
            errs["support"]=max(errs["support"],abs(e))
            d=M-N
            _,s,vh=np.linalg.svd(d,full_matrices=False)
            if s[0]>1e-10:
                v=vh[0]/s[0]
                errs["threshold"]=max(errs["threshold"],abs(np.linalg.norm(d@v)-1.0))
            T=U[:,:rank]@np.diag(np.arange(1,rank+1))@U[:,:rank].T
            vals,vec=np.linalg.eigh(T@T)
            root=(vec*np.sqrt(np.maximum(vals,0)))@vec.T
            errs["positive_root"]=max(errs["positive_root"],float(np.linalg.norm(root-T)))
            cases+=1
assert errs["positive_root"]<1e-6 and all(v<1e-10 for k,v in errs.items() if k!="positive_root")
P=np.diag([2.,1.]); N=np.diag([-2.,1.])
assert np.array_equal(P@P.T,N@N.T)
Jmin=1/np.linalg.norm(P-N,2)**2
assert Jmin==.0625
a=np.array([[1.],[1.]]); c=np.array([[1.],[-1.]])
assert np.array_equal(np.diag(a@a.T),np.diag(c@c.T))
assert (a@a.T)[0,1]==1 and (c@c.T)[0,1]==-1
M=np.array([[3.,1.],[1.,2.]]); N=np.array([[3.,-1.],[-1.,2.]])
assert min(np.linalg.eigvalsh(M))>0 and min(np.linalg.eigvalsh(N))>0
assert np.array_equal(np.diag(M@M.T),np.diag(N@N.T))
assert (M@M.T)[0,1]==5 and (N@N.T)[0,1]==-5
sets=[set(x for x in itertools.product([-1,1],repeat=3) if np.prod(x)==sign) for sign in [1,-1]]
for i,j in itertools.combinations(range(3),2):
    assert set((x[i],x[j]) for x in sets[0])==set((x[i],x[j]) for x in sets[1])
assert not sets[0].intersection(sets[1])
print(json.dumps({"linear_cases":cases,"max_errors":errs,"same_gram_distinction_cost":Jmin,"mixed_cross_gram":[5,-5],"parity_cases":[len(x) for x in sets],"status":"PASS"},sort_keys=True,indent=2))
