import numpy as np,json,csv
G=6.67430e-11;c=299792458.;h=1.054571817e-34;mu=1.32712440041279419e20
L=1.5e11; tau=L/c; m=1000.;Pc=m*c*c/tau
n=np.sqrt(mu/L**3); P=2*np.pi/n
cases=[('cercle',0.),('ellipse_0.1',.1),('comete_0.6',.6),('comete_0.95',.95),('survol_hyperbolique',1.4),('propulse_pulse',None)]
def trajectory(name,e,t):
    M=n*t
    if e is None:
        # Prescribed smooth displacement of a test body, not a flight plan;
        # net non-gravitational acceleration inferred, constant mass idealization.
        sig=.2*P; z=t/sig; f=.2*L*np.exp(-z*z/2)
        q=L*np.column_stack((np.cos(M),np.sin(M)));v=L*n*np.column_stack((-np.sin(M),np.cos(M)))
        a=-n*n*q;j=-n*n*v
        q[:,0]+=f;v[:,0]+=-z*f/sig;a[:,0]+=(z*z-1)*f/sig**2;j[:,0]+=(3*z-z**3)*f/sig**3
    else:
        if e<1:
            # robust solve at high e, reducing phase first
            ph=(M+np.pi)%(2*np.pi)-np.pi
            E=ph.copy();lo=ph-e;hi=ph+e
            for _ in range(55):
                E=(lo+hi)/2;res=E-e*np.sin(E)-ph
                lo=np.where(res<0,E,lo);hi=np.where(res>=0,E,hi)
            assert np.max(abs(E-e*np.sin(E)-ph))<1e-12
            q=L*np.column_stack((np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)))
            v=L*n*np.column_stack((-np.sin(E),np.sqrt(1-e*e)*np.cos(E)))/(1-e*np.cos(E))[:,None]
        else:
            lo=-np.full_like(M,20.);hi=-lo
            for _ in range(60):
                H=(lo+hi)/2;res=e*np.sinh(H)-H-M;lo=np.where(res<0,H,lo);hi=np.where(res>=0,H,hi)
            assert np.max(abs(e*np.sinh(H)-H-M))<1e-11
            q=L*np.column_stack((e-np.cosh(H),np.sqrt(e*e-1)*np.sinh(H)))
            v=L*n*np.column_stack((-np.sinh(H),np.sqrt(e*e-1)*np.cosh(H)))/(e*np.cosh(H)-1)[:,None]
        r=np.linalg.norm(q,axis=1);a=-mu*q/r[:,None]**3
        j=-mu*(v/r[:,None]**3-3*q*(np.sum(q*v,axis=1)/r**5)[:,None])
    return q,v,a,j
def calc(t,name,e):
    q,v,a,j=trajectory(name,e,t);r=np.linalg.norm(q,axis=1)
    u=np.column_stack((q/L,v/c));X=np.column_stack((tau*v/L,tau*a/c));A=np.column_stack((tau*tau*a/L,tau*tau*j/c))
    Q=np.linalg.norm(X,axis=1);Qd=np.sum(X*A,axis=1)/Q
    D2=Q*Q+np.sum(X*A,axis=1)**2
    v2=np.sum(v*v,axis=1);vr=np.sum(q*v,axis=1)/r
    grav=(v2+tau*tau*mu**2/r**4)/c**2
    strong=grav+(tau*mu*vr/(c*c*r*r)*(1+2*tau*tau*mu/r**3))**2
    if e is not None: assert np.max(abs(strong-D2))/np.max(D2)<1e-12
    return dict(u=u,X=X,Q=Q[:,None],Qd=Qd[:,None],D=np.sqrt(D2),D2=D2,r=r,v2=v2,grav=grav,acc=np.linalg.norm(a+mu*q/r[:,None]**3,axis=1),energy=.5*m*v2-m*mu/r)
