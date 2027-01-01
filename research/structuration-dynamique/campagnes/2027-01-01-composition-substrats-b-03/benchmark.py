"""Exploratory prediction: same physical model, fixed agency contract, held-out force amplitudes.
No features after cutoff; all models receive the commanded disturbance amplitude.
"""
import numpy as np
from pathlib import Path
import json
# Load model definitions unchanged without executing the original three-resolution study.
ns={}
exec(Path(__file__).with_name("test.py").read_text().split("trials=[]")[0],ns)
end=20.; ns['END']=end
dt=.01; cutoff=17.; t_index=round(cutoff/dt)-1 # centered derivative's right endpoint <= cutoff
rows=[]
for amplitude in [1.,2.,3.,4.,5.,6.,7.]:
    ns['force']=lambda t,a=amplitude: -a*ns['sin'](ns['pi']*(t-15)/5)**2 if 15<t<20 else 0.
    for gain in [0.,.05,.10,.15,.20]:
        t,x,z,_,_=ns['sim'](gain,dt)
        state=x[:,:5].copy()
        state[:,4]-=ns['Ta']
        state/=np.array([1.,1.,10.,1.,1.])
        b=z[t_index]/np.array([6.,1.5,40.])
        history=state[round((cutoff-5)/dt):t_index+2:10].flatten()
        level=state[t_index+1]
        rows.append((amplitude,gain,float(x[-1,0]),np.r_[b.real,b.imag].astype(float),level,history))
amp=np.array([r[0] for r in rows]); y=np.array([r[2] for r in rows])
train=np.isin(amp,[2,4,6]); interp=np.isin(amp,[3,5]); extrap=np.isin(amp,[1,7])
features={'triplet_b':np.stack([r[3] for r in rows]),'instant_state':np.stack([r[4] for r in rows]),'history_pca6':np.stack([r[5] for r in rows])}
# add a single physically meaningful classical history feature to state (mean i)
hist=features['history_pca6']
features['instant_state']=np.column_stack((features['instant_state'],hist[:,3::5].mean(axis=1)))
hmean=hist[train].mean(0); hstd=hist[train].std(0); hstd[hstd<1e-12]=1
h=(hist-hmean)/hstd
u,s,v=np.linalg.svd(h[train],full_matrices=False)
features['history_pca6']=h@v[:6].T
# Same ridge penalty predeclared; amplitude observed by every model.
result={}
for label,f in features.items():
    a=np.column_stack((f,amp))
    mu=a[train].mean(0); sd=a[train].std(0); sd[sd<1e-12]=1
    a=(a-mu)/sd; a=np.column_stack((np.ones(len(a)),a))
    for alpha in [.01,1.]:
        penalty=np.eye(a.shape[1])*alpha; penalty[0,0]=0
        coef=np.linalg.solve(a[train].T@a[train]+penalty,a[train].T@y[train]); pred=a@coef
        result[f'{label}_ridge{alpha}']={k:float(np.sqrt(np.mean((pred[m]-y[m])**2))) for k,m in [('train',train),('interpolation',interp),('extrapolation',extrap)]}
import csv
with Path(__file__).with_name('benchmark-trials.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['force_amplitude_N','gain_A_per_N','position_20_m','b_m_re_over_Pc','b_th_re_over_Pc','b_em_re_over_Pc','b_m_im_over_Pc','b_th_im_over_Pc','b_em_im_over_Pc','q_17_m','v_17_m_s','Q_17_over_10C','i_17_A','T_17_minus_Ta_K','split'])
    for row in rows:
        a,g,target,b,level,_=row
        w.writerow([a,g,target,*b,*level,'train' if a in [2,4,6] else 'interpolation' if a in [3,5] else 'extrapolation'])
out={'n':len(rows),'train':int(train.sum()),'interpolation':int(interp.sum()),'extrapolation':int(extrap.sum()),'dt':dt,'cutoff_s':cutoff,'target':'position at 20 seconds, m','RMSE_m':result}
Path(__file__).with_name('benchmark.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
