import json
from fractions import Fraction as F
from itertools import product
import numpy as np
def I(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):return [list(x) for x in zip(*A)]
def mm(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def sc(A,k):return [[k*x for x in row] for row in A]
def qrot(q):
    t,x,y,z=map(F,q); n=t*t+x*x+y*y+z*z
    return [[(t*t+x*x-y*y-z*z)/n,2*(x*y-t*z)/n,2*(x*z+t*y)/n],
            [2*(x*y+t*z)/n,(t*t-x*x+y*y-z*z)/n,2*(y*z-t*x)/n],
            [2*(x*z-t*y)/n,2*(y*z+t*x)/n,(t*t-x*x-y*y+z*z)/n]]
def jfrom(R):
    # grouped x1,x2,x3,y1,y2,y3; physical sectors (j,j+3)
    return [[F(0)]*3+[-x for x in row] for row in tr(R)]+[row+[F(0)]*3 for row in R]
def check(J):
    assert tr(J)==sc(J,-1) and mm(J,J)==sc(I(6),-1)
    c=[J[j+3][j] for j in range(3)]
    for s in product((-1,1),repeat=3):
        if s[0]*s[1]*s[2]<0:
            assert sum(a*b for a,b in zip(s,c))<=1
    w=[(1+c[0]+c[1]+c[2])/4,(1+c[0]-c[1]-c[2])/4,(1-c[0]+c[1]-c[2])/4,(1-c[0]-c[1]+c[2])/4]
    assert min(w)>=0 and sum(w)==1
    leak=[]
    for j in range(3):
        jj=[j,j+3]
        total=sum(J[k][l]**2 for l in jj for k in range(6) if k not in jj)
        assert total==2*(1-c[j]**2)
        leak.append(total)
    return c,w,leak
def construct(J):
    # A SPD diagonal; B symmetric strictly diagonally dominant around 1/2 I.
    d=[F(i+1,7) for i in range(6)]
    A=[[d[i] if i==j else F(0) for j in range(6)] for i in range(6)]
    H=[[J[i][j]/(d[i]-d[j]) if i!=j else F(0) for j in range(6)] for i in range(6)]
    assert H==tr(H)
    R=max(sum(abs(v) for v in row) for row in H)
    eps=F(1,4)/max(1,R)
    B=[[F(i==j,2)+eps*H[i][j] for j in range(6)] for i in range(6)]
    assert all(sum(abs(B[i][j]) for j in range(6) if i!=j)<=F(1,4) for i in range(6))
    assert sub(mm(A,B),mm(B,A))==sc(J,eps)
    return eps,A,B
out=[]
for q in product(range(-2,3),repeat=4):
    if not any(q): continue
    R=qrot(q); assert mm(R,tr(R))==I(3)
    J=jfrom(R); c,w,leak=check(J)
    n=sum(x*x for x in q)
    assert w==[F(x*x,n) for x in q]
    construct(J);out.append(c)
# Exact opposite cyclic orientations, identical local data.
examples=[]
for name,q in [('aligned',(1,0,0,0)),('cyclic',(1,1,1,1)),('inverse_cycle',(1,-1,-1,-1)),('double_flip',(0,1,0,0)),('partial',(2,1,1,1)),('reverse_local',(0,1,1,1))]:
    R=qrot(q);J=jfrom(R);c,w,leak=check(J);eps,A,B=construct(J)
    T=mm(A,B);x=[F(1)]+[F(0)]*5;y=[row[0] for row in T];jx=[row[0] for row in J]
    local=[[sum(x[k]*y[k] for k in [j,j+3]),sum(J[k][j]*x[j]*y[k]+J[k][j+3]*x[j+3]*y[k] for k in [j,j+3])] for j in range(3)]
    global_pair=[sum(xi*yi for xi,yi in zip(x,y)),sum(xi*yi for xi,yi in zip(jx,y))]
    examples.append(dict(name=name,quaternion=q,c=list(map(str,c)),barycentric=list(map(str,w)),leak=list(map(str,leak)),epsilon=str(eps),local_pair=[list(map(str,v)) for v in local],global_pair=list(map(str,global_pair)),R=[[str(v) for v in rr] for rr in R]))
assert examples[1]['c']==examples[2]['c']==['0']*3
assert examples[1]['R']!=examples[2]['R']
assert all(v[1]=='0' for v in examples[1]['local_pair']) and examples[1]['global_pair'][1]!='0'
# More general SO(6) conjugations, not restricted to the quaternion construction.
rng=np.random.default_rng(22); J0=np.array(jfrom(I(3)),float)
minw=1.; err=0.
for _ in range(500):
    O,_=np.linalg.qr(rng.normal(size=(6,6)))
    if np.linalg.det(O)<0:O[:,0]*=-1
    J=O@J0@O.T;c=np.array([J[j+3,j] for j in range(3)])
    for s in product((-1,1),repeat=3):
        if np.prod(s)<0: assert np.dot(s,c)<=1+1e-12
    w=np.array([1+c.sum(),1+c[0]-c[1]-c[2],1-c[0]+c[1]-c[2],1-c[0]-c[1]+c[2]])/4
    minw=min(minw,w.min())
    for j in range(3):
        jj=[j,j+3];kk=[k for k in range(6) if k not in jj]
        err=max(err,abs(np.linalg.norm(J[np.ix_(kk,jj)])**2-2*(1-c[j]**2)))
assert minw>=-1e-12 and err<1e-12
print(json.dumps(dict(rational_cases=len(out),numerical_general_cases=500,min_barycentric_general=float(minw),max_defect_error=float(err),examples=examples),indent=2))
