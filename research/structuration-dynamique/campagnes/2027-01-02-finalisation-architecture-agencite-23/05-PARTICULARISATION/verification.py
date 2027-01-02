"""C23 step 9. Analytical synthetic witnesses; no experimental measurements."""
import json
import math
import csv
import io
import sys
import numpy as np

EULER=math.e
def cplx(z):
    return [float(z.real),float(z.imag)]

def ctr(x):
    return x-x.mean(axis=0)
def corr(x,y):
    x,y=ctr(x),ctr(y)
    denom=np.linalg.norm(x)*np.linalg.norm(y)
    return 0.0 if denom==0 else float(np.sum(x*y)/denom)
def finish(M,O,X,A):
    st=math.hypot(M,O)
    dy=math.hypot(float(np.linalg.norm(X)),float(np.dot(A,X)))
    if st==0:
        return 0j
    return math.log((EULER+dy)/(EULER+st))*complex(M,O)/st
def eval_beta(model,c,t,w,tau,n):
    """model(times) returns F,F',F'', with axes time/observable/coefficient."""
    x=(np.arange(n)+.5)*w/n
    f0,_,_=model(t-w+x)
    fm,dm,_=model(t-2*w+x)
    _,der,acc=model(np.array([t]))
    d=tau*dm
    x1=tau*der[0]@c
    x2=tau**2*acc[0]@c
    u0=f0@c
    um=fm@c
    xm=d@c
    direct=finish(corr(u0,um),corr(u0,xm),x1,x2)
    f0,fm,d=ctr(f0),ctr(fm),ctr(d)
    # Gram contraction: use stable factored norms for constant/null case;
    # covariance numerator computed as quadratic form.
    def qcorr(p,q):
        denom=np.linalg.norm(p@c)*np.linalg.norm(q@c)
        if denom==0: return 0.
        return float(c@np.einsum('toi,toj->ij',p,q)@c/denom)
    transported=finish(qcorr(f0,fm),qcorr(f0,d),x1,x2)
    return direct,transported

# Smooth acceleration/braking over 60 seconds; start at rest and stop at 1800 s.
def car_shape(t):
    t=np.asarray(t)
    def ramp(z):
        return (10*z**3-15*z**4+6*z**5,
                30*z**2-60*z**3+30*z**4,
                60*z-180*z**2+120*z**3,
                2.5*z**4-3*z**5+z**6)
    a=t<=60; d=t>=1740; mid=~(a|d)
    z=np.where(a,t/60,np.where(d,(1800-t)/60,0.))
    z=np.clip(z,0,1)
    vv,aa,jj,qq=ramp(z)
    v=np.where(mid,1,vv)
    ac=np.where(a,aa/60,np.where(d,-aa/60,0))
    jk=np.where(mid,0,jj/3600)
    q=np.where(a,60*qq,np.where(d,1740-60*qq,t-30))
    return q,v,ac,jk
def mechanical_car(t):
    q,v,ac,jk=car_shape(t)
    return (np.stack([q/10000,v/10],axis=1)[...,None],
            np.stack([v/10000,ac/10],axis=1)[...,None],
            np.stack([ac/10000,jk/10],axis=1)[...,None])

# Thermal C=100 J/K, h=2 W/K, temperature excess in K.
# Mechanism c=(initial excess, constant heater W).
def thermal(t):
    f=np.exp(-t/50); fd=-f/50; fdd=f/2500
    # U normalized by 1000 J; V,n fixed so their centered columns are zero.
    return tuple(np.stack([np.stack([x,y],axis=1),np.zeros((len(t),2)),np.zeros((len(t),2))],axis=1)
                 for x,y in [(f/10,(1-f)/20),(fd/10,-fd/20),(fdd/10,-fdd/20)])

# RC C=2F,R=4ohm. Concentrated E/B proxy (voltage/current) only.
def electric_rc(t):
    z=np.exp(-t/8)
    f=np.stack([z/5,z/4],axis=1)[...,None]
    return f,-f/8,f/64

