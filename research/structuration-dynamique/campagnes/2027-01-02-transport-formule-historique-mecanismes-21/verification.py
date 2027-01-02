"""Forward geometry of historical b; no fitting, no physical measurements."""
import json, numpy as np
from pathlib import Path
D=4
def basis(t):
    x=t/4
    return np.array([1,x,x*x,x*x*x]),np.array([0,1,2*x,3*x*x])/4,np.array([0,0,2,6*x])/16
def rk4(rhs,z,t,h):
    k1=rhs(t,z); k2=rhs(t+h/2,z+h*k1/2); k3=rhs(t+h/2,z+h*k2/2); k4=rhs(t+h,z+h*k3)
    return z+h*(k1+2*k2+2*k3+k4)/6
def coeff_rhs(t,z):
    q,v,i=z[:12].reshape(3,4); Q=z[12:].reshape(4,4); r=basis(t)[0]
    return np.r_[v,i-v,r-i,(np.outer(i,i)+np.outer(v,v)-Q).ravel()]
def direct_rhs(t,z,a):
    q,v,i,U=z; r=basis(t)[0]@a
    return np.array([v,i-v,r-i,i*i+v*v-U])
def integrate(rhs,z,h):
    N=round(4/h); ts=np.linspace(0,4,N+1); Z=[z.copy()]
    for t in ts[:-1]: Z.append(rk4(rhs,Z[-1],t,h))
    return ts,np.array(Z)
def coeff_read(t,z):
    q,v,i=z[:12].reshape(3,4); Q=z[12:].reshape(4,4)
    r,dr,ddr=basis(t); dv=i-v; di=r-i; ddv=di-dv; ddi=dr-di
    dQ=np.outer(i,i)+np.outer(v,v)-Q
    ddQ=np.outer(di,i)+np.outer(i,di)+np.outer(dv,v)+np.outer(v,dv)-dQ
    return [(np.array([q,v]),np.array([v,dv]),np.array([dv,ddv])),
            (Q.reshape(1,16),dQ.reshape(1,16),ddQ.reshape(1,16)),
            (np.array([r+v,i]),np.array([dr+dv,di]),np.array([ddr+ddv,ddi]))]
def direct_read(t,z,a):
    q,v,i,U=z; r,dr,ddr=[x@a for x in basis(t)];dv=i-v;di=r-i;ddv=di-dv;ddi=dr-di
    dU=i*i+v*v-U;ddU=2*i*di+2*v*dv-dU
    return [(np.array([q,v]),np.array([v,dv]),np.array([dv,ddv])),
            (np.array([U]),np.array([dU]),np.array([ddU])),
            (np.array([r+v,i]),np.array([dr+dv,di]),np.array([ddr+ddv,ddi]))]
def center(x): return x-x.mean(axis=0)
def gram(a,b): return np.einsum('tci,tcj->ij',a,b)
def corr_mats(a,b):
    x,y=center(a),center(b)
    return gram(x,y),gram(x,x),gram(y,y)
def corr_from_mats(mats,c):
    C,P,Q=mats
    if not np.any(c): return 0.
    p,q=c@P@c,c@Q@c
    if p<=0 or q<=0: return 0.
    return float(np.clip((c@C@c)/np.sqrt(p*q),-1,1))
def corr_direct(a,b):
    x,y=center(a),center(b);d=np.linalg.norm(x)*np.linalg.norm(y)
    return 0. if d==0 else float(np.clip(np.sum(x*y)/d,-1,1))
def beta(M,O,X,A):
    S=np.hypot(M,O);dyn=np.hypot(np.linalg.norm(X),np.dot(A,X))
    val=0j if S==0 else np.log1p((dyn-S)/(np.e+S))*(M+1j*O)/S
    return val, float(dyn), float(S)
def pack(carr,k,n):
    u,x,a=carr
    return corr_mats(u[k-n+1:k+1],u[k-2*n+1:k-n+1]),corr_mats(u[k-n+1:k+1],x[k-2*n+1:k-n+1]),x[k],a[k]
