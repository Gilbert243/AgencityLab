import numpy as np, json, csv
from numpy.polynomial import Polynomial, Legendre
from scipy.linalg import expm
from scipy.integrate import simpson
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import ExtraTreesRegressor
rng=np.random.default_rng(20270101)
m=1.; k0=1.; ks=np.array([6.,3.]); ts=np.array([.35,1.8]); L=.01; tau=1.; pc=m*(L/tau)**2/(2*tau); H=1.; duration=6.
# basis exact derivatives, envelope ensures q,v,a=0 at endpoints
xpoly=Polynomial([0,1]);env=(1-xpoly*xpoly)**3;basis=[env*Legendre.basis(i).convert(kind=Polynomial) for i in range(10)]
def matrices(t):
    x=1+2*t/duration
    return [np.column_stack([p.deriv(d)(x)*(2/duration)**d for p in basis]) for d in range(4)]
# independent high order Gauss-Legendre integral for physical ground truth
xg,wg=np.polynomial.legendre.leggauss(128);tg=(xg-1)*duration/2;vg=matrices(tg)[1]
Z=np.array([k*(((wg*duration/2)*np.exp(tg/tr))@vg) for k,tr in zip(ks,ts)]) # normalized by L
A=np.array([[0,1,0,0],[-k0/m,0,-1/m,-1/m],[0,ks[0],-1/ts[0],0],[0,ks[1],0,-1/ts[1]]])
P=expm(A*H); yrow=P[0,2:]; 
def makecoefs(n,inds):
    C=np.zeros((n,10));raw=rng.normal(size=(n,len(inds)));w=Z.sum(axis=0)[inds]
    raw-=((raw@w)/(w@w))[:,None]*w
    raw*=rng.uniform(.2,2.5,n)[:,None]/np.maximum(np.linalg.norm(raw,axis=1)[:,None],1e-12)
    C[:,inds]=raw
    return np.concatenate([C,-C],axis=0)
def corr(a,b):
    a=a-a.mean(axis=1,keepdims=True);b=b-b.mean(axis=1,keepdims=True)
    d=np.sqrt(np.sum(a*a,axis=(1,2))*np.sum(b*b,axis=(1,2)))
    return np.divide(np.sum(a*b,axis=(1,2)),d,out=np.zeros(len(a)),where=d>0)
def compute(C,step=.01):
    t=np.linspace(-duration,0,round(duration/step)+1);Q,V,AA,J=[C@B.T for B in matrices(t)]
    # analytic exact zeros at t=0 (also q and v initially); retain original roundoff for check
    endpoint=float(np.max(abs(np.column_stack((Q[:,-1],V[:,-1],AA[:,-1])))))
    Q[:,-1]=V[:,-1]=AA[:,-1]=0
    u=np.stack((Q,V),axis=-1);X=np.stack((V,AA),axis=-1);Ac=np.stack((AA,J),axis=-1)
    D=np.sqrt(np.sum(X*X,axis=-1)+np.sum(X*Ac,axis=-1)**2)
    parts=[]
    for w in [.5,1.,2.]:
        k=round(w/step)
        vals=[]
        for back in [1.,.75,.5,.25,0.]:
            i=len(t)-1-round(back/step);a=u[:,i-k+1:i+1];prev=u[:,i-2*k+1:i-k+1];prevX=X[:,i-2*k+1:i-k+1]
            M=corr(a,prev);O=corr(a,prevX);c=M+1j*O;S=abs(c);Jj=np.log1p((D[:,i]-S)/(np.e+S));b=np.divide(c,S,out=np.zeros_like(c),where=S>0)*Jj
            vals.append(b)
        parts.append(np.stack(vals,axis=1))
    B=np.concatenate(parts,axis=1)
    # B-only features use just t=0 for each window; delta-only 4 successive differences; all combined
    now=B[:,[4,9,14]]
    changes=np.concatenate([np.diff(z,axis=1) for z in parts],axis=1)
    def real(z):return np.column_stack((z.real,z.imag,abs(z)))
    # physics baseline from SAME sampled velocity observations and known relaxation parameters.
    zobs=np.column_stack([k*simpson(V*np.exp(t/tr),x=t,axis=1) for k,tr in zip(ks,ts)])
    ztrue=C@Z.T
    y=ztrue@yrow; yp=zobs@yrow
    # raw history samples: 61 q and v time series, same observable; plus basic summaries
    j=np.linspace(0,len(t)-1,61,dtype=int)
    raw=np.column_stack((Q[:,j],V[:,j]))
    # classical summary from observations over the same 5s effective span and full prior 6s.
    stats=np.column_stack((np.sqrt(np.mean(Q*Q,axis=1)),np.sqrt(np.mean(V*V,axis=1)),np.sqrt(np.mean(AA*AA,axis=1)),np.max(abs(Q),axis=1),np.max(abs(V),axis=1),np.max(abs(AA),axis=1)))
    return dict(B=B,now=real(now),delta=real(changes),combo=real(np.concatenate([now,changes],axis=1)),raw=raw,stats=stats,y=y,physics=yp,z=ztrue,endpoint=endpoint,match=float(np.max(abs(ztrue.sum(axis=1)))))