# Independent quasistatic plate-capacitor witness in real field variables.
# C=eps*A/d; ignore edge and propagation effects: not an exact Maxwell solution.
EPS0=8.8541878128e-12
MU0=1.25663706212e-6
PLATE_GAP=1e-3
PLATE_AREA=1.
PLATE_RADIUS_SAMPLE=.05
PLATE_R=1e8
PLATE_C=EPS0*PLATE_AREA/PLATE_GAP
PLATE_TAU=PLATE_R*PLATE_C
PLATE_EREF=1e4
PLATE_BREF=MU0*EPS0*PLATE_RADIUS_SAMPLE*PLATE_EREF/(2*PLATE_TAU)
def electric_fields(t):
    z=np.exp(-t/PLATE_TAU)
    # amplitude coefficient = initial volts. E_z=V/d;
    # B_phi=mu0*eps0*r/2 dE/dt. Reference fields fixed by conteneur.
    f=np.zeros((len(t),6,1))
    f[:,2,0]=z/(PLATE_GAP*PLATE_EREF)
    f[:,4,0]=-z/(PLATE_GAP*PLATE_EREF)
    return f,-f/PLATE_TAU,f/PLATE_TAU**2

# MT viscous mass m=2kg,c=1kg/s; whole drag deposited in thermal lump
# dU/dt=v^2 - kU, k=1/4 /s. c_thermal=(v0^2, U0).
def mt_mech(t):
    v=np.exp(-t/2); ac=-v/2; jk=v/4
    return tuple(np.stack([q,r],axis=1)[...,None] for q,r in [(2*(1-v),v),(v,ac),(ac,jk)])
def mt_thermal(t):
    e=np.exp(-t/4); f=np.exp(-t)
    z=(e-f)/.75
    dz=f-z/4
    ddz=-f-dz/4
    return tuple(np.stack([x,y],axis=1)[:,None,:] for x,y in [(z,e),(dz,-e/4),(ddz,e/16)])

# ME and triple motor: m=L=R=c=k=1 SI; controlled input r, u_el=r+v.
def motor(t):
    e=np.exp(-t)
    i=1-e; ip=e; ipp=-e
    v=1-(1+t)*e; vp=t*e; vpp=(1-t)*e
    q=t-2+(t+2)*e
    return q,v,vp,vpp,i,ip,ipp
def motor_mech(t):
    q,v,vp,vpp,*_=motor(t)
    return tuple(np.stack([x,y],axis=1)[...,None] for x,y in [(q,v),(v,vp),(vp,vpp)])
def motor_em(t):
    q,v,vp,vpp,i,ip,ipp=motor(t)
    return tuple(np.stack([x,y],axis=1)[...,None] for x,y in [(1+v,i),(vp,ip),(vpp,ipp)])
def motor_thermal(t):
    q,v,vp,vpp,i,ip,ipp=motor(t)
    e=np.exp(-t)
    U=2+e*(4-4*t-t*t)-(t*t+4*t+6)*e*e
    Up=i*i+v*v-U
    Upp=2*i*ip+2*v*vp-Up
    return tuple(x[:,None,None] for x in (U,Up,Upp))

# TE: linear response about equilibrium in normalized availability coordinates.
# Positive, symmetric Onsager relaxation. x=(charge/C voltage proxy, U-excess).
# Relative units and Hessian normalization fixed by reference; no exact nonlinear
# constitutive materials or absolute energy asserted.
G=np.array([[.9,-.25],[-.25,.6]])
def exp_sym(mat,t):
    ev,V=np.linalg.eigh(mat)
    return (V*np.exp(-t*ev))@V.T
def te(t,sector):
    f=np.array([exp_sym(G,ti) for ti in t])
    return (f[:,sector:sector+1,:],(-G@f)[:,sector:sector+1,:],(G@G@f)[:,sector:sector+1,:])
