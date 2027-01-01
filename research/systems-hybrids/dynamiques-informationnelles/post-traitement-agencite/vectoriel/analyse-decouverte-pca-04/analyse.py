"""Découverte exploratoire : Sparse PCA, quasi-relations, bibliothèque symbolique parcimonieuse."""
import argparse, json, hashlib, itertools
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.decomposition import SparsePCA, PCA
from sklearn.linear_model import OrthogonalMatchingPursuit
from sklearn.model_selection import GroupKFold
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import StandardScaler
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

KEY=['campagne','experience','robot']
# Exclude position, velocity, U,V,n,E,B of substrate; no computational/CRM intermediates.
# U internal is excluded; voltage (tension) is not volume V.
RAW={'K':'kinetic_translation_J','Kr':'kinetic_rotation_J','F':'motor_force_N',
     'couple':'turn_torque_N_m','Temperature':'temperature_K','V_moteur':'voltage_motor_V',
     'I':'current_motor_A','P_elec':'power_electric_W','P_mec':'power_mechanical_W',
     'P_Joule':'power_joule_W','P_roul':'power_drag_W','Qdot':'heat_flux_W'}
COUNTERS={'W_mec':'motor_work_J','Q':'heat_to_environment_J','S_irr':'entropy_production_J_K',
          'E_prelevee':'gross_draw_J','E_recup':'regenerated_J','W_roul':'drag_loss_J','W_arret':'stop_loss_J'}
AG=['b_re','b_im','b_abs','cosTheta','sinTheta']
def digest(x):
    return hashlib.sha256(pd.util.hash_pandas_object(x,index=False).values.tobytes()).hexdigest()
def prepare(source):
    d=pd.read_parquet(source); assert d.shape==(194472,112)
    seen=set(); retained=[]; dropped=[]; points=[]; windows=[]
    for key,g in d.groupby(KEY,sort=True):
        g=g.sort_values('t_s').reset_index(drop=True)
        h=digest(g[['t_s']+list(RAW.values())+list(COUNTERS.values())+['potential_J','b_re_W_nat','b_im_W_nat','Theta']])
        if h in seen: dropped.append(key);continue
        seen.add(h);retained.append(key)
        t=g.t_s.to_numpy();step=np.median(np.diff(t))
        x=g[list(RAW.values())].rename(columns={v:k for k,v in RAW.items()}).copy()
        x['Ep_rel']=g.potential_J-g.potential_J.iloc[0] # fixed initial datum
        x['b_re']=g.b_re_W_nat;x['b_im']=g.b_im_W_nat;x['b_abs']=g.b_abs_W_nat
        defined=g.orientation_defined.to_numpy(bool)
        x['cosTheta']=np.where(defined,np.cos(g.Theta),np.nan);x['sinTheta']=np.where(defined,np.sin(g.Theta),np.nan)
        x['beta_re']=g.beta_re;x['beta_im']=g.beta_im;x['beta_abs']=g.beta_abs
        good=g.crm_history_complete & g.derivative_centered
        # common cadence, no undersampled duplicates. Uniform further sampling by trajectory.
        idx=np.flatnonzero(good & (np.abs(t/0.5-np.rint(t/0.5))<1e-6))
        z=x.iloc[idx].copy();z['t_s']=t[idx];z['group']='|'.join(key);z['campagne']=key[0];points.append(z)
        for T in [10,30]:
            for a in np.arange(10,t[-1]-T+1e-7,T):
                i=int(round(a/step));j=int(round((a+T)/step))
                if j>=len(g) or not good.iloc[i:j+1].all():continue
                z=x.iloc[i:j+1]; dur=t[j]-t[i]; w={}
                for c in z:
                    v=z[c].to_numpy();valid=np.isfinite(v)
                    # continuous means via trapezoid; orientation defined only on valid samples.
                    if c in ['cosTheta','sinTheta']:
                        w[c]=float(np.mean(v[valid])) if valid.any() else np.nan
                    else:w[c]=float(np.trapezoid(v,t[i:j+1])/dur)
                for c,raw in COUNTERS.items():w[c]=(g[raw].iloc[j]-g[raw].iloc[i])/dur
                w['dEp']=(g.potential_J.iloc[j]-g.potential_J.iloc[i])/dur
                w['t_s']=a;w['group']='|'.join(key);w['campagne']=key[0];w['window_s']=T;windows.append(w)
    return d,pd.concat(points,ignore_index=True),pd.DataFrame(windows),retained,dropped
