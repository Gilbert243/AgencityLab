"""Campagne13 G: exact harmonic Gram reconstruction from historical vector b.
Read-only use of the archived stabilized engine; no parameter retuning.
Usage: python verify.py --stable /path/to/calcul_stable.py
"""
import argparse,hashlib,json,types
from pathlib import Path
import numpy as np
EXPECTED='193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688'
def load_engine(path):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==EXPECTED
    mod=types.ModuleType('historical');exec(compile(raw,'historical','exec'),mod.__dict__)
    return mod

def one_trace(engine,phasor,n,*,noise=None,mix=None):
    # The historical window W is fixed. Choose exactly one physical period W.
    w=engine.W; h=w/n; theta=2*np.pi*np.arange(3*n+3)/n
    q=engine.AREF*np.real(np.exp(1j*theta[:,None])*np.asarray(phasor)[None,:])
    if mix is not None:q+=engine.AREF*np.real(np.exp(3j*theta[:,None])*np.asarray(mix)[None,:])
    if noise is not None:q+=noise
    I,scale=engine.integer_positions(q)
    out=engine.pipeline(I,scale,h)
    sel=slice(2*n,3*n)
    b=np.asarray(out['b'][sel],complex)
    f=np.sum(np.asarray(out['X'][sel],float)**2,axis=1)
    return dict(theta=theta[sel],b=b,f=f,M=np.asarray(out['M'][sel],float),O=np.asarray(out['O'][sel],float),
                h=h,q=q[sel]/engine.AREF)

def parameters(engine,h,n):
    delta=2*np.pi/n
    alpha=engine.TAU*np.sin(delta)/h
    eta=4*engine.TAU**2*np.sin(delta/2)**2/h**2
    return alpha,eta/alpha

def coefficients(values,theta):
    return np.array([np.mean(values),2*np.mean(values*np.cos(2*theta)),2*np.mean(values*np.sin(2*theta))])

def from_f(c,alpha):
    c0,cc,cs=c
    return np.array([[c0-cc,-cs],[-cs,c0+cc]])/alpha**2

def estimate(engine,trace):
    theta=trace['theta']; n=len(theta); alpha,lam=parameters(engine,trace['h'],n)
    # This inversion is valid only in the declared M=1,O=0 branch.
    J=trace['b'].real/engine.PC
    D=1+(np.e+1)*np.expm1(J)
    y=D**2
    dc,cc,cs=coefficients(y,theta)
    c0=dc-lam**2*(cc**2+cs**2)/2
    gram=from_f((c0,cc,cs),alpha)
    fit=c0+cc*np.cos(2*theta)+cs*np.sin(2*theta)+lam**2*(-cc*np.sin(2*theta)+cs*np.cos(2*theta))**2
    return gram,float(np.max(np.abs(y-fit)))

def target(phasor):
    real=np.array([np.real(phasor),-np.imag(phasor)])
    return real@real.T

def reconstruct(engine,phasor,n):
    # Two distinct physical amplitudes distinguish a missing response from
    # a nondegenerate all-zero historical trace (finite-tolerance check only).
    one=one_trace(engine,phasor,n)
    two=one_trace(engine,2*phasor,n)
    if np.max(np.abs(one['b']))<1e-10 and np.max(np.abs(two['b']))<1e-10:
        return np.zeros((2,2)),one
    if np.max(np.abs(one['b']))<1e-10:
        return estimate(engine,two)[0]/4,two
    return estimate(engine,one)[0],one

def complex_forms(engine,H,n):
    m=H.shape[1]
    A=np.zeros((m,m),complex);C=np.zeros((m,m),complex)
    e=np.eye(m,dtype=complex);d=[]
    def measure(z):
        G,_=reconstruct(engine,H@z,n)
        return np.trace(G),G[0,0]-G[1,1]-2j*G[0,1]
    for i in range(m):
        h,s=measure(e[i]);A[i,i]=h;C[i,i]=s;d.append(h)
    for i in range(m):
        for j in range(i+1,m):
            h,s=measure(e[i]+e[j])
            q,_=measure(e[i]+1j*e[j])
            A[i,j]=(h-d[i]-d[j])/2+1j*(d[i]+d[j]-q)/2
            A[j,i]=A[i,j].conjugate()
            C[i,j]=C[j,i]=(s-C[i,i]-C[j,j])/2
    AA=(A.real+C.real)/2;BB=(A.real-C.real)/2;AB=(A.imag+C.imag)/2
    return A,C,np.block([[AA,AB],[AB.T,BB]])