def te_em(t):return te(t,0)
def te_thermal(t):return te(t,1)

def model_checks():
    specs=[
      ("M-car","M",mechanical_car,[12.],1700.,120.,60.),
      ("M-car","M",mechanical_car,[12.],1790.,120.,60.),
      ("T-cooling","T",thermal,[10.,0.],100.,25.,50.),
      ("T-maintained","T",thermal,[10.,20.],100.,25.,50.),
      ("EM-RC","EM",electric_rc,[5.],16.,4.,8.),
      ("EM-plates-quasistatic","EM",electric_fields,[10.],2*PLATE_TAU,.5*PLATE_TAU,PLATE_TAU),
      ("MT","M",mt_mech,[2.],4.,1.,2.),
      ("MT","T",mt_thermal,[4.,1.],4.,1.,4.),
      ("MEM","M",motor_mech,[1.4],4.,1.,1.),
      ("MEM","EM",motor_em,[1.4],4.,1.,1.),
      ("TEM","T",te_thermal,[1.,.2],4.,1.,1.),
      ("TEM","EM",te_em,[1.,.2],4.,1.,1.),
      ("MTEM","M",motor_mech,[1.4],4.,1.,1.),
      ("MTEM","T",motor_thermal,[1.96],4.,1.,1.),
      ("MTEM","EM",motor_em,[1.4],4.,1.,1.)
    ]
    rows=[]; max_transport=0; max_reflect=0
    for label,sector,model,coef,t,w,tau in specs:
        c=np.array(coef)
        betas=[]
        for n in (32,64,128,256):
            # T-maintained exact constant specification rather than subtracting
            # almost equal exponentials and treating roundoff as structure.
            if label=="T-maintained":
                def exact(ti):
                    f=np.ones((len(ti),1,1))
                    return f,np.zeros_like(f),np.zeros_like(f)
                val,trans=eval_beta(exact,np.array([1.]),t,w,tau,n)
                refl=val
            else:
                val,trans=eval_beta(model,c,t,w,tau,n)
                # Orthogonal reflection in all normalized coordinates (not
                # necessarily physical unless laws/support transformed).
                refl,_=eval_beta(lambda ti:tuple(-v for v in model(ti)),c,t,w,tau,n)
            max_transport=max(max_transport,abs(val-trans))
            max_reflect=max(max_reflect,abs(val-refl))
            betas.append(cplx(val))
        rows.append(dict(system=label,sector=sector,t=t,w=w,tau=tau,
                         beta_32_64_128_256=betas,delta_last=float(np.linalg.norm(np.array(betas[-1])-betas[-2]))))
    assert max_transport<1e-10 and max_reflect<1e-12
    return dict(rows=rows,comparisons=len(rows)*4,max_transport=max_transport,max_reflection=max_reflect)

