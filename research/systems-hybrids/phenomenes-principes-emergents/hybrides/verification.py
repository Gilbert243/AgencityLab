"""Reproducible dimensionless quadrature. No empirical data, randomized runs or biological experiments."""
import json, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq

def transfer(a,q):
    return -q*np.expm1(-a/q)

def prime(a,q):
    x=a/q
    return -np.expm1(-x)-x*np.exp(-x)

def nodes(eps,N):
    return 1+eps*np.cos(2*np.pi*(np.arange(N)+0.5)/N)

def gain(eps,a,N=8192):
    r=nodes(eps,N); p=(1-eps**2)**0.25; q=p/r
    return float(transfer(a,q).mean()-transfer(a,1))

def threshold(eps,N):
    return brentq(lambda a:gain(eps,a,N),1e-2,100,xtol=1e-12)

def optimum(a,r):
    # q solves f'(q)=2*lambda*r*q. Since f' decreasing and rhs increasing,
    # bisection determines q for every phase. Outer lambda matches mean work.
    def q_for(lam):
        lo=np.zeros_like(r); hi=1/(2*lam*r)
        for _ in range(54):
            q=(lo+hi)*0.5
            mask=prime(a,q)>2*lam*r*q
            lo=np.where(mask,q,lo);hi=np.where(mask,hi,q)
        return (lo+hi)*0.5
    def pw(lam):
        q=q_for(lam)
        return np.mean(r*q*q)-1
    lam=brentq(pw,1e-9,10,xtol=1e-14)
    return q_for(lam)
def row(eps,a):
    r=nodes(eps,4096); p=(1-eps**2)**0.25
    q=p/r; qm=q/q.mean(); qa=optimum(a,r)
    base=transfer(a,1)
    return {"epsilon":eps,"Damkohler":a,"pressure_equal_power":float(p),
            "mean_flow_equal_power":float(q.mean()),"peak_flow_equal_power":float(q.max()),"min_flow_equal_power":float(q.min()),
            "relative_gain_equal_power":float(transfer(a,q).mean()/base-1),
            "relative_gain_equal_mean_flow":float(transfer(a,qm).mean()/base-1),
            "relative_gain_optimal_pressure":float(transfer(a,qa).mean()/base-1),
            "power_equal_power":float(np.mean(r*q*q)),
            "power_equal_mean_flow":float(np.mean(r*qm*qm)),
            "power_optimal_pressure":float(np.mean(r*qa*qa)),
            "peak_pressure_optimal":float(np.max(r*qa)),
            "min_pressure_optimal":float(np.min(r*qa))}
def arbitrary(r):
    r=np.asarray(r,dtype=float); r=r/r.mean()
    p=(1/r).mean()**(-.5); q=p/r
    D=lambda a:float(transfer(a,q).mean()-transfer(a,1))
    root=brentq(D,1e-2,100,xtol=1e-12)
    return {"r_min":float(r.min()),"r_max":float(r.max()),"r_mean":float(r.mean()),"p":float(p),
            "threshold":root,"negative_left":D(.9*root)<0,"positive_right":D(1.1*root)>0}
def main():
    eps_list=[0.01,0.05,0.1,0.2,0.4,0.6,0.8,0.9,0.95,0.99]
    ts=[{"epsilon":e,"threshold_n8192":threshold(e,8192),"threshold_n1024":threshold(e,1024)} for e in eps_list]
    rr=[row(e,a) for e in [.2,.5,.8,.95] for a in [.1,.5,1,2,4,8,16]]
    theta=2*np.pi*(np.arange(4096)+.5)/4096
    arbitrary_rows={"two_level_asymmetric":arbitrary([.2,.2,.2,3.4]),
                    "three_level":arbitrary([.2,.8,2]),
                    "multiharmonic":arbitrary(1+.4*np.cos(theta)+.25*np.cos(2*theta+.9))}
    tests=[]
    tests.append(("threshold_grid_refinement",max(abs(t["threshold_n8192"]-t["threshold_n1024"]) for t in ts)<1e-7))
    tests.append(("threshold_sign",all(gain(t["epsilon"],.9*t["threshold_n8192"])<0<gain(t["epsilon"],1.1*t["threshold_n8192"]) for t in ts)))
    tests.append(("work_equivalence",all(abs(x["power_equal_power"]-1)<1e-10 and abs(x["power_optimal_pressure"]-1)<1e-10 for x in rr)))
    tests.append(("equal_mean_flow_no_improvement",all(x["relative_gain_equal_mean_flow"]<1e-10 for x in rr)))
    tests.append(("optimal_pressure_dominates",all(x["relative_gain_optimal_pressure"]>=max(0,x["relative_gain_equal_power"])-1e-10 for x in rr)))
    tests.append(("arbitrary_waveform_sign",all(x["negative_left"] and x["positive_right"] for x in arbitrary_rows.values())))
    # compare coefficients of epsilon^2 (small-amplitude asymptotic)
    errors=[abs(gain(.001,a)/(.001**2/4)-(1-(1+a+a*a)*np.exp(-a))) for a in [.1,.5,1,2,4,8,16]]
    tests.append(("small_amplitude_expansion",max(errors)<1e-6))
    result={"python":sys.version,"numpy":np.__version__,"scipy":scipy.__version__,
            "asymptotic_threshold":brentq(lambda a:1-(1+a+a*a)*np.exp(-a),.1,10),"thresholds":ts,
            "comparisons":rr,"arbitrary_waveforms":arbitrary_rows,"tests":{k:bool(v) for k,v in tests},"small_amplitude_max_abs_error":float(max(errors)),
            "notes":"All numerical calculations dimensionless; prescribed R, constant extraction conductance, quasi-steady hydraulic and transport response. No actual JERPAT system or measurement."}
    Path(__file__).with_name("resultats.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"asymptotic_threshold":result["asymptotic_threshold"],"thresholds":ts,"arbitrary_waveforms":arbitrary_rows,"tests":result["tests"],"selected_rows":[x for x in rr if x["epsilon"]==.8]},indent=2))
    assert all(dict(tests).values())
if __name__=="__main__":main()
