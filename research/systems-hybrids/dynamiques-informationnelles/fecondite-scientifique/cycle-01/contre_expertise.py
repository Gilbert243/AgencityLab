"""Post-hoc F03 stress: compare stronger nonlinear and physics-inspired features.
No refitting on test; selection on validation. Reduced training size also assessed."""
from experience import *
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import PolynomialFeatures
def augment(d):
    # raw history includes last 61 strain samples then 61 repeated scalar samples
    x=d['R'][:,27:88]
    q=x[:,-1]; v=(x[:,-1]-x[:,-6])/.5
    old=(x[:,-6]-x[:,-11])/.5; a=(v-old)/.5
    vlong=(x[:,-1]-x[:,-21])/2
    # tertiary creep classical time to singularity proxy v/a, acceleration, log rate
    eps=1e-8
    f=np.c_[q,v,old,a,vlong,np.log(np.maximum(v,eps)),np.log(np.maximum(old,eps)),
            np.clip(v/np.maximum(a,eps),0,100),np.clip((1.8-q)/np.maximum(v,eps),0,100),
            np.clip(a/np.maximum(v,eps),-100,100),
            q*v,q*q,v*v,np.sqrt(np.maximum(v,0))]
    return np.c_[d['C'],f]
def run():
    seed=SEED+2000
    ds={name:dataset('F03',dom,n,seed+i) for i,(name,dom,n) in enumerate([('train','base',240),('val','base',100),('ID','base',140),('transfer','transfer',140),('transfer_high','transfer_high',140)])}
    for d in ds.values():d['P']=augment(d)
    rows=[]
    for n in (120,240):
      tr=ds['train']; va=ds['val']; mask=tr['group']<n
      for key in ('P','P+B','R','R+B'):
        def ff(d):return np.c_[d[key[0]],d['B']] if '+' in key else d[key]
        options=[
          ('logistic',make_pipeline(StandardScaler(),LogisticRegression(C=.1,max_iter=400))),
          ('hgb',HistGradientBoostingClassifier(max_iter=120,max_leaf_nodes=15,min_samples_leaf=12,l2_regularization=1,random_state=SEED)),
          ('trees',ExtraTreesClassifier(n_estimators=120,max_depth=12,min_samples_leaf=4,n_jobs=2,random_state=SEED,max_features=.8))]
        if key.startswith('P'): options.append(('quadratic',make_pipeline(StandardScaler(),PolynomialFeatures(2,include_bias=False),StandardScaler(),LogisticRegression(C=.03,max_iter=600))))
        fitted=[]
        for name,model in options:
          model.fit(ff(tr)[mask],tr['y'][mask]);pred=model.predict_proba(ff(va))[:,1]
          fitted.append((log_loss(va['y'],pred,labels=[0,1]),name,model))
        l,name,model=min(fitted,key=lambda x:x[0])
        for scen in ('ID','transfer','transfer_high'):
          d=ds[scen];p=model.predict_proba(ff(d))[:,1]
          rows.append(dict(train_runs=n,feature=key,model=name,val_loss=l,scenario=scen,loss=log_loss(d['y'],p,labels=[0,1]),auc=roc_auc_score(d['y'],p) if d['y'].sum() else None,brier=brier_score_loss(d['y'],p)))
    pd.DataFrame(rows).to_csv(OUT/'contre_expertise.csv',index=False)
    print(pd.DataFrame(rows).to_string(index=False))
if __name__=='__main__':
  with threadpool_limits(2):run()