def physical_checks():
    t=np.linspace(0,1800,18001)
    q,v,a,_=car_shape(t)
    vmax=12.; m=1000.; drag=20.
    q*=vmax;v*=vmax;a*=vmax
    F=m*a+drag*v
    p=F*v
    work=float(np.trapezoid(p,t)); dissip=float(np.trapezoid(drag*v*v,t))
    plus=float(np.trapezoid(np.maximum(p,0),t));minus=float(np.trapezoid(np.maximum(-p,0),t))
    assert np.max(np.abs((-F)*(-v)-p))==0
    assert abs(work-dissip)<1e-4
    # Equal realized act under different force limits, distinct admissible
    # continuations: one can command 800 N, other only 600 N.
    assert np.max(np.abs(F))<600
    # Physically reflected road plus constraints, unlike a one-way street.
    # Same prescribed act under identical power/force guards on reflected path.
    car_mirror_errors=[]
    for end in range(240,1801,60):
        a1,_=eval_beta(mechanical_car,np.array([vmax]),float(end),120.,60.,128)
        a2,_=eval_beta(mechanical_car,np.array([-vmax]),float(end),120.,60.,128)
        car_mirror_errors.append(abs(a1-a2))
    assert max(car_mirror_errors)==0
    # Net mechanical demand and actually positive source work are distinct.
    # A 4 MJ mechanical supply cannot sustain the full act even with ideal recovery.
    assert work>4e6 and plus<5.1e6
    free_final_v=vmax*np.exp(-drag/m*1800)
    free_distance=vmax*m/drag*(1-np.exp(-drag/m*1800))
    thermal_heat=20.0; T0=300; T=310
    thermal_entropy=thermal_heat*(1/T0-1/T)
    # EM steady RL: 2 V, 1 A, 2 ohm, L=1 H; zero d/dt, finite input.
    # Constant observable proxy and exact historical zero, nonzero activity.
    def maintained_RL(ti):
        f=np.broadcast_to(np.array([2.,1.])[None,:,None],(len(ti),2,1))
        return f,np.zeros_like(f),np.zeros_like(f)
    rl_beta,_=eval_beta(maintained_RL,np.array([1.]),4.,1.,1.,128)
    assert rl_beta==0
    # Lorentz covariance under improper rotation (classical).
    R=np.diag([-1.,1.,1.]); v0=np.array([1.,2.,3.]); e0=np.array([.3,-.1,.2]); B0=np.array([0.,.5,-.7])
    force=e0+np.cross(v0,B0)
    force_mirror=R@e0+np.cross(R@v0,np.linalg.det(R)*R@B0)
    assert np.allclose(force_mirror,R@force)
    assert np.isclose(force@v0,force_mirror@(R@v0))
    # Detailed balances over analytical curves.
    ts=np.linspace(0,8,801)
    vmt=2*np.exp(-ts/2); vpmt=-vmt/2
    Umt=4*(np.exp(-ts/4)-np.exp(-ts))/.75+np.exp(-ts/4)
    Upmt=vmt*vmt-Umt/4
    mt_err=max(abs(2*vmt*vpmt+Upmt+Umt/4))
    q,v,vp,vpp,i,ip,ipp=motor(ts)
    gain=1.4
    v*=gain;vp*=gain;i*=gain;ip*=gain
    U=(motor_thermal(ts)[0][:,0,0])*gain**2
    Up=i*i+v*v-U
    source=(gain+v)*i
    me_err=max(abs(v*vp+i*ip-(source-i*i-v*v)))
    triple_err=max(abs(v*vp+i*ip+Up-(source-U)))
    te_losses=[]; tev=[]
    for ti in ts:
        x=exp_sym(G,ti)@np.array([1.,.2]); dx=-G@x
        te_losses.append(float(x@G@x)); tev.append(float(abs(x@dx+x@G@x)))
    # Standard RC power and thermal cooling balance at t=0.
    V=5.; I=V/4; RCstored=2*V*V/2
    assert np.isclose(2*V*(-V/8),-V*I)
    assert min(te_losses)>0 and mt_err<1e-12 and me_err<1e-12 and triple_err<1e-12
    return dict(car=dict(distance_m=float(car_shape(np.array([1800.]))[0][0]*vmax),
                         max_abs_force_N=float(max(abs(F))),max_drive_W=float(max(p)),
                         positive_work_J=plus,braking_work_available_J=minus,
                         net_work_J=work,drag_loss_J=dissip,
                         difference_J=work-dissip,command_limits_N=[600.,1000.],extra_force_N=800.,
                         available_energy_J=[4e6,5.1e6],mirror_beta_windows=len(car_mirror_errors),
                         max_physical_reflection_beta=float(max(car_mirror_errors)),
                         passive_coast_final_v_m_s=float(free_final_v),passive_coast_distance_m=float(free_distance)),
                thermal=dict(maintained_power_W=thermal_heat,entropy_production_W_per_K=thermal_entropy,
                             cooling_initial_W=thermal_heat,exact_constant_beta=[0.,0.]),
                EM=dict(RC_initial_energy_J=RCstored,RC_initial_loss_W=V*I,
                        maintained_RL_power_W=2.,constant_proxy_beta=[0.,0.],
                        Lorentz_mirror_error=float(np.linalg.norm(force_mirror-R@force)),
                        plate_capacitance_F=PLATE_C,plate_tau_s=PLATE_TAU,
                        plate_Eref_V_m=PLATE_EREF,plate_Bref_T=PLATE_BREF,
                        plate_sample_radius_m=PLATE_RADIUS_SAMPLE,
                        plate_initial_energy_J=PLATE_C*10.**2/2,plate_initial_power_W=10.**2/PLATE_R),
                MT_balance_W=float(mt_err),MEM_balance_W=float(me_err),triple_balance_W=float(triple_err),
                TEM_availability_balance_normalized=max(tev),TEM_min_positive_dissipation=min(te_losses))

