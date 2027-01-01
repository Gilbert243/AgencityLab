import itertools,json
import sympy as s
def mat(n,edges,gs,ss,ks):
    D=s.zeros(n,len(edges))
    for j,(u,v) in enumerate(edges): D[u,j]=1;D[v,j]=-1
    G=s.diag(*gs);S=s.diag(*ss);K=s.diag(*ks)
    C=s.Matrix.hstack(*D.nullspace()) if D.nullspace() else s.zeros(len(edges),0)
    H=C.T*S*D.T
    R=C*(C.T*G.inv()*C).inv()*C.T if C.cols else s.zeros(len(edges))
    A=D*K*D.T; M=D*S*R*S*D.T
    # verify direct electrical elimination, grounding last node
    E=D[:-1,:]
    M2=D*S*(G-G*E.T*(E*G*E.T).inv()*E*G)*S*D.T
    assert M==M2 and M.rank()==H.rank() and M.rank()<=len(edges)-n+1
    return A,M,H
def red(L,bb):
    ii=[i for i in range(L.rows) if i not in bb]
    return L.extract(bb,bb)-L.extract(bb,ii)*L.extract(ii,ii).inv()*L.extract(ii,bb) if ii else L
ncase=0; nonzero=0
for edges,n in [([(0,1),(1,2)],3), ([(0,1),(1,2),(2,0)],3), ([(0,1),(0,1)],2), ([(0,1),(1,2),(2,0),(2,3)],4)]:
    for ss in itertools.product(range(3),repeat=len(edges)):
        A,M,H=mat(n,edges,[1]*len(edges),ss,[1]*len(edges))
        ncase+=1; nonzero+=bool(M.rank())
        # all simple cycles in these examples correspond to first 3 or all parallel edges; bridges unrestricted
        if len(edges)==n-1: assert M==s.zeros(n)
        else: assert (M==s.zeros(n))==(len(set(ss[:2 if n==2 else 3]))==1)
        for u,v in itertools.combinations(range(n),2):
            bb=[u,v]; delta=red(A+M,bb)-red(A,bb)
            assert delta[0,0]>=0 and delta==delta[0,0]*s.Matrix([[1,-1],[-1,1]])
            ii=[i for i in range(n) if i not in bb]
            z=s.zeros(n,1);z[u]=1
            if ii:
                q=-A.extract(ii,ii).inv()*A.extract(ii,bb)*s.Matrix([1,0])
                for k,j in enumerate(ii): z[j]=q[k]
            assert (delta==s.zeros(2))==(M*z==s.zeros(n,1))
A,M,H=mat(3,[(0,1),(1,2),(2,0)],[1,1,1],[1,3,2],[1,1,1])
print(json.dumps({"exact_networks":ncase,"nonzero_correction":nonzero,"triangle_full_correction":str(M),"triangle_boundary_02":str(red(A+M,[0,2])-red(A,[0,2])),"triangle_boundary_01":str(red(A+M,[0,1])-red(A,[0,1]))},indent=2))