def ev(pack,c):
    m,o,x,a=pack
    return beta(corr_from_mats(m,c),corr_from_mats(o,c),x@c,a@c)
def direct_ev(arr,k,n):
    u,x,a=arr
    return beta(corr_direct(u[k-n+1:k+1],u[k-2*n+1:k-n+1]),corr_direct(u[k-n+1:k+1],x[k-2*n+1:k-n+1]),x[k],a[k])
def run(h):
    t,Z=integrate(coeff_rhs,np.zeros(28),h)
    cs=list(zip(*(coeff_read(s,z) for s,z in zip(t,Z))))
    cs=[tuple(np.array([x[j] for x in block]) for j in range(3)) for block in cs]
    ks=[round(v/h) for v in [2,2.5,3,3.5,4]];n=round(1/h);pks=[[pack(arr,k,n) for arr in cs] for k in ks]
    rng=np.random.default_rng(21)
    aa=[np.zeros(4),np.array([.7,-.4,.3,.2]),np.array([-.7,.4,-.3,-.2])]+[rng.uniform(-1,1,4) for _ in range(32)]
    err=0.; checks=0; scalecheck=0.; inversion_error=0.; cross_error=0.; cross_checks=0; vals=[]
    for a in aa:
        _,zd=integrate(lambda t,z:direct_rhs(t,z,a),np.zeros(4),h)
        ds=list(zip(*(direct_read(s,z,a) for s,z in zip(t,zd))))
        ds=[tuple(np.array([x[j] for x in block]) for j in range(3)) for block in ds]
        c=[a,np.outer(a,a).ravel(),a];v=[]
        for k,p in zip(ks,pks):
            line=[]
            for j in range(3):
                predicted,dd,S=ev(p[j],c[j]); actual,_,_=direct_ev(ds[j],k,n)
                err=max(err,abs(predicted-actual)); checks+=1;line.append([float(predicted.real),float(predicted.imag)])
                if np.any(a):
                    xx=p[j][2]@c[j];ax=p[j][3]@c[j]
                    for l in (.25,.5,2.):
                        lpower=l**(2 if j==1 else 1)
                        _,D2,_=ev(p[j],c[j]*lpower)
                        derived=np.hypot(lpower*np.linalg.norm(xx),lpower*lpower*np.dot(ax,xx))
                        scalecheck=max(scalecheck,abs(D2-derived))
            if np.any(a) and np.linalg.norm(p[0][2]@c[0])>1e-5:
                M=corr_from_mats(p[0][0],c[0]); O=corr_from_mats(p[0][1],c[0])
                S=np.hypot(M,O)
                if S>1e-8:
                    direction=(M+1j*O)/S
                    X=p[0][2]@c[0]; A=p[0][3]@c[0]; x=np.dot(X,X); z=np.dot(A,X)**2
                    for lam in (.25,.5,2.):
                        observed=ev(p[0],lam*a)[0]
                        J=(observed*direction.conjugate()).real
                        dd=(np.e+S)*np.expm1(J)+S
                        pp=2*dd*dd/(x+np.sqrt(x*x+4*z*dd*dd))
                        rec=np.sqrt(pp)
                        inversion_error=max(inversion_error,abs(rec-lam))
                        for j in (1,2):
                            powr=2 if j==1 else 1
                            est=ev(p[j],c[j]*rec**powr)[0]
                            actual=ev(p[j],c[j]*lam**powr)[0]
                            cross_error=max(cross_error,abs(est-actual));cross_checks+=1
            v.append(line)
        vals.append(v)
    parity=float(np.max(np.abs(np.array(vals[1])-np.array(vals[2]))))
    assert err<1e-8 and parity<1e-12 and scalecheck<1e-9 and inversion_error<1e-8 and cross_error<1e-8
    return dict(dt=h,comparisons=checks,max_complex_error=float(err),sign_symmetry_error=parity,max_scaling_D_error=float(scalecheck),inversion_error=float(inversion_error),cross_error=float(cross_error),cross_checks=cross_checks,example_at_4s=vals[1][-1])
if __name__=='__main__':
    print(json.dumps([run(h) for h in (.02,.01,.005)],indent=2))