# C22: physical two-node passive relaxation with switchable dampers,
# thermal and electrical conductances, or TE linear Onsager couplings.
# Identity metric in normalized storage coordinates is fixed before testing.
def geometry_checks():
    g1=np.diag([.5,1.5])
    g2=np.array([[1.,-.4],[-.4,1.]])
    records=[]; max_j=0.; max_two_orders=0.; max_h=0.; max_scaled=0.
    R=np.array([[0.,1.],[1.,0.]]) # reflection
    C=np.diag([2.,.25]); Cinv=np.linalg.inv(C); g=Cinv.T@Cinv
    x=np.array([1.,.2]); y=np.array([.4,.7])
    for t1 in (.25,.5,1.,2.,4.):
        for t2 in (.25,.5,1.,2.,4.):
            P=exp_sym(g1,t1);Q=exp_sym(g2,t2)
            K=P@Q-Q@P;k=np.sqrt(-np.trace(K@K)/2)
            assert k>0
            assert 0<np.linalg.eigvalsh(P)[0]<=np.linalg.eigvalsh(P)[-1]<1
            assert 0<np.linalg.eigvalsh(Q)[0]<=np.linalg.eigvalsh(Q)[-1]<1
            J=K/k
            max_j=max(max_j,float(np.linalg.norm(J@J+np.eye(2))))
            max_two_orders=max(max_two_orders,float(np.linalg.norm(P@Q@x-Q@P@x-K@x)))
            h=complex(x@y,(J@x)@y)
            hr=complex((R@x)@(R@y),(R@J@R.T@R@x)@(R@y))
            Jc=C@J@Cinv
            hc=complex((C@x)@g@(C@y),(Jc@C@x)@g@(C@y))
            max_h=max(max_h,abs(h-hr))
            max_scaled=max(max_scaled,abs(h-hc))
            n1=float(np.linalg.norm(P@Q@x)**2/2);n2=float(np.linalg.norm(Q@P@x)**2/2)
            init=float(x@x/2)
            assert max(n1,n2)<=init+1e-12
            records.append(dict(t1=t1,t2=t2,K_norm=float(np.linalg.norm(K)),h=cplx(h),
                                relative_order_delta=float(np.linalg.norm(K@x)),
                                energy_after_PQ=n1,energy_after_QP=n2))
    # Degenerate commuting but nonzero relaxation and a guard excluding one order.
    P=exp_sym(g1,1.); Q=exp_sym(np.diag([.6,1.1]),1.)
    assert np.allclose(P@Q,Q@P) and np.linalg.norm(P@x-x)>0
    # Explicit guards: Q then P (PQ) or P then Q (QP), within time/resource budget.
    durations={"P":1.,"Q":1.}
    def admissible_sequences(allowed, horizon):
        return [tuple(w) for w in (("P","Q"),("Q","P")) if w in allowed and sum(durations[x] for x in w)<=horizon]
    both=admissible_sequences({("P","Q"),("Q","P")},2.)
    only=admissible_sequences({("Q","P")},2.)
    short=admissible_sequences({("P","Q"),("Q","P")},1.5)
    assert len(both)==2 and len(only)==1 and len(short)==0
    return dict(rows=records,max_J_squared_error=max_j,max_order_error=max_two_orders,
                max_mirror_h_error=max_h,max_metric_transport_h_error=max_scaled,
                commuting_active_delta=float(np.linalg.norm(P@x-x)),
                commuting_K_norm=float(np.linalg.norm(P@Q-Q@P)),
                local_1d_compressions_zero=bool(J[0,0]==J[1,1]==0),eligible_orders_both=len(both),eligible_orders_guarded=len(only),eligible_orders_short_horizon=len(short))


