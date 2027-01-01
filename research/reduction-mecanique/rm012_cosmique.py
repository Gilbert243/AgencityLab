import numpy as np, json, csv
G=6.67430e-11; c=299792458.; hbar=1.054571817e-34; mu=1.32712440041279419e20
L=1.5e11; tau=L/c; euler=np.e
planets=[("Mercure",.330103,2439.4,57.9,.206),("Vénus",4.86731,6051.8,108.2,.007),("Terre",5.97217,6371.0084,149.6,.017),("Mars",.641691,3389.5,228,.094),("Jupiter",1898.125,69911,778.5,.049)]
ratios=[1/16,1/8,1/4,1/2,3/4,1,1.25,1.5,2]
def rollmean(a,k):
    # periodic histories, window ending at current observation inclusive
    N=len(a); ix=np.arange(N)+k; z=a[np.arange(-k,N)%N]
    cs=np.concatenate([np.zeros((1,)+a.shape[1:]),np.cumsum(z,axis=0)],axis=0)
    return (cs[ix+1]-cs[ix+1-k])/k
def crm(f,g,k):
    # common scalar scaling for all coordinates in each signal preserves dot-product correlation
    f=f-f.mean(axis=0);g=g-g.mean(axis=0)
    sf=np.linalg.norm(f);sg=np.linalg.norm(g)
    if not sf or not sg: return np.zeros(len(f))
    f=f/sf;g=np.roll(g/sg,k,axis=0)
    mf=rollmean(f,k);mg=rollmean(g,k)
    varf=rollmean(np.sum(f*f,axis=1),k)-np.sum(mf*mf,axis=1)
    varg=rollmean(np.sum(g*g,axis=1),k)-np.sum(mg*mg,axis=1)
    cov=rollmean(np.sum(f*g,axis=1),k)-np.sum(mf*mg,axis=1)
    den=np.sqrt(np.maximum(varf,0)*np.maximum(varg,0))
    return np.clip(np.divide(cov,den,out=np.zeros_like(cov),where=den>0),-1,1)
def state(p,N):
    name,mm,rp,R,e=p; m=mm*1e24;R*=1e9;rp*=1e3
    T=2*np.pi*np.sqrt(R**3/mu); phase=2*np.pi*np.arange(N)/N; E=phase.copy()
    for _ in range(12): E-=(E-e*np.sin(E)-phase)/(1-e*np.cos(E))
    assert np.max(abs(E-e*np.sin(E)-phase))<1e-12
    q=R*np.column_stack((np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)))
    r=np.linalg.norm(q,axis=1);v=np.sqrt(mu/R)*np.column_stack((-np.sin(E),np.sqrt(1-e*e)*np.cos(E)))/(1-e*np.cos(E))[:,None]
    vr=np.sum(q*v,axis=1)/r; a=-mu*q/r[:,None]**3
    jerk=-mu*(v/r[:,None]**3-3*q*(np.sum(q*v,axis=1)/r**5)[:,None])
    u=np.column_stack((q/L,v/c)); X=np.column_stack((tau*v/L,tau*a/c)); A=np.column_stack((tau*tau*a/L,tau*tau*jerk/c))
    V=np.sum(v*v,axis=1); wn=(V+tau*tau*mu*mu/r**4)/c**2
    mix=(tau*mu*vr/(c*c*r*r)*(1+2*tau*tau*mu/r**3))**2
    D2=np.sum(X*X,axis=1)+np.sum(X*A,axis=1)**2
    assert np.max(abs(D2-wn-mix))/np.max(D2)<1e-12
    Q=np.sqrt(wn)[:,None]; Qd=(np.sum(X*A,axis=1)/Q[:,0])[:,None]
    pc=m*c*c/tau
    return dict(name=name,m=m,rho=m/(4*np.pi*rp**3/3),pc=pc,T=T,R=R,e=e,u=u,X=X,Q=Q,Qd=Qd,D=np.sqrt(D2),wn=wn,mix=mix,rad=r,v2=V,D2=D2)
def evaluate(s,N,mode,ratio):
    k=round(ratio*N); f,g=(s['u'],s['X']) if mode=='state' else (s['Q'],s['Qd'])
    M=crm(f,f,k);O=crm(f,g,k);S=np.hypot(M,O);C=M+1j*O
    J=np.log1p((s['D']-S)/(euler+S))
    beta=np.divide(C,S,out=np.zeros_like(C),where=S>0)*J
    theta=np.angle(C); valid=S>0
    direction=np.exp(1j*theta[valid])
    counts=np.histogram(theta[valid],bins=36,range=(-np.pi,np.pi))[0]; pr=counts[counts>0]/counts.sum()
    # circular variance of angle in sliding windows, not linear variance across branch cut
    local=1-np.abs(rollmean(np.exp(1j*theta),k))
    return dict(ratio=ratio,Mmin=float(M.min()),Mmean=float(M.mean()),Omax=float(np.max(abs(O))),Smin=float(S.min()),contrast=float(np.mean(abs(J[valid]))),circvar=float(np.mean(local)),entropy=float(-np.sum(pr*np.log(pr))),beta=beta,M=M,O=O)
