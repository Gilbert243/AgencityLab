"""Campaign 23, historical comparison. Run: python verification.py.
Synthetic dimensionless readouts, not physical measures. Pc=1 is a scale,
except where explicit scaling checks use positive fixed reference values.
Requires NumPy. All times in normalized units unless tau is supplied.
"""
import json
import math
import numpy as np

EULER = math.e


def corr(f, h, g):
    if np.all(f == f[0]) or np.all(h == h[0]):
        return 0.0
    f = f - f.mean(axis=0)
    h = h - h.mean(axis=0)
    ff = np.einsum("ni,ij,nj->", f, g, f)
    hh = np.einsum("ni,ij,nj->", h, g, h)
    return float(np.einsum("ni,ij,nj->", f, g, h) / math.sqrt(ff * hh)) if ff and hh else 0.0


def assemble(x, aa, m, o, g, pc=1.0):
    d = math.sqrt(float(x @ g @ x + (aa @ g @ x)**2))
    s = math.hypot(m, o)
    j_hist = math.log((EULER + d) / (EULER + s))
    beta = 0j if s == 0 else j_hist * complex(m, o) / s
    return {"D": d, "S": s, "M": m, "O": o, "J_hist": j_hist,
            "theta": math.atan2(o, m) if s else None,
            "beta": beta, "flux": pc * beta}


def evaluate(fun, t=0.0, w=1.0, tau=1.0, n=4096, g=None, pc=1.0):
    # Midpoint integration; no sample after t. Derivatives are analytic.
    grid = t - w + (np.arange(n) + .5) * w / n
    f, _, _ = fun(grid)
    h, vh, _ = fun(grid - w)
    _, x, aa = fun(np.asarray([t]))
    g = np.eye(f.shape[1]) if g is None else g
    return assemble(tau * x[0], tau**2 * aa[0],
                    corr(f, h, g), corr(f, tau * vh, g), g, pc)


def affine(slope):
    slope = np.asarray(slope, dtype=float)
    def fun(t):
        return t[:, None] * slope, np.broadcast_to(slope, (len(t),len(slope))), np.zeros((len(t),len(slope)))
    return fun


def smooth(t):
    return (np.column_stack((np.sin(t), .2*np.cos(2*t)+.1*t)),
            np.column_stack((np.cos(t), -.4*np.sin(2*t)+.1)),
            np.column_stack((-np.sin(t), -.8*np.cos(2*t))))


def transform(fun, matrix, shift):
    def mapped(t):
        u, x, aa = fun(t)
        return u @ matrix.T+shift, x @ matrix.T, aa @ matrix.T
    return mapped


def dilate(fun, scale):
    def mapped(t):
        u, x, aa = fun(scale*t)
        return u, scale*x, scale**2*aa
    return mapped


def discrete(values, step, n, tau=1.0):
    # Centered stencil used retrospectively. Last sample is AFTER evaluation.
    x = tau*(values[2:] - values[:-2])/(2*step)
    aa = tau**2*(values[2:] - 2*values[1:-1] + values[:-2])/step**2
    u = values[1:-1]
    g = np.eye(u.shape[1])
    return assemble(x[-1], aa[-1], corr(u[-n:],u[-2*n:-n],g),
                    corr(u[-n:],x[-2*n:-n],g),g)