def joint_resource_check():
    # Three separate output ports of an idealized shared converter bus:
    # shaft work, deliberately delivered heat, distinct electrical load.
    # They are not successive energy conversions of the same current.
    eta=np.array([.8,1.,.9]); Pmax=100.
    maxima=Pmax*eta; candidate=maxima/2
    fractions=candidate/eta/Pmax
    pairs=[float(fractions[i]+fractions[j]) for i,j in ((0,1),(0,2),(1,2))]
    assert all(v<=1 for v in pairs) and fractions.sum()>1
    horizon=2.; E_storage=100.
    # For fixed constant outputs, source energy budget limits average power.
    maxima_horizon=np.minimum(Pmax,E_storage/horizon)*eta
    assert np.allclose(maxima_horizon,maxima/2)
    return dict(separate_maxima_W=maxima.tolist(),candidate_W=candidate.tolist(),
                pair_source_fractions=pairs,triple_source_fraction=float(fractions.sum()),
                two_second_maxima_W=maxima_horizon.tolist(),
                common_source_max_W=Pmax,energy_budget_J=E_storage,horizon_s=horizon)

def resolvent_checks():
    # F=-A x+z u with physical states already normalized by the contract.
    # D>0 is a test, not an assumption for arbitrary physical dynamics.
    models=[
      ("M-overdamped",np.array([[.8]]),["M"]),
      ("M-damped-oscillator",np.array([[0.,-2.],[2.,.6]]),["q","v"]),
      ("T-lumped",np.array([[.02]]),["T"]),
      ("EM-RC",np.array([[.125]]),["EM"]),
      # MT at rest, quadratic viscous heating has no linear cross derivative:
      ("MT-at-rest",np.diag([.5,.25]),["M","T"]),
      # Open-loop motor (independent terminal voltage, not C21 feedback r+v):
      ("MEM-openloop",np.array([[1.,-1.],[1.,1.]]),["M","EM"]),
      ("TEM-linear-response",G,["EM","T"]),
      # Linearize the same motor with thermal storage at steady i=v=1,
      # U scaled by 4 J. This is a coordinate-selected accretive perturbation
      # model, NOT an exact thermodynamic storage or physical power transfer.
      ("MTEM-local-linearized",np.array([[1.,-1.,0.],[1.,1.,0.],[-.5,-.5,1.]]),["M","EM","T"])
    ]
    rows=[]; max_identity=0; max_transform=0
    for name,A,labels in models:
        D=(A+A.T)/2; K=(A-A.T)/2
        eig=np.linalg.eigvalsh(D)
        n=len(A); Id=np.eye(n); R=np.diag([-1.]+[1.]*(n-1))
        C=np.diag(np.geomspace(.2,2.,n)); Ci=np.linalg.inv(C); g=Ci.T@Ci
        for freq in (0.,.1,1.,3.,10.):
            rsp=np.linalg.inv(A+1j*freq*Id)
            mirrored=np.linalg.inv(R@A@R.T+1j*freq*Id)
            rescaled=np.linalg.inv(C@A@Ci+1j*freq*Id)
            for j,sector in enumerate(labels):
                z=Id[:,j]
                w=rsp@z
                val=np.vdot(z,w)
                ident=np.vdot(w,D@w)
                v2=np.vdot(R@z,mirrored@R@z)
                v3=np.vdot(C@z,g@rescaled@C@z)
                max_identity=max(max_identity,abs(val.real-ident.real))
                max_transform=max(max_transform,abs(val-v2),abs(val-v3))
                assert val.real>=-1e-12
                if eig[0]>0: assert val.real>0
                rows.append(dict(model=name,sector=sector,nu_rad_s=freq,min_D_eig=float(eig[0]),
                                 hermitian_response=cplx(val),strict_applicable=bool(eig[0]>0),
                                 max_cross=float(max([abs(rsp[i,j]) for i in range(n) if i!=j] or [0.]))))
    assert max_identity<1e-10 and max_transform<1e-10
    # At zero frequency a force-to-velocity transfer of the standard oscillator
    # vanishes although damping and motion are possible. Strict D>0 excluded.
    osc=[r for r in rows if r["model"]=="M-damped-oscillator" and r["sector"]=="v" and r["nu_rad_s"]==0.][0]
    assert osc["hermitian_response"]==[0.,0.] and not osc["strict_applicable"]
    return dict(rows=rows,count=len(rows),max_identity=float(max_identity),max_covariance=float(max_transform))