def summary(N):
    out=[]; allwin=[]; samples=[]
    for p in planets:
        s=state(p,N)
        for mode in ['state','norm']:
            candidates=[evaluate(s,N,mode,r) for r in ratios]
            eligible=[z for z in candidates if z['Mmin']>=.999 and z['Omax']<=.001]
            selected=min(eligible,key=lambda z:z['ratio'])
            assert selected['ratio']==1
            for z in candidates: allwin.append(dict(name=s['name'],mode=mode,**{k:v for k,v in z.items() if k not in ['beta','M','O']}))
            beta=selected['beta'];b=s['pc']*beta; ab=abs(beta); D=s['D']; w=s['wn'];U=((euler+np.sqrt(2))*np.exp(ab)-euler)**2
            # original orbital calibration, log-domain comparison, NOT derived for cosmic Pc
            R=s['R'];tauo=np.sqrt(R**3/mu);pco=s['m']*mu/(2*R*tauo)
            oldleft=R*s['v2']/mu+(R/s['rad'])**4
            oldlogreq=np.log((euler+np.sqrt(oldleft))/(euler+np.sqrt(2)))
            lower=np.log((euler+D)/(euler+np.sqrt(2)))
            f=G/c**5; alpha=G*s['m']**2/(hbar*c); k=hbar/(s['m']**2*c**4)
            def err(v):
                l=f*v; rr=alpha*(k*v); return float(np.max(abs(l-rr)/np.maximum(np.maximum(abs(l),abs(rr)),1e-300)))
            delta=np.roll(b,-1)-b
            row=dict(name=s['name'],mode=mode,T_days=s['T']/86400,rho=s['rho'],Pc=s['pc'],window_days=s['T']/86400,mean=float(abs(b).mean()),b0re=float(b[0].real),b0im=float(b[0].imag),min=float(abs(b).min()),max=float(abs(b).max()),beta_mean=float(ab.mean()),Dmax=float(D.max()),bound_min=float(U.min()),weak_max=float(w.max()),full_max=float(s['D2'].max()),min_slack=float(np.min(U-s['D2'])),lower_max=float(lower.max()),nontrivial=int(np.sum(lower>0)),viol=int(np.sum((ab>0)&(U<s['D2']))),lower_viol=int(np.sum((ab>0)&(ab<lower))),zeros=int(np.sum(ab==0)),identity_err=err(b),identity_abs_err=err(abs(b)),delta_err=err(delta),delta_abs_err=err(abs(delta)),old_viol=int(np.sum(abs(b)/pco<oldlogreq)),old_min_exponent=float(np.min(abs(b)/pco)),min_delta=float(abs(delta).min()),max_delta=float(abs(delta).max()),Mmin=selected['Mmin'],Omax=selected['Omax'],contrast_opt=max(candidates,key=lambda z:z['contrast'])['ratio'],angle_opt=min(candidates,key=lambda z:z['circvar'])['ratio'],entropy_opt=max(candidates,key=lambda z:z['entropy'])['ratio'])
            out.append(row)
            if N==2048:
                for i in range(N): samples.append([s['name'],mode,i,s['T']*i/N,s['rad'][i],np.sqrt(s['v2'][i]),b[i].real,b[i].imag,abs(b[i]),D[i],U[i],w[i],selected['M'][i],selected['O'][i]])
    return out,allwin,samples
a,win,samples=summary(2048); b,win2,_=summary(4096)
for r,z in zip(a,b): r['refine_rel_mean']=abs(r['mean']-z['mean'])/z['mean']
# exact periodic cycles: same arrays are reused, no fake independent experiments.
result=dict(tau=tau,N=2048,cycles=8,calibration_cycles=3,validation_cycles=3,warmup_cycles=2,results=a,windows=win,windows_refined=win2)
with open('rm012.json','w') as f: json.dump(result,f,indent=2)
with open('rm012_points.csv','w') as f:
    w=csv.writer(f);w.writerow(['planet','variant','phase_index','t_s','r_m','v_m_s','b_re','b_im','b_abs','D','bound_right','bound_left_weak','M','O']);w.writerows(samples)
print(json.dumps(a,indent=1))

# Additional checks at 2048 points: perturbation of w and signed inversion.
for p in planets:
    s=state(p,2048)
    for r in [.25,.5,.99,1,1.01,2]:
        z=evaluate(s,2048,'state',r)
        print(p[0],r,z['Mmin'],z['Omax'],z['beta'][0])
    beta=evaluate(s,2048,'state',1)['beta']
    Drec=np.e*np.expm1(beta.real+np.log1p(1/np.e))
    d=np.roll(beta,-1)-beta; D=s['D']
    expected=np.log1p((np.roll(D,-1)-D)/(np.e+D))
    print(p[0],'inversion',np.max(abs(Drec-D)),'variation',np.max(abs(d.real-expected)))