def main():
    errors = []
    count = 0
    # Mirror/relabeling, arbitrary invertible basis with metric transported,
    # also compare raw coordinate change without the metric.
    for theta in np.linspace(0, 2*math.pi, 17):
        c, s = math.cos(theta), math.sin(theta)
        rot = np.array([[c,-s],[s,c]])
        for reflect in (1,-1):
            mat = rot @ np.diag([1.,reflect])
            for time in (-.3,.2,.9,1.7):
                base = evaluate(smooth,time)["beta"]
                mirror = evaluate(transform(smooth,mat,[2.,-3.]),time)["beta"]
                errors.append(abs(base-mirror)); count+=1
                nonsim = np.array([[2.,.3],[0.,.6]]) @ mat
                inv = np.linalg.inv(nonsim)
                carried = evaluate(transform(smooth,nonsim,[2.,-3.]),time,g=inv.T@inv)["beta"]
                errors.append(abs(base-carried)); count+=1
    assert max(errors)<1.e-12

    # Time dilation: normalized derivative requires tau and w, not just w.
    temporal = []
    base = evaluate(smooth,.9)
    for lam in (.25,.5,2.,4.):
        good = evaluate(dilate(smooth,lam),.9/lam,w=1/lam,tau=1/lam)
        bad = evaluate(dilate(smooth,lam),.9/lam,w=1/lam,tau=1.)
        assert abs(good["beta"]-base["beta"]) < 1.e-12
        assert abs(bad["beta"]-base["beta"]) > 1.e-3
        temporal.append({"lambda":lam,"both_error":abs(good["beta"]-base["beta"]),
                         "only_w_error":abs(bad["beta"]-base["beta"])})

    # Affine histories: exact M=1, O=0, D=abs(slope) for nonzero slope.
    affine_rows=[]
    for lam in (0.,1.e-9,.01,.1,.25,.5,1.,2.,10.,100.):
        r=evaluate(affine([lam]))
        target=0.0 if lam==0 else math.log((EULER+abs(lam))/(EULER+1.))
        assert abs(r["beta"]-target)<1.e-12
        assert abs(evaluate(affine([-lam]))["beta"]-r["beta"])<1.e-12
        affine_rows.append({"lambda":lam,"beta":r["beta"].real,"S":r["S"],
                            "theta":r["theta"],
                            "arg_beta":float(np.angle(r["beta"])) if abs(r["beta"])>1.e-12 else None})
    # A C2 onset from a constant preceding window has D>0 and exact S=0:
    def onset(t):
        v=np.maximum(t,0.)
        return v[:,None]**3, 3*v[:,None]**2, 6*v[:,None]
    onset_rows=[]
    for t in (.1,.2,.4,.8,.99):
        r=evaluate(onset,t)
        assert r["D"]>0 and r["S"]==0 and r["beta"]==0
        onset_rows.append({"t":t,"D":r["D"],"S":r["S"],"beta":0.})

    # Componentwise weighing is not a free rotation-invariant aggregate.
    slope=np.array([1.,0.])
    rotated=np.array([math.sqrt(.5),math.sqrt(.5)])
    def component_average(direction):
        return sum(evaluate(affine([v]),pc=.5)["flux"] for v in direction)
    comp0=component_average(slope)
    comp1=component_average(rotated)
    vec0=evaluate(affine(slope))["beta"]
    vec1=evaluate(affine(rotated))["beta"]
    assert abs(vec0-vec1)<1.e-12
    assert abs(comp0-comp1)>.01

    # Hidden intersample motion. Both q and qdot agree on the sampling grid:
    # q_1=t, q_2=t+eps*(1-cos(2*pi*t/delta)).
    delta=.25; eps=.01; omega=2*math.pi/delta
    def trajectory(t,hidden=True):
        if hidden:
            q=t+eps*(1-np.cos(omega*t)); v=1+eps*omega*np.sin(omega*t)
            acc=eps*omega**2*np.cos(omega*t); jerk=-eps*omega**3*np.sin(omega*t)
        else:
            q=t; v=np.ones_like(t); acc=np.zeros_like(t); jerk=np.zeros_like(t)
        return np.column_stack((q,v)), np.column_stack((v,acc)), np.column_stack((acc,jerk))
    ref=evaluate(lambda t:trajectory(t,False))
    ali=evaluate(trajectory)
    n=int(1/delta); grid=np.arange(-2*n,2)*delta
    real_a=trajectory(grid,False)[0]; real_alias=trajectory(grid)[0]
    sample_error=float(np.max(np.abs(real_a-real_alias)))
    assert sample_error<1.e-13 and ali["D"]>math.sqrt(2.) and abs(ali["beta"])>.1
    # exact node equality algebraically; floating trig does not define measurement noise.
    disc=discrete(real_a,delta,n)
    assert abs(disc["beta"])<1.e-12
    assert abs(discrete(real_a.copy(),delta,n)["beta"]-disc["beta"])==0

    # Local smooth well-conditioned convergence example, not universal theorem.
    refined=[]
    cont=evaluate(smooth,.5,n=65536)
    for step in (.125,.0625,.03125,.015625,.0078125):
        n=int(1/step)
        grid=.5 + np.arange(-2*n,2)*step
        v=smooth(grid)[0]; approx=discrete(v,step,n)
        refined.append({"delta":step,"beta_error":abs(approx["beta"]-cont["beta"]),
                        "S":approx["S"]})

    # Scaling incompatibility with a globally homogeneous intrinsic quadratic form:
    # Z(lambda,lambda)=lambda^2 Z(1,1) would vanish everywhere if Z(1,1)=0.
    assert abs(evaluate(affine([1]))["beta"])<1.e-12
    assert abs(evaluate(affine([2]))["beta"])>.1
    print(json.dumps({"basis_checks":count,"max_basis_error":max(errors),
                      "temporal":temporal,"affine":affine_rows,"onset":onset_rows,
                      "component_coordinate_example":{"original":comp0.real,"rotated":comp1.real,
                         "vector_original":vec0.real,"vector_rotated":vec1.real},
                      "sampling":{"delta":delta,"epsilon":eps,"max_sample_error":sample_error,
                         "continuous_base_beta":[ref["beta"].real,ref["beta"].imag],
                         "continuous_hidden_beta":[ali["beta"].real,ali["beta"].imag],
                         "continuous_hidden_D":ali["D"],"continuous_hidden_S":ali["S"],
                         "discrete_beta":[disc["beta"].real,disc["beta"].imag]},
                      "refinement":refined,
                      "negative_contrast_bound":math.log1p(math.sqrt(2)/EULER)},
                     indent=2,allow_nan=False))


if __name__=="__main__":
    main()