def historical_limit_checks():
    # Scalar affine normalized u=t, X=1, A=0, adjacent correlation M=1,
    # O=0: D=S=1, so beta=0 despite nonzero velocity and no null capacity inference.
    def affine(t):
        x=t[:,None,None];return x,np.ones_like(x),np.zeros_like(x)
    results=[]
    for amp in [1.,1e-2,1e-4,1e-8,0.]:
        val,tr=eval_beta(affine,np.array([amp]),2.,.5,1.,256)
        # Exact mathematical limit for nonzero amplitude and finite Pc>0.
        expected=math.log((math.e+amp)/(math.e+1)) if amp else 0.
        assert abs(val-expected)<1e-12
        results.append(dict(amplitude=amp,beta=cplx(val),expected=expected))
    return results

def historical_csv_checks(resistance_csv, symmetry_csv):
    r=list(csv.DictReader(io.StringIO(resistance_csv)))
    s=list(csv.DictReader(io.StringIO(symmetry_csv)))
    vals=lambda k:[float(x[k]) for x in r]
    assert len(r)==6 and len(s)==30
    assert len(set(vals("mean_b_re_W_nat")))==len(set(vals("mean_b_im_W_nat")))==len(set(vals("K_J")))==1
    ratio=max(vals("mean_Pj_W"))/min(vals("mean_Pj_W"))
    err=max(abs(float(x["mean_Pe_W"])-float(x["mean_Pm_W"])-float(x["mean_Pj_W"])) for x in r)
    j=[x for x in s if x["robot"]=="JERPAT-9"]
    assert len(j)==10 and ratio>31.999999
    assert max(float(x["max_agencity_error"]) for x in s)==0
    return dict(resistance_rows=len(r),max_energy_balance_W=err,dissipation_ratio=ratio,
                fixed_b_re_W_nat=vals("mean_b_re_W_nat")[0],fixed_b_im_W_nat=vals("mean_b_im_W_nat")[0],
                fixed_kinetic_energy_J=vals("K_J")[0],
                symmetry_rows=len(s),historical_record_count=sum(int(x["n"]) for x in s),
                jerpat_rows=len(j),jerpat_historical_record_count=sum(int(x["n"]) for x in j),
                max_archived_agencity_error=max(float(x["max_agencity_error"]) for x in s),
                max_position_model_error_m=max(vals("position_model_error_m")))

if __name__=="__main__":
    out=dict(transport=model_checks(),physical=physical_checks(),geometry=geometry_checks(),
             resolvent=resolvent_checks(),historical_limits=historical_limit_checks(),joint_resources=joint_resource_check())
    if len(sys.argv)==3:
        with open(sys.argv[1]) as f,open(sys.argv[2]) as g:
            out["archived_csv"]=historical_csv_checks(f.read(),g.read())
    print(json.dumps(out,indent=2,sort_keys=True))
