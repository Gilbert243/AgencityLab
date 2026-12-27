"""Observed active rotation: exact OU model, no physical measurements.
Run: python rotation_measurement.py > rotation_measurement.json
Requires Python 3.12, numpy, scipy. Seed 20261227.
"""
import json, math, cmath, platform
import numpy as np
from scipy.integrate import quad
import scipy

def stationary_epr(a, omega):
    return 2 * omega**2 / a

def lag_kl0(a, h, theta):
    r2 = math.exp(-2*a*h)
    return 4*r2*math.sin(theta/2)**2 / (-math.expm1(-2*a*h))

def observed_epr(a, h, theta):
    r2 = math.exp(-2*a*h)
    return 4*r2*math.sin(theta)**2 / (-math.expm1(-2*a*h)) / h

def integrated_variance(a, d, h, omega):
    s = d/a
    c = complex(a, -omega)
    return 2*s/h**2 * (h/c - (1-cmath.exp(-c*h))/c**2).real

def variance_bound(a, d, h, omega):
    s = d/a
    return 2*s/h**2 * (h*a+1+math.exp(-a*h))/(a*a+omega*omega)

def R(theta):
    c,s = math.cos(theta), math.sin(theta)
    return np.array([[c,-s],[s,c]])

def pair_joint(a,d,h,omega):
    s=d/a
    M=math.exp(-a*h)*R(omega*h)
    I=np.eye(2)
    return s*np.block([[I,M.T],[M,I]])

def gaussian_kl(C,D):
    n=C.shape[0]
    return .5*(np.trace(np.linalg.solve(D,C))-n + np.linalg.slogdet(D)[1]-np.linalg.slogdet(C)[1])

def simulated_average(a,d,h,w,steps,N,seed):
    # independent stationary starts; exact OU transitions, trapezoidal mean
    rng=np.random.default_rng(seed)
    y=rng.normal(0,math.sqrt(d/a),(N,2))
    total=.5*y[:,0].copy()
    dt=h/steps
    M=math.exp(-a*dt)*R(w*dt)
    innovation=math.sqrt(d/a*(-math.expm1(-2*a*dt)))
    for i in range(steps):
        y=y@M.T+innovation*rng.standard_normal((N,2))
        total+=(.5 if i==steps-1 else 1)*y[:,0]
    avg=total/steps
    # theoretical mean zero; independent samples; uncertainty estimated by squared samples
    y2=avg**2
    v=float(y2.mean())
    se=float(y2.std(ddof=1)/math.sqrt(N))
    return dict(steps=steps,N=N,estimate=v,se=se)

def main():
    rng=np.random.default_rng(20261227)
    # 8 Pell-convergent checks; first sampling interval exact alias,
    # second residual phase evaluated via algebraic cancellation.
    pell=[]
    p,q=1,1
    for i in range(10):
        w=2*math.pi*q
        residual=2*math.pi*(2*q*q-p*p)/(p+math.sqrt(2)*q)
        pell.append(dict(p=p,q=q,residual=residual,omega=w,continuous_epr=stationary_epr(1,w),
                         schedule_KL=lag_kl0(1,math.sqrt(2),residual),
                         exposure_variance=integrated_variance(1,1,.25,w)))
        p,q=p+2*q,p+q
    # Independently compute Gaussian pair KL from joint covariances.
    maxerr_kl=maxerr_rev=0
    for _ in range(1000):
        a,d,h,w = rng.uniform(.2,3),rng.uniform(.2,3),rng.uniform(.05,2),rng.uniform(-40,40)
        C=pair_joint(a,d,h,w)
        D=pair_joint(a,d,h,0)
        V=pair_joint(a,d,h,-w)
        err=abs(gaussian_kl(C,D)-lag_kl0(a,h,w*h))
        rev=abs(gaussian_kl(C,V)/h-observed_epr(a,h,w*h))
        maxerr_kl=max(maxerr_kl,err); maxerr_rev=max(maxerr_rev,rev)
        assert err<1e-10 and rev<1e-9
    maxerr_quad=0.
    for _ in range(200):
        a,d,h,w = rng.uniform(.2,3),rng.uniform(.2,3),rng.uniform(.05,2),rng.uniform(-70,70)
        v=integrated_variance(a,d,h,w)
        direct=2*(d/a)/h**2*quad(lambda t:(h-t)*math.exp(-a*t)*math.cos(w*t),0,h,epsabs=1e-12)[0]
        err=abs(v-direct); maxerr_quad=max(maxerr_quad,err)
        assert err<1e-9 and 0<v<=variance_bound(a,d,h,w)+1e-12
    maxratio=0.
    for _ in range(10000):
        a,d,h,w = 10**rng.uniform(-2,2,size=4)
        v=integrated_variance(a,d,h,w)
        B=variance_bound(a,d,h,w)
        assert 0<v<=B*(1+1e-8)
        maxratio=max(maxratio,v/B)
    mc=[]
    for ix,w in enumerate([0.,2*math.pi,10*math.pi,58*math.pi]):
        target=integrated_variance(1,1,.25,w)
        for steps in [256,1024]:
            m=simulated_average(1,1,.25,w,steps,8192,20261227+ix*10+steps)
            m.update(omega=w,target=target,z=(m["estimate"]-target)/m["se"], bound=variance_bound(1,1,.25,w))
            mc.append(m)
    print(json.dumps(dict(environment=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                          seed=20261227,params=dict(a=1,d=1,exposure_h=.25,schedule=[1,math.sqrt(2)]),
                          pell=pell,gaussian_pair_checks=1000,max_KL_abs_error=maxerr_kl,max_reverse_abs_error=maxerr_rev,
                          quadrature_checks=200,max_variance_abs_error=maxerr_quad,bound_checks=10000,max_v_to_bound=maxratio,
                          half_period_counterexample=dict(omega=math.pi,observed_epr=observed_epr(1,1,math.pi),
                                                         KL_to_passive=lag_kl0(1,1,math.pi),
                                                         continuous_epr=stationary_epr(1,math.pi)),
                          simulated_paths=mc),indent=2))
if __name__=="__main__": main()
