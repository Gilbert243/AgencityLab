"""P1–P8: fixed-payload prospective benchmark. Run from any directory.
Input: historical fused parquet. No future observations in encoders.
Outputs: scores.csv, predictions.csv.gz, audit.json. See RAPPORT.md.
"""
import argparse, json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cross_decomposition import PLSRegression
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from numpy.lib.stride_tricks import sliding_window_view as sw
from sklearn import __version__ as sklearn_version
import sys
OUT=Path(__file__).resolve().parent
# Same canonical equations and centered vector CRM (Aref=1 m, tau=1 s, Pc=6 W, w=2.5 s).
# Preserve exact stored decimal differences, including the exact S=0 convention.
from decimal import Decimal
def canonical(q,dt=.5,w=2.5,tau=1.,aref=1.,pc=6.):
    n=round(w/dt); h=dt/tau
    a=[Decimal(str(x)) for x in q.flat]
    k=max(0,max(-x.as_tuple().exponent for x in a))
    I=np.array([int(x.scaleb(k)) for x in a],object).reshape(q.shape)
    I=I-I[0]
    d=np.diff(I,axis=0)
    X=np.empty_like(I); A=np.empty_like(I)
    X[1:-1]=d[1:]+d[:-1]; X[0]=3*d[0]-d[1]; X[-1]=3*d[-1]-d[-2]
    A[1:-1]=np.diff(d,axis=0); A[0]=2*A[1]-A[2]; A[-1]=2*A[-2]-A[-3]
    v=X.astype(np.longdouble)/(2*h*10**k*aref); acc=A.astype(np.longdouble)/(h*h*10**k*aref)
    def cent(a):
        a=sw(a,n,axis=0); a=a-a[:,:,:1]
        return (n*a-a.sum(axis=2,keepdims=True)).astype(np.longdouble)
    def corr(a,c):
        a,c=a[n:],c[:-n]; den=np.sqrt((a*a).sum((1,2)))*np.sqrt((c*c).sum((1,2)))
        return np.r_[np.zeros(2*n-1),np.clip(np.divide((a*c).sum((1,2)),den,out=np.zeros(len(a),np.longdouble),where=den>0),-1,1)]
    M,O=corr(cent(I),cent(I)),corr(cent(I),cent(X))
    S=np.hypot(M,O); D=np.hypot(np.sqrt((v*v).sum(1)),(v*acc).sum(1)); J=np.log1p((D-S)/(np.e+S))
    beta=np.divide(J*(M+1j*O),S,out=np.zeros(len(q),np.clongdouble),where=S>0)
    return np.asarray(np.c_[beta.real,beta.imag]*pc,float)
def extract(path,exclude_long=False):
    physical=['kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J','potential_J','battery_J','temperature_K','power_electric_W','power_joule_W','heat_flux_W']
    d=pd.read_parquet(path,columns=['campagne','experience','robot','t_s','x_m','y_m','z_m','internal_delta_J']+physical)
    H=[]; B=[]; C=[]; Y=[]; ids=[]; hist=[]
    for (cam,exp,robot),g in d.groupby(['campagne','experience','robot'],sort=True):
        g=g.sort_values('t_s').reset_index(drop=True)
        # Campaign 001 F01 repetition excluded entirely to avoid duplicate contamination.
        if exp=='F01_repetition' or (exclude_long and robot=='Long'):continue
        dt=np.median(np.diff(g.t_s)); step=round(.5/dt)
        assert np.isclose(step*dt,.5,atol=1e-8)
        g=g.iloc[::step].reset_index(drop=True)
        q=g[['x_m','y_m','z_m']].to_numpy(float)
        bs=canonical(q)
        # At t, report b(t-.5) with last derivative sample at t.
        # 13 positions (6 seconds) cover all contributing windows/stencils.
        for i in range(12,len(g)-20,10):
            r=q[i-12:i+1]-q[i-12]
            H.append(r.ravel()); B.append(bs[i-1]); C.append(g.loc[i,physical].to_numpy(float))
            Y.append([g.battery_J[i]-g.battery_J[i+20],g.internal_delta_J[i+20]-g.internal_delta_J[i]])
            ids.append((cam,exp,robot,float(g.t_s[i])))
            v=np.diff(r,axis=0)/.5
            # Simple classical motion summaries, same 2 scalars as complex b.
            hist.append([np.linalg.norm(v[-1]),np.linalg.norm(v,axis=1).mean()])
    return tuple(np.array(x) for x in (H,B,C,Y,hist)),pd.DataFrame(ids,columns=['campagne','experience','robot','t_s'])