def mse(y,p):return float(np.sqrt(np.mean((y-p)**2)))
def metrics(y,p):return dict(rmse=mse(y,p),mae=float(np.mean(abs(y-p))),sign=float(np.mean(np.sign(p)==np.sign(y))),r2=float(1-np.sum((y-p)**2)/np.sum((y-y.mean())**2)))
def unsigned_metrics(y,p): return dict(rmse=mse(abs(y),p),mae=float(np.mean(abs(abs(y)-p))),r2=float(1-np.sum((abs(y)-p)**2)/np.sum((abs(y)-abs(y).mean())**2)))
def main():
    groups={'train':makecoefs(600,list(range(7))),'test':makecoefs(250,list(range(7))),'ood':makecoefs(250,list(range(4,10)))}
    dat={k:compute(v) for k,v in groups.items()}
    res={};tr=dat['train']; y=tr['y']
    # All predictions in q/L; reflected pairs never split, targets sign balanced.
    for k in ['test','ood']:
        z=dat[k];out={};yy=z['y']
        out['instant_zero']=metrics(yy,np.zeros_like(yy))
        out['physical']=metrics(yy,z['physics'])
        out['amplitude_constant']=unsigned_metrics(yy,np.full(len(yy),abs(y).mean()))
        out['physical_amplitude']=unsigned_metrics(yy,abs(z['physics']))
        for source in ['now','delta','combo','raw','stats']:
            model=make_pipeline(StandardScaler(),Ridge(alpha=1e-6 if source=='raw' else 1.0))
            model.fit(tr[source],y);pred=model.predict(z[source]);out[source+'_signed_ridge']=metrics(yy,pred)
            if source=='raw':out['raw_signed_then_abs']=unsigned_metrics(yy,abs(pred))
            # nonlinear amplitude model, identical model class across summaries
            model2=ExtraTreesRegressor(n_estimators=100,min_samples_leaf=4,random_state=41,n_jobs=4,max_features=1.0)
            model2.fit(tr[source],abs(y));out[source+'_amplitude_trees']=unsigned_metrics(yy,model2.predict(z[source]))
        # classical summaries plus b variation vs classical summaries alone
        model=ExtraTreesRegressor(n_estimators=100,min_samples_leaf=4,random_state=41,n_jobs=4,max_features=1.0)
        model.fit(np.column_stack((tr['stats'],tr['combo'])),abs(y));out['stats_plus_b_amplitude_trees']=unsigned_metrics(yy,model.predict(np.column_stack((z['stats'],z['combo']))))
        res[k]=out
    control={}
    for k,z in dat.items():
        n=len(z['y'])//2
        control[k]=dict(pairs=n,qva_endpoint_max=z['endpoint'],z_sum_max=z['match'],y_rms=mse(z['y'],np.zeros_like(z['y'])),y_min=float(z['y'].min()),y_max=float(z['y'].max()),reflection_b_max=float(np.max(abs(z['B'][:n]-z['B'][n:]))),reflection_y_max=float(np.max(abs(z['y'][:n]+z['y'][n:]))),example=dict(z=z['z'][0].tolist(),y=float(z['y'][0]),b0=[float(z['B'][0,9].real),float(z['B'][0,9].imag)],b0_mirror=[float(z['B'][n,9].real),float(z['B'][n,9].imag)]))
    # Verify convergence on a subset with doubled temporal resolution.
    c=groups['test'][:50];a=compute(c,.01);b=compute(c,.005)
    conv=dict(beta_max=float(np.max(abs(a['B']-b['B']))),physics_q_error_coarse=mse(a['y'],a['physics']),physics_q_error_fine=mse(b['y'],b['physics']))
    obj=dict(seed=20270101,constants=dict(m=m,k0=k0,ks=ks.tolist(),ts=ts.tolist(),L=L,tau=tau,Pc=pc,H=H,duration=duration),metrics=res,controls=control,convergence=conv)
    json.dump(obj,open('rm014_results.json','w'),indent=2)
    with open('rm014_samples.csv','w') as f:
        w=csv.writer(f);w.writerow(['split','pair','reflection','q_future_m','q_phys_m','z1_N','z2_N']+[f'beta_{i}_{p}' for i in range(15) for p in ['re','im']])
        for k,z in dat.items():
            n=len(z['y'])//2
            for i in range(len(z['y'])):w.writerow([k,i%n,1 if i<n else -1,L*z['y'][i],L*z['physics'][i],*(L*z['z'][i]),*np.column_stack((z['B'][i].real,z['B'][i].imag)).ravel()])
    print(json.dumps(obj,indent=2))