def main(engine):
    rng=np.random.default_rng(20270101)
    exact=[];forms=[];zero=[]
    for n in (25,50,100):
        alpha,lam=parameters(engine,engine.W/n,n)
        p0=np.zeros(2,complex);circle=np.array([1,-1j])/alpha
        for label,p in [('null',p0),('circle_zero',circle),('line',np.array([.3+.4j,0])),
                        ('ellipse',np.array([.4+.1j,.3-.7j])),('inclined',np.array([.8j,.2+.3j,.7-.4j]))]:
            G,tr=reconstruct(engine,p,n);err=np.max(np.abs(G-target(p)))
            z=one_trace(engine,p,n)
            exact.append(dict(n=n,label=label,error=float(err),max_M_diff=float(np.max(np.abs(tr['M']-(0 if label=='null' else 1)))),max_O=float(np.max(np.abs(tr['O'])))))
            if label in ('null','circle_zero'):
                zero.append(dict(n=n,label=label,max_b=float(np.max(np.abs(z['b']))),max_b_double=float(np.max(np.abs(one_trace(engine,2*p,n)['b']))),gram=G.tolist()))
            assert err<1e-9,exact[-1]
        for d,m in ((1,2),(2,2),(3,3)):
            H=(rng.normal(size=(d,m))+1j*rng.normal(size=(d,m)))*.4
            for typ in ('regular','zero_column'):
                if typ=='zero_column':H[:,0]=0
                A,C,G=complex_forms(engine,H,n);R=np.column_stack([H.real,H.imag])
                ea=float(np.max(np.abs(A-H.conj().T@H)));ec=float(np.max(np.abs(C-H.T@H)));eg=float(np.max(np.abs(G-R.T@R)))
                forms.append(dict(n=n,d=d,m=m,typ=typ,hermitian_error=ea,symmetric_error=ec,real_gram_error=eg))
                assert max(ea,ec,eg)<1e-8
    # Physically labelled two-axis spring/damper oscillator, same body-local input ports.
    omega=2*np.pi/engine.W;gamma=.2/omega
    H=np.diag(1/(np.array([4,1])+1j*gamma*omega))
    Q=np.array([[0,-1],[1,0]])
    rotated=Q@H
    probes=[np.array([1,0]),np.array([0,1]),np.array([1,1]),np.array([1,1j])]
    trace_error=max(float(np.max(np.abs(one_trace(engine,H@z,100)['b']-one_trace(engine,rotated@z,100)['b']))) for z in probes)
    y=np.array([1,0])
    costs=[float(np.linalg.norm(np.linalg.solve(M,y))**2) for M in (H,rotated)]
    assert trace_error<1e-9 and np.allclose(costs,[16.04,1.04])
    # Noise is synthetic; stress a blind inversion outside its hypotheses.
    stress=[];p=np.array([.4+.1j,.3-.7j]);truth=target(p)
    for n in (25,50,100):
        alpha,_=parameters(engine,engine.W/n,n)
        for sigma in (0,1e-6,1e-4,1e-3):
            errors=[];base=[];position=[];imag=[];resid=[]
            for rep in range(12):
                noise=rng.normal(0,sigma,size=(3*n+3,len(p)))
                tr=one_trace(engine,p,n,noise=noise)
                G,res=estimate(engine,tr);G0=from_f(coefficients(tr['f'],tr['theta']),alpha)
                a=2*np.mean(tr['q']*np.cos(tr['theta'])[:,None],axis=0);d=2*np.mean(tr['q']*np.sin(tr['theta'])[:,None],axis=0)
                Gp=np.array([a,d])@np.array([a,d]).T
                errors.append(float(np.max(np.abs(G-truth))));base.append(float(np.max(np.abs(G0-truth))));position.append(float(np.max(np.abs(Gp-truth))))
                imag.append(float(np.max(np.abs(tr['b'].imag))));resid.append(res)
            stress.append(dict(n=n,sigma_position_m=sigma,repetitions=12,b_error_max=float(max(errors)),speed_error_max=float(max(base)),direct_position_error_max=float(max(position)),imag_b_max=float(max(imag)),structure_residual_max=float(max(resid))))
    mismatch=[]
    for eps in (.01,.05,.2):
        tr=one_trace(engine,p,100,mix=eps*np.array([1j,1]))
        G,res=estimate(engine,tr)
        mismatch.append(dict(third_harmonic=eps,gram_error=float(np.max(np.abs(G-truth))),structure_residual=res,min_eigenvalue=float(np.linalg.eigvalsh(G)[0]),max_imag_b=float(np.max(np.abs(tr['b'].imag)))))
    return dict(engine_sha256=EXPECTED,parameters=dict(W=engine.W,TAU=engine.TAU,AREF=engine.AREF,PC=engine.PC),exact=exact,complex_forms=forms,zero=zero,
        oscillator=dict(omega=omega,gamma=gamma,k=[omega**2+4,omega**2+1],trace_error=trace_error,force_amplitude_square_costs=costs,ratio=costs[0]/costs[1]),noise=stress,model_mismatch=mismatch)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--stable',required=True);args=parser.parse_args()
    print(json.dumps(main(load_engine(args.stable)),indent=2))
