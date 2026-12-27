"""Independent check of finite-sample OU aliasing and quasi-steady perfusion.
Run python verify.py > verification.json. No physical measurements."""
import json, math, platform, time
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import i0e
start=time.perf_counter()
def rot(theta):
    return np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])
def covariance(times,omega):
    return np.block([[math.exp(-abs(x-y))*rot(omega*(x-y)) for y in times] for x in times])
def kl_cov(C,C0):
    k=C.shape[0]
    return (np.trace(np.linalg.solve(C0,C))-k+np.linalg.slogdet(C0)[1]-np.linalg.slogdet(C)[1])/2
# dimensionless a=D=1, observations at 0,1,1+sqrt(2)
times=[0,1,1+2**.5]
p,q=1,1
ou=[]
for i in range(10):
    omega=2*math.pi*q
    # stable angle for Pell convergents; reconstruct phase from exact integer difference
    delta=2*math.pi*(2*q*q-p*p)/(p+math.sqrt(2)*q)
    rho=math.exp(-math.sqrt(2))
    kl=4*rho*rho*math.sin(delta/2)**2/(1-rho*rho)
    direct=float(kl_cov(covariance(times,omega),covariance(times,0)))
    assert abs(direct-kl)<1e-10
    h=.1
    z=complex(1,-omega)
    V=2/h**2*(h/z-(1-np.exp(-z*h))/z**2).real
    cap=2/h**2*(h+1+math.exp(-h))/(1+omega**2)
    assert 0<V<=cap
    if i<6:
        v_quad=2/h**2*quad(lambda t:(h-t)*math.exp(-t)*math.cos(omega*t),0,h,epsabs=1e-13,limit=1000)[0]
        assert abs(v_quad-V)<1e-11
    else: v_quad=None
    ou.append(dict(q=q,p=p,omega=omega,epr=2*omega**2,kl_formula=kl,kl_full_covariance=direct,exposure_variance=V,variance_quadrature=v_quad,variance_upper_bound=cap))
    p,q=p+2*q,p+q

# Direct quadrature from physical definition; independent of derivative Bessel form.
def evaluate(eps,damkohler):
    p=(1-eps**2)**.25
    def flow(t):return p/(1+eps*math.cos(t))
    mean=lambda f:quad(f,0,2*math.pi,epsabs=1e-11,limit=100)[0]/(2*math.pi)
    power=mean(lambda t:(1+eps*math.cos(t))*flow(t)**2)
    avgq=mean(flow)
    flux=mean(lambda t: -flow(t)*math.expm1(-damkohler/flow(t)))
    sameavg= -avgq*math.expm1(-damkohler/avgq)
    static=-math.expm1(-damkohler)
    assert abs(power-1)<1e-10
    assert flux<=sameavg+1e-10
    return flux-static,avgq,power,flux-sameavg
perf=[]
for eps in [.01,.1,.25,.5,.75,.9]:
    threshold=brentq(lambda a:evaluate(eps,a)[0],.01,10,xtol=1e-12)
    rows=[]
    for a in [.1,.5,1,2,5,10]:
        gain,Q,P,jensen=evaluate(eps,a)
        assert (gain>0)==(a>threshold)
        rows.append(dict(a=a,gain=gain,mean_flow=Q,mean_power=P,gain_vs_same_mean_flow=jensen))
    perf.append(dict(epsilon=eps,threshold=threshold,rows=rows))
print(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,command="python verify.py > verification.json",wall_s=time.perf_counter()-start,ou=ou,perfusion=perf),indent=2))