if __name__=='__main__':main()

def supplementary():
    # Reconstruct the exact split deterministically, then compare a compact raw-history baseline
    global rng
    rng=np.random.default_rng(20270101)
    groups={'train':makecoefs(600,list(range(7))),'test':makecoefs(250,list(range(7))),'ood':makecoefs(250,list(range(4,10)))}
    # Match the support of the b features (last 5 s, same underlying q,v observations),
    # 22 samples each of q and v, 44 features versus 45 b features.
    def compressed(C):
        t=np.linspace(-5,0,22);Q,V=[C@B.T for B in matrices(t)[:2]]
        return np.column_stack((Q,V))
    data= {k:compute(v,.005) for k,v in groups.items()}
    tr=data['train']; models={}
    for source in ('now','delta','combo','stats','stats_plus_b','raw44'):
        def feat(z,split):
            if source=='stats_plus_b':return np.column_stack((z['stats'],z['combo']))
            if source=='raw44':return compressed(groups[split])
            return z[source]
        model=ExtraTreesRegressor(n_estimators=100,min_samples_leaf=4,random_state=41,n_jobs=4,max_features=1.0)
        model.fit(feat(tr,'train'),abs(tr['y']))
        models[source]={k:unsigned_metrics(data[k]['y'],model.predict(feat(data[k],k))) for k in ['test','ood']}
    r=make_pipeline(StandardScaler(),Ridge(alpha=1e-6));r.fit(compressed(groups['train']),tr['y'])
    models['raw44_signed']={k:metrics(data[k]['y'],r.predict(compressed(groups[k]))) for k in ['test','ood']}
    models['raw44_signed_then_abs']={k:unsigned_metrics(data[k]['y'],abs(r.predict(compressed(groups[k])))) for k in ['test','ood']}
    # Same history shape at different amplitudes: present b identical at rest, future scales.
    scales=np.array([.5,1,2,4]);C=scales[:,None]*groups['test'][0];z=compute(C,.005)
    scale=[dict(scale=float(scales[i]),y_m=float(L*z['y'][i]),beta0=[float(z['B'][i,9].real),float(z['B'][i,9].imag)],delta_beta_025=[float((z['B'][i,9]-z['B'][i,8]).real),float((z['B'][i,9]-z['B'][i,8]).imag)]) for i in range(len(scales))]
    return dict(refined_models=models,scale_control=scale)
if __name__=='__main__':
    x=json.load(open('rm014_results.json'));x['supplementary']=supplementary()
    json.dump(x,open('rm014_results.json','w'),indent=2)
    print('SUPPL',json.dumps(x['supplementary'],indent=2))