def balanced(d,n=350):
    return pd.concat([g.iloc[np.unique(np.linspace(0,len(g)-1,min(n,len(g))).astype(int))] for _,g in d.groupby('group')],ignore_index=True)

def run(source,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    d,p,w,groups,dups=prepare(source)
    p.to_parquet(out/'observables_instant.parquet',index=False);w.to_csv(out/'fenetres.csv',index=False)
    # beta is equivalent to b/Pc here, not duplicated. Both present in tables.
    print('retained',len(groups),'dropped',len(dups),'points',len(p),'windows',len(w),flush=True)
    allp=[]; allv=[]; allr=[]; allsym=[]; allnorm=[]; baselines=[]
    for scale,frame in [('instant',p),('10s',w[w.window_s==10]),('30s',w[w.window_s==30])]:
      phys=[c for c in list(RAW)+['Ep_rel']+list(COUNTERS)+['dEp'] if c in frame]
      # Do not include both beta and b in same input; two representations at instantaneous scale to avoid modulus identity.
      reps={'complexe':['b_re','b_im','cosTheta','sinTheta'],'module':['b_abs','cosTheta','sinTheta']} if scale=='instant' else {'bilan':['b_re','b_im','b_abs','cosTheta','sinTheta']}
      for rep,ag in reps.items():
       for direction in ['001','002']:
        cols=phys+ag
        a=balanced(frame[frame.campagne==direction].dropna(subset=cols))
        z=balanced(frame[frame.campagne!=direction].dropna(subset=cols))
        # common support (orientation defined). Constants dropped on training.
        cols=[c for c in cols if a[c].std()>1e-12]
        phys0=[c for c in cols if c in phys];ag0=[c for c in cols if c in ag]
        scaler=StandardScaler().fit(a[cols]);X=scaler.transform(a[cols]); Y=scaler.transform(z[cols])
        for c,mu,sd in zip(cols,scaler.mean_,scaler.scale_):allnorm.append(dict(scale=scale,rep=rep,train=direction,variable=c,mean=mu,sd=sd))
        print(scale,rep,direction,len(a),len(z),len(cols),flush=True)
        # sparse PCA on balanced training sample, ordinary PCA calibration.
        pc=PCA().fit(X)
        for j,v in enumerate(pc.explained_variance_ratio_):allv.append(dict(scale=scale,rep=rep,train=direction,component=j+1,variance=v))
        # SparsePCA fit capped 1500 evenly distributed observations; scores use full balanced data
        sample=np.linspace(0,len(X)-1,min(1500,len(X))).astype(int)
        model=SparsePCA(n_components=6,alpha=3.0,max_iter=100,random_state=17,method='lars').fit(X[sample])
        for j,coef in enumerate(model.components_):
            if np.linalg.norm(coef)==0:continue
            coef=coef/np.linalg.norm(coef)
            if coef[np.argmax(abs(coef))]<0:coef=-coef
            score=X@coef;test=Y@coef
            mix=float(np.sum(coef[[cols.index(c) for c in ag0]]**2))
            allp.append(dict(scale=scale,rep=rep,train=direction,component=j+1,agency_fraction=mix,std_train=np.std(score),std_test=np.std(test),mean_test=np.mean(test),formula=' '.join(f'{v:+.8f} z({c})' for c,v in zip(cols,coef) if abs(v)>1e-12),n_terms=int((abs(coef)>1e-12).sum())))
        # near-null directions of pairs/triples with genuinely non-negligible weights in both domains
        C=X.T@X/len(X);cand=[]
        for k in [2,3,4]:
         for ids in itertools.combinations(range(len(cols)),k):
            ac=np.array([cols[i] in ag0 for i in ids])
            if not ac.any() or ac.all():continue
            ev,vec=np.linalg.eigh(C[np.ix_(ids,ids)]);v=vec[:,0]
            if np.min(abs(v))<.12 or np.linalg.norm(v[ac])<.25 or np.linalg.norm(v[~ac])<.25:continue
            if v[np.argmax(abs(v))]<0:v=-v
            cand.append((float(ev[0]),ids,v))
        for rank,(ev,ids,v) in enumerate(sorted(cand,key=lambda x:x[0])[:15],1):
            q=Y[:,ids]@v
            allr.append(dict(scale=scale,rep=rep,train=direction,rank=rank,std_train=np.sqrt(max(ev,0)),std_test=np.std(q),rms_test=np.sqrt(np.mean(q*q)),mean_test=np.mean(q),formula=' '.join(f'{u:+.8f} z({cols[i]})' for u,i in zip(v,ids))))
        # Explicit symbolic regression in a bounded dictionary (linear + squares + pair products).
        # Search OMP one to four terms; training grouped CV chooses number of terms.
        for target in [c for c in ag0+['Temperature','P_mec','P_elec'] if c in cols]:
          for scheme in (['classique'] if target in ag0 else ['classique','mixte']):
            allowed=[c for c in (phys0 if scheme=='classique' else cols) if c!=target]
            # For agencitic targets only classical predictors, avoiding algebraic identities.
            ids=[cols.index(c) for c in allowed];yi=cols.index(target)
            def lib(A):
              base=A[:,ids]
              terms=[base[:,j] for j in range(len(ids))]; names=[f'z({c})' for c in allowed]
              for i,j in itertools.combinations_with_replacement(range(len(ids)),2):
                terms.append(base[:,i]*base[:,j]);names.append(f'z({allowed[i]})*z({allowed[j]})')
              return np.column_stack(terms),names
            L,names=lib(X);Lt,_=lib(Y)
            cv=GroupKFold(n_splits=3); scores=[]
            for k in [1,2,3,4]:
              err=[]
              for tr,te in cv.split(L,groups=a.group):
                ss=StandardScaler().fit(L[tr]);m=OrthogonalMatchingPursuit(n_nonzero_coefs=k).fit(ss.transform(L[tr]),X[tr,yi]);q=m.predict(ss.transform(L[te]));err.append(np.mean(abs(q-X[te,yi])))
              scores.append(np.mean(err))
            k=int(np.argmin(scores))+1
            ss=StandardScaler().fit(L);m=OrthogonalMatchingPursuit(n_nonzero_coefs=k).fit(ss.transform(L),X[:,yi]);co=m.coef_/ss.scale_;ic=m.intercept_-co@ss.mean_;q=m.predict(ss.transform(Lt))
            r=Y[:,yi]-q
            allsym.append(dict(scale=scale,rep=rep,train=direction,target=target,scheme=scheme,terms=k,cv_mae=min(scores),test_mae=np.mean(abs(r)),test_rmse=np.sqrt(np.mean(r*r)),null_mae=np.mean(abs(Y[:,yi])),test_r2=1-np.mean(r*r)/np.var(Y[:,yi]) if np.var(Y[:,yi])>0 else np.nan,uses_agency=any(any(f'z({c})' in name for c in ag0) and abs(v)>1e-12 for name,v in zip(names,co)),formula=f'z({target}) = {ic:+.8f} '+' '.join(f'{v:+.8f} {n}' for v,n in zip(co,names) if abs(v)>1e-12)))
    for name,rows in [('sparse_pca',allp),('variance_pca',allv),('faible_variance',allr),('symbolique',allsym),('normalisation',allnorm)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
    (out/'manifest.json').write_text(json.dumps(dict(source_sha256=hashlib.sha256(Path(source).read_bytes()).hexdigest(),source_rows=len(d),source_cols=d.shape[1],groups=groups,duplicates=dups,instant_rows=len(p),windows=len(w),raw=RAW,counters=COUNTERS,agency=AG,notes='Raw beta retained, b is the representation in analysis; orientation defined only; standardized discovery on train campaign; independent campaign validation; no causality.'),indent=2))
    s=pd.DataFrame(allp);q=pd.DataFrame(allr);r=pd.DataFrame(allsym)
    fig,ax=plt.subplots(1,2,figsize=(12,5))
    f=s[(s.scale=='10s')&(s.train=='001')];ax[0].bar(f.component,f.agency_fraction);ax[0].set(xlabel='Composante Sparse PCA',ylabel='Part quadratique des coefficients agencitiques',ylim=(0,1))
    f=q[(q.scale=='10s')&(q.train=='001')];ax[1].scatter(f.std_train,f.rms_test);ax[1].plot([0,1],[0,1],'k--');ax[1].set(xlabel='Écart-type apprentissage (z)',ylabel='RMS résidu autre campagne (z)')
    fig.tight_layout();fig.savefig(out/'diagnostic.png',dpi=150)
    print('DONE',len(s),len(q),len(r),flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--source',required=True);parser.add_argument('--out',default='resultats');args=parser.parse_args();run(args.source,args.out)
