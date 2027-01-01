"""Cycle 06: loss of signed chronology in the finite-window canonical observable.
Python/NumPy; independent transcription of equations, not imported package.
"""
from itertools import combinations
from pathlib import Path
import json,csv
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
OUT=Path(__file__).resolve().parent
T=4.; GAP=5.; J=.02; DAMP=.04; K=.1; KM=.1; L=.05; RM=1.; RTE=1.
C=10.; CM=15.; H=.05; HM=.1; TA=300.; ALPHA=.02; OBS=.05
def signs(n):
    a=-np.ones((len(list(combinations(range(n),n//2))),n))
    for r,idx in enumerate(combinations(range(n),n//2)):a[r,list(idx)]=1
    return a
def motion(t,s,gap=GAP):
    a=np.pi/T; q,v,acc,jerk=[np.zeros(len(s)) for _ in range(4)]
    for j in range(s.shape[1]):
        z=t-j*(T+gap)
        if 0<z<T:
            x=a*z; ss=s[:,j]
            q+=ss*np.sin(x)**4
            v+=ss*a*(np.sin(2*x)-.5*np.sin(4*x))
            acc+=ss*a*a*(2*np.cos(2*x)-2*np.cos(4*x))
            jerk+=ss*a**3*(-4*np.sin(2*x)+8*np.sin(4*x))
    return q,v,(J*acc+DAMP*v+K*q)/KM,(J*jerk+DAMP*acc+K*v)/KM
def canon(q,w,tau=1.,aref=1.):
    # Canonical scalar continuous sampled pipeline: successive gradient, adjacent CRM blocks.
    u=q/aref; X=np.gradient(u,OBS/tau,axis=1,edge_order=2)
    A=np.gradient(X,OBS/tau,axis=1,edge_order=2)
    n=round(w/OBS)
    U=sw(u,n,axis=1); V=sw(X,n,axis=1)
    def pearson(a,b):
        aa=a-a.mean(axis=-1,keepdims=True); bb=b-b.mean(axis=-1,keepdims=True)
        den=np.sqrt((aa*aa).sum(-1)*(bb*bb).sum(-1)); num=(aa*bb).sum(-1)
        return np.clip(np.divide(num,den,out=np.zeros_like(num),where=den>0),-1,1)
    M=np.zeros_like(u); O=M.copy()
    M[:,2*n-1:]=pearson(U[:,n:,:],U[:,:-n,:])
    O[:,2*n-1:]=pearson(U[:,n:,:],V[:,:-n,:])
    S=np.hypot(M,O); dyn=np.hypot(X,X*A)
    contrast=np.log((np.e+dyn)/(np.e+S))
    beta=np.divide(contrast*(M+1j*O),S,out=np.zeros_like(u,dtype=complex),where=S>0)
    return beta
def integrate(s,G,alpha=ALPHA,dt=.02,gap=GAP):
    end=(s.shape[1]-1)*(T+gap)+T
    y=np.zeros((len(s),9)); max_res=0.
    lam=(2*G+H)/C
    def rhs(t,y):
        q,v,i,di=motion(t,s,gap); x1,x2,xm=y[:,0],y[:,1],y[:,2]
        delta=x2-x1
        V=L*di+(RM+RTE)*i+KM*v+alpha*delta
        out=H*(x1+x2)+HM*xm
        return np.column_stack(((-alpha*(TA+x1)*i+.5*RTE*i*i+G*delta-H*x1)/C,
          (alpha*(TA+x2)*i+.5*RTE*i*i-G*delta-H*x2)/C,
          (RM*i*i+DAMP*v*v-HM*xm)/CM,
          V*i,out,i,(RM+RTE)*i*i,DAMP*v*v,2*alpha*TA/C*i-lam*y[:,8]))
    steps=round(end/dt)
    for j in range(steps):
        t=j*dt
        a=rhs(t,y); bb=rhs(t+dt/2,y+dt*a/2); cc=rhs(t+dt/2,y+dt*bb/2); d=rhs(t+dt,y+dt*cc)
        y+=dt*(a+2*bb+2*cc+d)/6
        if (j+1)%10==0 or j+1==steps:
            q,v,i,_=motion((j+1)*dt,s,gap)
            stored=.5*J*v*v+.5*K*q*q+.5*L*i*i+C*(y[:,0]+y[:,1])+CM*y[:,2]
            max_res=max(max_res,float(np.max(abs(y[:,3]-y[:,4]-stored))))
    return y,max_res
def main():
    results=[]; raw=[]; collisions=[]
    for n,gap in [(8,5.),(10,5.),(8,.5)]:
        s=signs(n); end=(n-1)*(T+gap)+T
        # exact grid and pulse masks: round t, zeros at endpoints
        tt=np.arange(round(end/OBS)+1)*OBS
        q=np.stack([motion(round(float(t),9),s,gap)[0] for t in tt],axis=1)
        for w in [.5,1.,2.,6.]:
            b=canon(q,w)
            diff=float(np.max(np.abs(b-b[0])))
            # Compare unique signatures using fixed numerical rounding; not an exact proof.
            uniq=len(np.unique(np.round(np.c_[b.real,b.imag],9),axis=0))
            mirror=float(np.max(np.abs(b-b[::-1])))
            collisions.append(dict(n=n,gap=gap,w=w,patterns=len(s),max_delta_beta=diff,distinct_rounded_signatures=uniq,mirror_error=mirror))
            if gap==5 and w<=2:assert diff<1e-10
        if gap!=5:continue
        for G in [.025,.2,.9]:
            y,res=integrate(s,G)
            delta=y[:,1]-y[:,0]; pred=y[:,8]
            # All b identical + common context: best constant for balanced signs is zero.
            rmse0=float(np.sqrt(np.mean(delta**2))); rmse=float(np.sqrt(np.mean((delta-pred)**2)))
            unique=len(np.unique(np.round(delta,9)))
            rec=dict(n=n,G=G,patterns=len(s),thermal_min=float(delta.min()),thermal_max=float(delta.max()),
                distinct_rounded_thermal=unique,rmse_beta_only=rmse0,rmse_signed_filter=rmse,
                sign_accuracy=float(np.mean(np.sign(delta)==np.sign(pred))),
                max_abs_net_charge=float(np.max(abs(y[:,5]))),joule_range=float(np.ptp(y[:,6])),
                source_work_min=float(y[:,3].min()),source_work_max=float(y[:,3].max()),
                mirror_work_error=float(np.max(abs(y[:,3]-y[::-1,3]))),
                mirror_delta_error=float(np.max(abs(delta+delta[::-1]))),energy_residual=res)
            results.append(rec)
            for k in range(len(s)):
                raw.append(dict(n=n,G=G,signs=''.join('+' if v>0 else '-' for v in s[k]),
                                delta=float(delta[k]),signed_prediction=float(pred[k]),source_work=float(y[k,3]),joule=float(y[k,6]),charge=float(y[k,5])))
            assert res<1e-6 and rec['max_abs_net_charge']<1e-8
    # convergence audit for 70 patterns and baseline conductance
    s=signs(8); y1,_=integrate(s,.2,dt=.02); y2,r2=integrate(s,.2,dt=.01)
    conv=float(np.max(abs((y1[:,1]-y1[:,0])-(y2[:,1]-y2[:,0]))))
    report=dict(collisions=collisions,thermal=results,convergence_delta=conv,fine_energy_residual=r2)
    (OUT/'resultats.json').write_text(json.dumps(report,indent=2))
    with (OUT/'protocoles.csv').open('w') as f:
        wr=csv.DictWriter(f,fieldnames=raw[0]);wr.writeheader();wr.writerows(raw)
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
