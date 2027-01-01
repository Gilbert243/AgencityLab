"""Controlled counterexample and decision experiment, no proposed new b formula.
OU mechanical effective model; a probe force identifies hidden mobility.
"""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,ndtr
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from numpy.lib.stride_tricks import sliding_window_view as sw
import sys
OUT=Path(__file__).resolve().parent
for p in ['programme_p1_p8','programme-p1-p8']:
    if (OUT.parent/p).exists():sys.path.insert(0,str(OUT.parent/p))
from experience import canonical

def features(q,dt=.1,w=2.5):
    # Floating vectorization of existing canonical formula, validated below.
    n=round(w/dt)
    d=np.diff(q,axis=1); x=np.empty_like(q); A=np.empty_like(q)
    x[:,1:-1]=d[:,1:]+d[:,:-1];x[:,0]=3*d[:,0]-d[:,1];x[:,-1]=3*d[:,-1]-d[:,-2]
    A[:,1:-1]=np.diff(d,axis=1);A[:,0]=2*A[:,1]-A[:,2];A[:,-1]=2*A[:,-2]-A[:,-3]
    def centered(z):
        z=sw(z,n,axis=1)
        return z-z.mean(axis=-1,keepdims=True)
    def corr(z,u):
        z,u=z[:,n:],u[:,:-n];den=np.linalg.norm(z,axis=-1)*np.linalg.norm(u,axis=-1)
        return np.clip(np.divide((z*u).sum(-1),den,out=np.zeros_like(den),where=den>0),-1,1)
    m,o=corr(centered(q),centered(q)),corr(centered(q),centered(x))
    s=np.hypot(m,o);v=x/(2*dt);acc=A/dt**2
    D=np.hypot(np.abs(v),v*acc)[:,2*n-1:];j=np.log1p((D-s)/(np.e+s))
    beta=np.divide(j*(m+1j*o),s,out=np.zeros_like(m,dtype=complex),where=s>0)
    return beta

def main():
    rng=np.random.default_rng(20270101); n=60;dt=.1;duration=n*dt;a=1.;D=.02
    rho=np.exp(-a*dt);sigma=np.sqrt(D/a*(1-rho*rho));mu=np.array([1.,.5])
    N=2400;lab=np.tile([0,1],N); q0=rng.normal(0,np.sqrt(D/a),N)
    noise=rng.normal(size=(N,n)); q0=np.repeat(q0,2);noise=np.repeat(noise,2,axis=0)
    # same unforced path for each pair; independent pairs in training/test.
    train=np.arange(2*N)<2*1200;test=~train;target=.1;g=mu*(1-np.exp(-1.));force_cap=.5
    def action(p):
        return np.clip(target*(p*g[0]+(1-p)*g[1])/(p*g[0]**2+(1-p)*g[1]**2),0,force_cap)
    rows=[];preds=[];checks=[]
    for force in [0.,.05,.1,.2,.4,.8]:
        q=np.zeros((2*N,n+1));q[:,0]=q0
        mean=mu[lab]*force*(1-rho)/a
        for j in range(n):q[:,j+1]=rho*q[:,j]+mean+sigma*noise[:,j]
        r=q[:,1:]-rho*q[:,:-1];m0,m1=mu*force*(1-rho)/a
        exact=expit((m0-m1)*(r.sum(1)-n*(m0+m1)/2)/sigma**2)
        et=q[:,-1]-rho**n*q[:,0];e0,e1=mu*force*(1-rho**n)/a
        endpoint=expit((e0-e1)*(et-(e0+e1)/2)/(D/a*(1-rho**(2*n))))
        beta=features(q)
        for k in [0,1,100]:
            ref=canonical(q[k,:,None],dt=dt,w=2.5,tau=1.,aref=1.,pc=1.)[49:]
            err=np.max(np.abs(beta[k]-(ref[:,0]+1j*ref[:,1])));checks.append(err);assert err<1e-8
        # all beta points incl terminal one-sided numerical stencil, observations stop at T.
        bf=np.c_[beta.real.mean(1),beta.imag.mean(1),beta.real.std(1),beta.imag.std(1),np.abs(beta).mean(1),np.abs(beta).max(1)]
        model=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=1000)).fit(bf[train],lab[train]==0)
        bp=model.predict_proba(bf)[:,1]
        assert force!=0 or np.array_equal(q[::2],q[1::2])
        analytic=float(ndtr(abs(m0-m1)*np.sqrt(n)/(2*sigma)))
        for name,p in [('prior',np.full(len(q),.5)),('endpoint',endpoint),('beta',bp),('full_likelihood',exact)]:
            pred=action(p[test]);err=(g[lab[test]]*pred-target)**2;acc=np.mean((p[test]>=.5)==(lab[test]==0))
            rows.append(dict(probe_N=force,method=name,accuracy=acc,terminal_mean_mse_m2=err.mean(),optimal_accuracy=analytic,mean_net_work_J=force**2*mu.mean()*(1-rho**n)/a))
            for i,j in enumerate(np.flatnonzero(test)):preds.append((force,name,int(j//2),int(lab[j]),p[j],pred[i],err[i]))
    df=pd.DataFrame(rows);print(df.to_string(index=False));print('max canonical discrepancy',max(checks));print('paired exact passive equality: PASS')
    df.to_csv(OUT/'probe_scores.csv',index=False)
    pd.DataFrame(preds,columns=['probe_N','method','pair','class','posterior_class0','decision_N','squared_error_m2']).to_csv(OUT/'probe_predictions.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    # exact classical thermal coupling: equal store, total steady heat flow & entropy, unequal local response
    C=20.;Th=320.;Tc=280.;T0=300.;delta=5.;P=15.
    thermal=[]
    for G1,G2 in [(1.,3.),(3.,1.)]:
        limit=2*G1*delta;eq=P/(2*G1)
        tcross=-C/(2*G1)*np.log(1-delta/eq) if eq>delta else np.inf
        for t in np.arange(0,61):
            thermal.append(dict(G1_W_K=G1,G2_W_K=G2,t_s=t,T1_K=T0+eq*(1-np.exp(-2*G1*t/C)),T2_K=T0,
                initial_store_relative_J=0.,initial_total_flow_W=(G1+G2)*(Th-T0),initial_entropy_W_K=(G1+G2)*(Th-T0)*(1/Tc-1/Th),
                max_sustainable_local_input_W=limit,time_to_limit_s=tcross))
    pd.DataFrame(thermal).to_csv(OUT/'thermal_allocation.csv',index=False)
    print('thermal:',[(x['G1_W_K'],x['max_sustainable_local_input_W'],x['time_to_limit_s']) for x in thermal if x['t_s']==0])
if __name__=='__main__':main()
