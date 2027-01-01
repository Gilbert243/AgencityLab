"""Paired real ant experiments: condition diagnosis, late turning persistence.
No re-training of canonical beta. Units of exported virtual position not calibrated here.
"""
import sys,json,re
from pathlib import Path
import numpy as np,pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.pipeline import make_pipeline
from sklearn.metrics import log_loss,mean_absolute_error
from scipy.stats import binomtest
OUT=Path(__file__).resolve().parent
for p in ['programme_p1_p8','programme-p1-p8']:
    if (OUT.parent/p).exists():sys.path.insert(0,str(OUT.parent/p))
from experience import canonical
DT=.1
def load(path,lo,hi,smooth):
    d=pd.read_csv(path)
    # use only bins entirely before hi. Fill interior gaps within the segment.
    t=np.arange(round(lo/DT),round(hi/DT))*DT
    a=d[(d.t_s>=lo-1e-7)&(d.t_s<hi-1e-7)]
    if len(a)==0 or a.t_s.iloc[0]>lo+.3 or a.t_s.iloc[-1]<hi-.4:
        raise ValueError(path)
    q=np.c_[np.interp(t,a.t_s,a.x),np.interp(t,a.t_s,a.y)]
    q=pd.DataFrame(q).rolling(smooth,min_periods=1).mean().to_numpy()
    return q
