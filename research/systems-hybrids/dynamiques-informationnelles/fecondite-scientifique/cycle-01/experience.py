"""Prospective model benchmark. No claims of experimental validation.
Run: python experience.py. Models in reduced units; fixed common normalization,
not calibrated to a material. Seeded independent trajectories, no future in features."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import log_loss, roc_auc_score, brier_score_loss
from numpy.lib.stride_tricks import sliding_window_view
from threadpoolctl import threadpool_limits
OUT=Path(__file__).resolve().parent
DT=.02; OBS=.1; N=32; W=25; H=5.; LENGTH=36.; SEED=20270101
TIMES=np.arange(int(LENGTH/DT)+1)*DT
# x, phi, epsilon: reduced physical coordinates. No experimental SI calibration.
def simulate(axis, domain, count, seed):
    rng=np.random.default_rng(seed)
    m=count; steps=len(TIMES); obs=[]; event=np.full(m,np.inf)
    if axis=='F01':
        x=-np.ones(m)+rng.normal(0,.05,m); z=np.zeros(m)
        f0=rng.uniform(-.12,.12,m); r=rng.uniform(.0,.035,m)
        ramp=rng.random(m)<.75; r*=ramp
        noise=rng.uniform(.025,.15,m); shift=rng.uniform(10,28,m)
        if domain=='transfer': noise*=1.6
        for k,t in enumerate(TIMES):
            if k%5==0:obs.append(x[:,None].copy())
            event[(x>.5)&np.isinf(event)]=t
            f=f0+r*t
            if domain=='transfer': f=f0+r*.55*t+(t>=shift)*rng.uniform(.48,.75,m)*ramp
            z+=(-z/.3)*DT+noise*np.sqrt(DT)*rng.normal(size=m)
            x+=DT*(x-x**3+f+z)
    elif axis=='F02':
        theta=rng.uniform(-np.pi,np.pi,(m,N)); omega=rng.normal(0,.7,(m,N))
        if domain=='transfer': omega=rng.uniform(-1.25,1.25,(m,N))
        k0=rng.uniform(.05,.8,m); r=rng.uniform(0,.13,m)*(rng.random(m)<.75)
        streak=np.zeros(m)
        for k,t in enumerate(TIMES):
            zz=np.exp(1j*theta); Z=zz.mean(axis=1); R=abs(Z)
            if k%5==0:obs.append(np.stack([zz.real,zz.imag],axis=-1).reshape(m,-1))
            streak=np.where(R>=.8,streak+DT,0)
            event[(streak>=1)&np.isinf(event)]=t
            K=k0+r*t
            theta+=DT*(omega+K[:,None]*np.imag(Z[:,None]*zz.conj()))
    else:
        # Kelvin-Voigt equal-load-sharing fiber bundle; broken fibers cannot recover.
        thresholds=rng.uniform(.8,1.8,(m,128))
        if domain.startswith('transfer'): thresholds=.55+1.05*rng.weibull(4,(m,128))
        q=np.full(m,.05); peak=q.copy(); stress=rng.uniform(.35,1.05,m)
        if domain=='transfer_high': stress=rng.uniform(.65,1.6,m)
        eta=rng.uniform(3,12,m)
        for k,t in enumerate(TIMES):
            if k%5==0:obs.append(q[:,None].copy())
            surv=(thresholds>peak[:,None]).mean(axis=1)
            event[(surv==0)&np.isinf(event)]=t
            rate=(stress/np.maximum(surv,1/128)-q)/eta
            q=np.where(surv>0,np.maximum(0,q+DT*rate),q)
            peak=np.maximum(peak,q)
    return np.stack(obs,axis=1),event

def agencity(history,obs=OBS,w=2.5):
    # Quantized displacement, exact integer finite differences & centering.
    # Each computation uses ONLY the observed prefix; last derivative one-sided.
    n=round(w/obs); I=np.rint(history*1e8).astype(np.int64); I-=I[:1]
    d=np.diff(I,axis=0); xn=np.concatenate([(3*d[0]-d[1])[None],d[1:]+d[:-1],(3*d[-1]-d[-2])[None]])
    dd=np.diff(d,axis=0); an=np.concatenate([(2*dd[0]-dd[1])[None],dd,(2*dd[-1]-dd[-2])[None]])
    X=xn/(2*obs*1e8); A=an/(obs**2*1e8)
    D=np.hypot(np.linalg.norm(X[-1]),np.dot(X[-1],A[-1]))
    def cen(x):
        x=x-x[:1];return (len(x)*x-x.sum(axis=0)).astype(float)
    def corr(x,y):
        xx,yy=cen(x),cen(y); den=np.linalg.norm(xx)*np.linalg.norm(yy)
        return np.clip(np.sum(xx*yy)/den,-1,1) if den else 0.
    M=corr(I[-n:],I[-2*n:-n]); O=corr(I[-n:],xn[-2*n:-n]); S=np.hypot(M,O)
    # fixed reference Pc=1, tau=1, Aref=1 (reduced reference), numerical b=beta
    return np.log1p((D-S)/(np.e+S))*(M+1j*O)/S if S else 0j

def descriptors(x,axis,obs):
    v=np.diff(x,axis=0)/obs; a=np.diff(v,axis=0)/obs
    # Classical comparators: observable mean, dispersion, trend, speed, acceleration,
    # lagged correlations, spectra; rotor order parameter and frequency dispersion.
    if axis=='F02':
        p=x.reshape(len(x),-1,2); z=p[:,:,0]+1j*p[:,:,1]
        s=abs(z.mean(axis=1)); vel=np.angle(z[1:]*z[:-1].conj())/obs
        extra=np.r_[np.std(vel[-1]),np.mean(np.std(vel,axis=1)),np.mean(np.abs(vel))]
    else: s=x[:,0];extra=np.array([])
    def stats(y):
        y=np.asarray(y);center=y-y.mean()
        ac=np.dot(center[:-1],center[1:])/max(np.dot(center,center),1e-30)
        return np.array([y[-1],y.mean(),y.std(),y.min(),y.max(),np.mean(np.diff(y))/obs,ac,
                         np.std(y[len(y)//2:])-np.std(y[:len(y)//2]),
                         np.sum(abs(np.fft.rfft(center))[1:4]**2)/len(y)**2])
    c=np.r_[stats(s),stats(np.linalg.norm(v,axis=1)),stats(np.linalg.norm(a,axis=1)),extra]
    # Raw history with order parameter in rotor case; ordering fixed per run.
    raw=np.r_[c,x.ravel(),s]
    ag=np.array([agencity(x[:j],obs) for j in range(len(x)-4,len(x)+1)])
    agf=np.r_[ag[-1].real,ag[-1].imag,abs(ag[-1]),ag.real.mean(),ag.imag.mean(),abs(ag).mean()]
    return c,raw,agf

def dataset(axis,domain,count,seed,obs=OBS,limit=None):
    x,event=simulate(axis,domain,count,seed)
    stride=round(obs/OBS); x=x[:,::stride]; records=[]
    for i in range(count):
        for t in (6,10,14,18,22,26,30):
            if event[i]<=t:continue
            j=round(t/obs); window=x[i,j-round(6/obs):j+1]
            c,r,g=descriptors(window,axis,obs)
            records.append((i,t,int(event[i]<=t+H),c,r,g))
    if limit is not None: records=[z for z in records if z[0]<limit]
    return dict(group=np.array([z[0] for z in records]),time=np.array([z[1] for z in records]),y=np.array([z[2] for z in records]),C=np.stack([z[3] for z in records]),R=np.stack([z[4] for z in records]),B=np.stack([z[5] for z in records]))

def features(d,key):
    if key=='B':return d['B']
    if '+' in key:return np.c_[d[key[0]],d['B']]
    return d[key]

def train_eval(axis,train,val,tests):
    rows=[]; predictions=[]
    for key in ['B','C','C+B','R','R+B']:
        xx=features(train,key); vv=features(val,key)
        candidates=[]
        for name,model in [('logistic',make_pipeline(StandardScaler(),LogisticRegression(C=.1,max_iter=400))),('trees',ExtraTreesClassifier(n_estimators=90,max_depth=9,min_samples_leaf=8,n_jobs=2,random_state=SEED,max_features=.8))]:
            model.fit(xx,train['y']); p=model.predict_proba(vv)[:,1]
            candidates.append((log_loss(val['y'],p,labels=[0,1]),name,model))
        loss,name,model=min(candidates,key=lambda x:x[0])
        for scenario,d in tests.items():
            p=np.clip(model.predict_proba(features(d,key))[:,1],1e-8,1-1e-8)
            rows.append(dict(axis=axis,scenario=scenario,feature=key,model=name,val_loss=loss,n=len(p),runs=len(np.unique(d['group'])),positive=int(d['y'].sum()),loss=log_loss(d['y'],p,labels=[0,1]),auc=roc_auc_score(d['y'],p) if len(np.unique(d['y']))==2 else np.nan,brier=brier_score_loss(d['y'],p)))
            predictions.extend(dict(axis=axis,scenario=scenario,feature=key,run=int(g),time=float(t),y=int(y),p=float(v)) for g,t,y,v in zip(d['group'],d['time'],d['y'],p))
    return rows,predictions

def main():
    rows=[];pred=[];manifest={}
    # exact rest and translation on quantized coordinate, causality of prefix
    assert agencity(np.zeros((61,1)))==0
    q=(np.arange(61)*.01)[:,None];assert abs(agencity(q)-agencity(q+10))<1e-12
    for k,axis in enumerate(['F01','F02','F03']):
        seed=SEED+1000*k
        with threadpool_limits(2):
            tr=dataset(axis,'base',240,seed)
            va=dataset(axis,'base',100,seed+1)
            te=dataset(axis,'base',140,seed+2)
            od=dataset(axis,'transfer',140,seed+3)
            tests={'ID':te,'transfer':od}
            # Additional load sweep, introduced after original F03 transfer had zero events.
            if axis=='F03':tests['transfer_high']=dataset(axis,'transfer_high',140,seed+4)
            a,p=train_eval(axis,tr,va,tests);rows+=a;pred+=p
            print(axis,[(s,len(d['y']),int(d['y'].sum())) for s,d in [('train',tr),('val',va),('ID',te),('transfer',od)]],flush=True)
            manifest[axis]={'train_runs':240,'validation_runs':100,'test_runs':140,'transfer_runs':140,'seed':seed}
            if axis=='F03': manifest[axis].update(additional_transfer_runs=140,additional_transfer_seed=seed+4)
        pd.DataFrame(rows).to_csv(OUT/'scores.csv',index=False);pd.DataFrame(pred).to_csv(OUT/'predictions.csv.gz',index=False,compression='gzip')
    (OUT/'manifest.json').write_text(json.dumps({'model_parameters':manifest,'dt':DT,'obs':OBS,'window':2.5,'history':6,'horizon':H,'Aref_reduced':1,'tau_reduced':1,'Pc_reference':1,'numpy':np.__version__,'notes':'No material calibration. Simulation, not experiments. Fixed features and model-selection rule.'},indent=2))
if __name__=='__main__':main()
