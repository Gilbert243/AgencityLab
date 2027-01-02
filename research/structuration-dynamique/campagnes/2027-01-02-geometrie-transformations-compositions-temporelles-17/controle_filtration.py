"""Exact synthetic controls for Campaign 17. No measured or fitted b."""
from fractions import Fraction as Q
from itertools import product
from random import Random
import json


def identity(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def matmul(A, B): return [[sum(u*v for u,v in zip(row,col)) for col in zip(*B)] for row in A]
def transpose(A): return [list(col) for col in zip(*A)]
def add(A,B): return [[u+v for u,v in zip(x,y)] for x,y in zip(A,B)]
def sub(A,B): return [[u-v for u,v in zip(x,y)] for x,y in zip(A,B)]
def mv(A,v): return [sum(u*w for u,w in zip(row,v)) for row in A]
def gram(R): return matmul(transpose(R), R)
def rref(A, n):
    M=[[Q(x) for x in row] for row in A]; i=0; piv=[]
    for j in range(n):
        k=next((k for k in range(i,len(M)) if M[k][j]),None)
        if k is None: continue
        M[i],M[k]=M[k],M[i]; d=M[i][j]; M[i]=[x/d for x in M[i]]
        for k in range(len(M)):
            if k!=i and M[k][j]:
                d=M[k][j]; M[k]=[x-d*y for x,y in zip(M[k],M[i])]
        piv.append(j); i+=1
        if i==len(M): break
    return M[:i],piv

def rank(A,n): return len(rref(A,n)[1])
def kernel(A,n):
    M,piv=rref(A,n); basis=[]
    for j in range(n):
        if j in piv: continue
        v=[Q(0)]*n; v[j]=Q(1)
        for i,p in enumerate(piv): v[p]=-M[i][j]
        basis.append(v)
    return basis

def iterate(R, gens, steps, n):
    V=[list(x) for x in R]; history=[rank(V,n)]; spaces=[rref(V,n)[0]]
    for _ in range(steps):
        V=rref(V + [x for g in gens for x in matmul(V,g)],n)[0]
        history.append(len(V)); spaces.append(V)
    return history,spaces

def check():
    # R is a selected effective reading, not the entire structural state.
    n=5; R=identity(n)[:3]; A=identity(n); B=identity(n)
    A[0][3]=1; B[3][4]=1
    h,spaces=iterate(R,[A,B],4,n)
    assert h==[3,4,5,5,5]
    x=[0,0,0,0,1]
    assert mv(R,mv(A,x))==mv(R,mv(B,x))==[0,0,0]
    assert mv(R,mv(matmul(A,B),x))==[1,0,0]
    assert mv(R,mv(matmul(B,A),x))==[0,0,0]
    assert mv(R,mv(sub(matmul(A,B),matmul(B,A)),x))==[1,0,0]
    rng=Random(17); checks={'families':0,'kernel_transport':0,'plateau':0,'gram_rank':0,'coordinate_covariance':0}
    for n in range(2,7):
        for trial in range(30):
            R=[[rng.randint(-2,2) for _ in range(n)] for _ in range(1+(trial%min(3,n)))]; gens=[[[rng.randint(-2,2) for _ in range(n)] for _ in range(n)] for _ in range(2)]
            h,V=iterate(R,gens,n+1,n); checks['families']+=1
            assert all(a<=c for a,c in zip(h,h[1:])); assert h[n]==h[n+1]; assert h[n-h[0]]==h[-1]
            for k in range(len(h)-1):
                if h[k]==h[k+1]: assert len(set(h[k:]))==1; checks['plateau']+=1
            for j in range(n):
                if not V[j]: continue
                assert rank(gram(V[j]),n)==len(V[j]); checks['gram_rank']+=1
                for v in kernel(V[j+1],n):
                    for g in gens: assert all(z==0 for z in mv(V[j],mv(g,v))); checks['kernel_transport']+=1
            # Exact covariance for arbitrary non-orthogonal invertible shear S.
            S=identity(n); S[0][1]=2; Sinv=identity(n); Sinv[0][1]=-2
            Rt=matmul(R,S); gt=[matmul(matmul(Sinv,g),S) for g in gens]
            ht,Vt=iterate(Rt,gt,n+1,n); assert ht==h
            for v,vt in zip(V,Vt):
                if v: assert rref(matmul(v,S),n)[0]==vt; checks['coordinate_covariance']+=1
    return {'status':'exact rational checks, abstract linear systems; no physical validation or b estimates','witness_ranks':[3,4,5,5,5], 'single_readings':{'A':[0,0,0],'B':[0,0,0]},'compositions':{'A_after_B':[1,0,0],'B_after_A':[0,0,0]},'checks':checks}

if __name__=='__main__':
    print(json.dumps(check(),indent=2))
