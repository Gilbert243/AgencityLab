"""Independent physical corpus, IBM double pendulum; uses 1/10 sampled marker CSVs.
No physical Pc without power calibration. beta only; kinetic proxy for tip, not total energy.
"""
from experience import canonical,quantize
from pathlib import Path
import numpy as np,pandas as pd,json
from sklearn.preprocessing import StandardScaler
from sklearn.cross_decomposition import PLSRegression
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from sklearn.ensemble import ExtraTreesRegressor
OUT=Path(__file__).parent
def main():
    dt=.025; L1=.091;L2=.070;tau=np.sqrt(L1/9.81);w=.25
    H=[];B=[];C=[];Y=[];S=[];groups=[];times=[]
    for j in range(21):
        p=np.loadtxt(OUT/'pendule'/f'{j}.csv',delimiter=',')
        a=p[:,2:4]-p[:,:2];z=p[:,4:6]-p[:,2:4]
        n1=np.linalg.norm(a,axis=1);n2=np.linalg.norm(z,axis=1)
        assert min(n1.min(),n2.min())>0
        a=a/n1[:,None];z=z/n2[:,None];q=L1*a+L2*z
        beta=canonical(q,dt=dt,w=w,tau=tau,aref=L1,pc=1.)
        v=np.diff(q,axis=0)/dt
        # decision at t=i; beta at i-1, full centered stencil available
        for i in range(24,len(q)-10,10):
            r=q[i-24:i+1]-q[i-24]
            H.append(r.ravel());B.append(beta[i-1])
            C.append(np.r_[a[i],z[i],(a[i]-a[i-1])/dt,(z[i]-z[i-1])/dt,np.linalg.norm(v[i-1])])
            Y.append([.5*np.mean(np.sum(v[i:i+10]**2,axis=1)),np.linalg.norm(q[i+10]-q[i])])
            S.append([np.linalg.norm(v[i-1]),np.linalg.norm(v[i-24:i],axis=1).mean()])
            groups.append(j);times.append(i*dt)
    H,B,C,Y,S,groups=map(np.array,(H,B,C,Y,S,groups))
    tr=groups<12;va=(groups>=12)&(groups<16);te=groups>=16
    h=StandardScaler().fit(H[tr]).transform(H); c=StandardScaler().fit(C[tr]).transform(C)
    ys=StandardScaler().fit(Y[tr]);y=ys.transform(Y)
    enc={'state_only':np.empty((len(H),0)),'beta_16bits':quantize(B,tr),'motion_16bits':quantize(S,tr)}
    for n in [2,4,8]:
        enc[f'PCA_{8*n}bits']=quantize(PCA(n,random_state=42).fit(h[tr]).transform(h),tr)
        enc[f'PLS_{8*n}bits']=quantize(PLSRegression(n,scale=False).fit(h[tr],y[tr]).transform(h),tr)
    enc['raw_400bits']=quantize(H,tr)
    scores=[];preds=[]
    for name,z in enc.items():
        x=np.c_[c,z]; models=[]
        for key,m in [('ridge',Ridge(alpha=1)),('trees',ExtraTreesRegressor(n_estimators=120,min_samples_leaf=5,random_state=123,n_jobs=2))]:
            m.fit(x[tr],y[tr]);models.append((np.mean(abs(m.predict(x[va])-y[va])),key,m))
        _,key,m=min(models,key=lambda t:t[0]);pred=ys.inverse_transform(m.predict(x))
        for group,mask in [('validation',va),('test_total',te)]+[(str(j),groups==j) for j in range(16,21)]:
            for k,target in enumerate(['tip_specific_kinetic_proxy_m2_s2','tip_displacement_m']):
                scores.append(dict(encoder=name,payload_bits=8*z.shape[1],model=key,split=group,target=target,n=int(mask.sum()),MAE=float(np.mean(abs(pred[mask,k]-Y[mask,k])))))
        for i in np.where(te)[0]:
            preds.append([name,int(groups[i]),times[i],*Y[i],*pred[i]])
    pd.DataFrame(scores).to_csv(OUT/'pendulum_scores.csv',index=False)
    pd.DataFrame(preds,columns=['encoder','run','time_s','specific_kinetic','displacement','pred_specific_kinetic','pred_displacement']).to_csv(OUT/'pendulum_predictions.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    audit=dict(train=int(tr.sum()),validation=int(va.sum()),test=int(te.sum()),runs=21,dt=dt,w=w,tau=tau,aref=L1,pc='unknown; beta only',horizon=.25,history=.6,seed=123)
    (OUT/'pendulum_audit.json').write_text(json.dumps(audit,indent=2))
    print(audit);print(pd.DataFrame(scores).query("split=='test_total'").to_string(index=False))
if __name__=='__main__':main()