def crm(f,g,k,idx):
    # Prefix sums on globally centered, normalized signals; direct redo if ill-conditioned.
    f=f-f.mean(axis=0);g=g-g.mean(axis=0)
    sf=np.linalg.norm(f);sg=np.linalg.norm(g)
    if not sf or not sg: return np.zeros(len(idx))
    f=f/sf;g=g/sg
    def prefix(x):return np.concatenate([np.zeros((1,)+x.shape[1:]),np.cumsum(x,axis=0)],axis=0)
    def mean(x,ii):
        C=prefix(x);return (C[ii+1]-C[ii+1-k])/k
    mf=mean(f,idx);mg=mean(g,idx-k)
    ff=mean(np.sum(f*f,axis=1),idx)-np.sum(mf*mf,axis=1)
    gg=mean(np.sum(g*g,axis=1),idx-k)-np.sum(mg*mg,axis=1)
    cross=f[k:]*g[:-k];cov=mean(np.sum(cross,axis=1),idx-k)-np.sum(mf*mg,axis=1)
    den=np.sqrt(np.maximum(ff,0)*np.maximum(gg,0))
    z=np.divide(cov,den,out=np.zeros_like(cov),where=den>0)
    bad=np.flatnonzero((ff<1e-15)|(gg<1e-15)|(abs(z)>1+1e-8))
    for i in bad:
        end=idx[i]+1;F=f[end-k:end].copy();H=g[end-2*k:end-k].copy();F-=F.mean(axis=0);H-=H.mean(axis=0)
        dd=np.linalg.norm(F)*np.linalg.norm(H);z[i]=np.sum(F*H)/dd if dd else 0
    return np.clip(z,-1,1)
def beta_eval(s,idx,k,mode,name):
    if mode=='norm' and name=='cercle': return np.zeros(len(idx),complex),np.zeros(len(idx)),np.zeros(len(idx))
    f,g=(s['u'],s['X']) if mode=='state' else (s['Q'],s['Qd'])
    M=crm(f,f,k,idx);O=crm(f,g,k,idx);C=M+1j*O;S=abs(C);J=np.log1p((s['D'][idx]-S)/(np.e+S))
    beta=np.divide(C,S,out=np.zeros_like(C),where=S>0)*J
    return beta,M,O
def err(v):
    left=G/c**5*v;right=(G*m*m/(h*c))*(h/(m*m*c**4)*v)
    return float(np.max(abs(left-right)/np.maximum(np.maximum(abs(left),abs(right)),1e-300)))
def run(N,export=False):
    # 4 reference cycles analysed, equal physical horizon [-2P,2P]; 4P prehistory.
    hstep=P/N;t=np.arange(-6*N,2*N+1)*hstep;idx=np.arange(4*N,8*N+1)
    output=[];sens=[];points=[]
    for name,e in cases:
        s=calc(t,name,e); periodic=e is not None and e<1
        # periodic: recurrence on a separate analytical cycle. Nonperiodic: perihelion timescale or pulse width.
        r_event=(1.4-1)*L;v_event=np.sqrt(mu/L)*np.sqrt((1.4+1)/(1.4-1))
        scale=1 if periodic else (r_event/v_event/P if e is not None else .2)
        for mode in (['state','norm'] if periodic else ['state']):
            candidates=[.125,.25,.5,1,2]
            if not periodic:candidates+= [scale/2,scale,2*scale]
            for ratio in candidates:
                k=max(2,round(ratio*N));B,M,O=beta_eval(s,idx,k,mode,name)
                sens.append(dict(name=name,mode=mode,ratio=k/N,Mmin=float(M.min()),Omax=float(np.max(abs(O))),mean=float(abs(B).mean()),phase0=[float(B[2*N].real),float(B[2*N].imag)]))
            for key,ratio in [('common',1),('adapted',scale)]:
                k=max(2,round(ratio*N));B,M,O=beta_eval(s,idx,k,mode,name);b=Pc*B;D=s['D'][idx];U=((np.e+np.sqrt(2))*np.exp(abs(B))-np.e)**2
                eligible=abs(B)>0;lower=np.log((np.e+D)/(np.e+np.sqrt(2)))
                row=dict(name=name,mode=mode,window=key,ratio=k/N,window_days=k*hstep/86400,N=len(idx),mean=float(abs(B).mean()),std=float(abs(B).std()),min=float(abs(B).min()),max=float(abs(B).max()),phase0=[float(B[2*N].real),float(B[2*N].imag)],real_min=float(B.real.min()),real_max=float(B.real.max()),imag_min=float(B.imag.min()),imag_max=float(B.imag.max()),min_r=float(s['r'][idx].min()/L),max_v=float(np.sqrt(s['v2'][idx].max())/1000),Dmax=float(D.max()),max_non_grav_acc=float(s['acc'][idx].max()),energy_span=float(np.ptp(s['energy'][idx])),b_zero=int(np.sum(~eligible)),viol=int(np.sum(eligible&(U<D*D))),grav_viol=int(np.sum(eligible&(U<s['grav'][idx]))),lower_positive=int(np.sum(eligible&(lower>0))),identity=err(b),delta=err(np.diff(b)),max_variation=float(np.max(abs(np.diff(B)))),Mmin=float(M.min()),Omax=float(np.max(abs(O))),min_bound=float(np.min(U[eligible])) if eligible.any() else None)
                output.append(row)
                if export and key=='adapted':
                    points += [[name,mode,t[j],s['r'][j],np.sqrt(s['v2'][j]),b[i].real,b[i].imag,D[i],M[i],O[i],U[i],s['acc'][j]] for i,j in enumerate(idx)]
    return output,sens,points