def classical(q):
    v=np.diff(q,axis=0)/DT
    speed=np.linalg.norm(v,axis=1)
    turns=np.arctan2(v[:-1,0]*v[1:,1]-v[:-1,1]*v[1:,0],np.sum(v[:-1]*v[1:],axis=1))
    abs_turn=np.abs(turns)
    # chirality-independent direction persistence; contiguous 5s blocks.
    m=(len(turns)//50)*50
    a=turns[:m].reshape(-1,50)
    pers=np.divide(np.abs(a.sum(1)),np.abs(a).sum(1),out=np.zeros(len(a)),where=np.abs(a).sum(1)>1e-12)
    net=np.linalg.norm(q[-1]-q[0])
    path=np.linalg.norm(np.diff(q,axis=0),axis=1).sum()
    return np.array([speed.mean(),speed.std(),np.quantile(speed,.9),abs_turn.mean()/DT,
        np.quantile(abs_turn,.9)/DT,np.mean(pers),net/max(path,1e-12),
        np.abs(turns.sum())/max(abs_turn.sum(),1e-12),
        np.mean(np.sign(turns[1:])==np.sign(turns[:-1])),
        np.mean(np.linalg.norm(v[10:]-v[:-10],axis=1))])
def agen(q,w,aref):
    # trim complete history and terminal one-sided stencil
    b=canonical(q,dt=DT,w=w,tau=1.,aref=aref,pc=1.)[2*round(w/DT):-1]
    return np.array([b[:,0].mean(),b[:,1].mean(),np.std(b[:,0]),np.std(b[:,1]),
                     np.linalg.norm(b,axis=1).mean(),np.quantile(np.linalg.norm(b,axis=1),.9)])
def extract(w,aref,smooth):
    rows=[];C=[];B=[];Y=[]
    for f in sorted((OUT/'ants').glob('*.csv')):
        m=re.match(r'ant(\d+)_(VH|HV)_outbound([12])_([VH])\.csv',f.name)
        if not m:continue
        ant,order,trial,condition=m.groups()
        early=load(f,0,30,smooth);late=load(f,60,150,smooth)
        c=classical(early);b=agen(early,w,aref);y=classical(late)
        C.append(c);B.append(b);Y.append(y[[5,6]])
        rows.append([int(ant),condition,int(trial),f.name])
    return pd.DataFrame(rows,columns=['ant','condition','trial','file']),np.array(C),np.array(B),np.array(Y)
def eval_contract(w,aref,smooth):
    ids,C,B,Y=extract(w,aref,smooth)
    y=(ids.condition=='H').to_numpy(int); G=ids.ant.to_numpy()
    assert all(x==2 for x in ids.groupby('ant').size())
    predicts=[];res=[]
    # Group leave-one-ant-out, fixed model hyperparams, no selection on results.
    for method,x in [('classic',C),('beta',B),('classic_beta',np.c_[C,B])]:
        p=np.zeros(len(y)); py=np.zeros_like(Y)
        for ant in np.unique(G):
            tr=G!=ant;te=~tr
            clf=make_pipeline(StandardScaler(),LogisticRegression(C=1.,max_iter=2000))
            clf.fit(x[tr],y[tr]);p[te]=clf.predict_proba(x[te])[:,1]
            # Explicit known context and trial order for future outcome prediction.
            features=np.c_[x,y,ids.trial]
            mod=make_pipeline(StandardScaler(),Ridge(alpha=10.))
            mod.fit(features[tr],Y[tr]);py[te]=mod.predict(features[te])
        pairs=[]
        for ant in np.unique(G):
            i=np.flatnonzero((G==ant)&(y==1))[0];j=np.flatnonzero((G==ant)&(y==0))[0]
            pairs.append((p[i]>p[j],*(Y[i]-Y[j]),*(py[i]-py[j])))
        pairs=np.array(pairs)
        res.append(dict(method=method,w=w,aref=aref,smooth_points=smooth,n=len(y),pairs=len(pairs),
             accuracy=np.mean((p>=.5)==y),pair_correct=int(pairs[:,0].sum()),logloss=log_loss(y,p),
             persistence_MAE=mean_absolute_error(Y[:,0],py[:,0]),directness_MAE=mean_absolute_error(Y[:,1],py[:,1]),
             paired_persistence_MAE=mean_absolute_error(pairs[:,1],pairs[:,3]),
             paired_directness_MAE=mean_absolute_error(pairs[:,2],pairs[:,4])))
        for i,row in ids.iterrows():
            predicts.append(dict(**row.to_dict(),method=method,w=w,aref=aref,smooth_points=smooth,p_H=p[i],observed_persistence=Y[i,0],observed_directness=Y[i,1],pred_persistence=py[i,0],pred_directness=py[i,1]))
    # Only known context/trial, no early movement. Ridge same hyperparameter.
    py=np.zeros_like(Y);features=np.c_[y,ids.trial]
    for ant in np.unique(G):
        tr=G!=ant;te=~tr
        m=make_pipeline(StandardScaler(),Ridge(alpha=10.));m.fit(features[tr],Y[tr]);py[te]=m.predict(features[te])
    pairs=[]
    for ant in np.unique(G):
        i=np.flatnonzero((G==ant)&(y==1))[0];j=np.flatnonzero((G==ant)&(y==0))[0]
        pairs.append([*(Y[i]-Y[j]),*(py[i]-py[j])])
    pairs=np.array(pairs)
    res.append(dict(method='context_only',w=w,aref=aref,smooth_points=smooth,n=len(y),pairs=len(pairs),
                    persistence_MAE=mean_absolute_error(Y[:,0],py[:,0]),directness_MAE=mean_absolute_error(Y[:,1],py[:,1]),
                    paired_persistence_MAE=mean_absolute_error(pairs[:,0],pairs[:,2]),paired_directness_MAE=mean_absolute_error(pairs[:,1],pairs[:,3])))
    for i,row in ids.iterrows():
        predicts.append(dict(**row.to_dict(),method='context_only',w=w,aref=aref,smooth_points=smooth,p_H=np.nan,observed_persistence=Y[i,0],observed_directness=Y[i,1],pred_persistence=py[i,0],pred_directness=py[i,1]))
    return res,predicts,ids,C,B,Y
def main():
    result=[];pred=[]
    # Primary first; predefined sensitivity not model selection.
    for w,aref,smooth in [(2.5,1.,5),(1.,1.,5),(5.,1.,5),(2.5,.1,5),(2.5,10.,5),(2.5,1.,20)]:
        r,p,ids,C,B,Y=eval_contract(w,aref,smooth);result+=r;pred+=p
        if (w,aref,smooth)==(2.5,1.,5):
            out=ids.copy()
            for k in range(C.shape[1]):out[f'classic_{k}']=C[:,k]
            for k in range(B.shape[1]):out[f'beta_{k}']=B[:,k]
            out['late_persistence']=Y[:,0];out['late_directness']=Y[:,1]
            out.to_csv(OUT/'ants_features.csv',index=False)
            d=out.pivot(index='ant',columns='condition',values=['late_persistence','late_directness'])
            print('paired differences H-V')
            for k in ['late_persistence','late_directness']:
                z=d[k]['H']-d[k]['V']
                print(k,'mean',z.mean(),'median',z.median(),'H>V',int((z>0).sum()),'p_sign (descriptive)',binomtest(int((z>0).sum()),len(z)).pvalue)
    s=pd.DataFrame(result);s.to_csv(OUT/'ants_scores.csv',index=False)
    pd.DataFrame(pred).to_csv(OUT/'ants_predictions.csv',index=False)
    print(s.to_string(index=False))
if __name__=='__main__':main()