def quantize(z,train,bits=8):
    lo,hi=np.quantile(z[train],[.001,.999],axis=0); scale=np.where(hi>lo,hi-lo,1)
    return np.round(np.clip((z-lo)/scale,0,1)*(2**bits-1))/(2**bits-1)
def main():
    p=argparse.ArgumentParser(); p.add_argument('input',type=Path); p.add_argument('--exclude-long',action='store_true'); args=p.parse_args()
    path=args.input
    (H,B,C,Y,S),ids=extract(path,args.exclude_long)
    suffix="_sans_long" if args.exclude_long else ""
    train=((ids.campagne=='001')&~ids.experience.isin(['F03_geometrie','F05_depart'])).to_numpy()
    val=((ids.campagne=='001')&ids.experience.isin(['F03_geometrie','F05_depart'])).to_numpy()
    test=(ids.campagne=='002').to_numpy()
    assert not np.any(train&val) and not np.any(train&test)
    hs=StandardScaler().fit(H[train]); h=hs.transform(H)
    cs=StandardScaler().fit(C[train]); c=cs.transform(C)
    ys=StandardScaler().fit(Y[train]); y=ys.transform(Y)
    enc={'context_only':np.empty((len(H),0)), 'b_16bits':quantize(B,train), 'motion_16bits':quantize(S,train)}
    for n in [2,4,8]:
        enc[f'PCA_{8*n}bits']=quantize(PCA(n,random_state=42).fit(h[train]).transform(h),train)
        enc[f'PLS_{8*n}bits']=quantize(PLSRegression(n,scale=False).fit(h[train],y[train]).transform(h),train)
    enc['raw_312bits']=quantize(H,train) # 39 equally quantized coordinates
    # fixed shared present physical context, not charged to relative payload.
    scores=[]; preds=[]
    for name,z in enc.items():
        x=np.c_[c,z]
        candidates={'ridge':Ridge(alpha=1.),'trees':ExtraTreesRegressor(n_estimators=120,min_samples_leaf=5,random_state=123,n_jobs=2)}
        models=[]
        for key,model in candidates.items():
            model.fit(x[train],y[train]); pv=model.predict(x[val]); loss=np.mean(abs(pv-y[val]))
            models.append((loss,key,model))
        loss,key,model=min(models,key=lambda a:a[0])
        pred=ys.inverse_transform(model.predict(x))
        for group,mask in [('validation',val),('test_total',test)]+[(v,(test&(ids.experience==v).to_numpy())) for v in ids.loc[test,'experience'].unique()]:
            for k,target in enumerate(['battery_net_J','internal_delta_J']):
                scores.append(dict(encoder=name,payload_bits=z.shape[1]*8,model=key,split=group,target=target,n=int(mask.sum()),MAE=float(mean_absolute_error(Y[mask,k],pred[mask,k]))))
        out=ids.loc[test].copy();out['encoder']=name
        for k,target in enumerate(['battery_net_J','internal_delta_J']):
            out[target]=Y[test,k]; out['pred_'+target]=pred[test,k]
        preds.append(out)
    pd.DataFrame(scores).to_csv(OUT/('scores'+suffix+'.csv'),index=False)
    pd.concat(preds).to_csv(OUT/('predictions'+suffix+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
    audit=dict(exclude_long=args.exclude_long,input_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),n=len(H),train=int(train.sum()),validation=int(val.sum()),test=int(test.sum()),sklearn=sklearn_version,numpy=np.__version__,target_horizon_s=10,history_s=6,base_sample_s=.5,b_delay_s=.5,payload_bits_per_coordinate=8,context='9 current macro variables, identical access',test_experiments=ids.loc[test,'experience'].unique().tolist())
    (OUT/('audit'+suffix+'.json')).write_text(json.dumps(audit,indent=2))
    print(audit); print(pd.DataFrame(scores).query("split=='test_total'").to_string(index=False))
if __name__=='__main__':main()