if __name__=='__main__':
 a,s,points=run(1024,True);z,_,_=run(2048)
 for x,y in zip(a,z):x['refine_abs_mean']=abs(x['mean']-y['mean'])
 print('Pc',Pc,'P_days',P/86400,'tau',tau)
 for x in a:
    if x['window']=='adapted' or (x['name'] in ['survol_hyperbolique','propulse_pulse']):print(json.dumps(x))
 json.dump(dict(Pc=Pc,P_days=P/86400,tau=tau,m=m,results=a,sensitivity=s),open('rm013.json','w'),indent=2)
 with open('rm013_points.csv','w') as f:
    w=csv.writer(f);w.writerow(['case','variant','t_s','r_m','v_m_s','b_re','b_im','D','M','O','bound','non_grav_acc']);w.writerows(points)

def matched_history(N):
    # Compact smooth displacement returning exactly to the circular trajectory at t=0.
    step=P/N;t=np.arange(-6*N,2*N+1)*step;base=calc(t,'cercle',0.)
    q,v,a,j=trajectory('cercle',0.,t)
    sig=.2*P; z=(t+sig)/sig;inside=abs(z)<1
    x=z[inside];h1=1-x*x;K=.2*L
    q[inside,0]+=K*h1**4
    v[inside,0]+=-8*K*x*h1**3/sig
    a[inside,0]+=K*(-8*h1**3+48*x*x*h1**2)/sig**2
    j[inside,0]+=K*(144*x*h1**2-192*x**3*h1)/sig**3
    u=np.column_stack((q/L,v/c));X=np.column_stack((tau*v/L,tau*a/c));A=np.column_stack((tau*tau*a/L,tau*tau*j/c))
    altered=dict(u=u,X=X,D=np.sqrt(np.sum(X*X,axis=1)+np.sum(X*A,axis=1)**2))
    idx=np.arange(6*N,8*N+1);k=N
    B0,_,_=beta_eval(base,idx,k,'state','cercle')
    B1,_,_=beta_eval(altered,idx,k,'state','matched')
    assert np.array_equal(base['u'][idx],u[idx]) and np.array_equal(base['X'][idx],X[idx])
    d=abs(B1-B0)
    out=dict(N=N,b0=[B0[0].real,B0[0].imag],b1=[B1[0].real,B1[0].imag],delta0=float(d[0]),delta_max=float(d.max()),delta_at_2w=float(d[-1]),state_diff=float(np.max(abs(base['u'][idx]-u[idx]))),activation_diff=float(np.max(abs(base['X'][idx]-X[idx]))),D_diff=float(np.max(abs(base['D'][idx]-altered['D'][idx]))),max_relative_identity=err(Pc*(B1-B0)))
    return out
if __name__=='__main__':
    controls=[matched_history(N) for N in [1024,2048]]
    print('MATCHED',json.dumps(controls))
    x=json.load(open('rm013.json'));x['matched_history']=controls
    json.dump(x,open('rm013.json','w'),indent=2)
