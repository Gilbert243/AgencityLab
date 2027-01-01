"""Composition of a direct-sum vector CRM, without changing scalar/additive theory."""
from pathlib import Path
import argparse, importlib.util, json, hashlib
import numpy as np,pandas as pd
LD=np.longdouble
e=np.exp(LD(1))
HERE=Path(__file__).resolve().parent

def moments(st,p,dt):
    n=round(st.W/dt)
    P=st.centered(p['I'],n); V=st.centered(p['xn'],n)/(2*LD(str(dt)))
    # With common decimal scale and n, norms may be unnormalised by the same factor.
    f=np.sum(P[n:]**2,axis=(1,2));g=np.sum(P[:-n]**2,axis=(1,2));h=np.sum(V[:-n]**2,axis=(1,2))
    idx=np.arange(2*n-1,len(p['I']))
    return idx,f,g,h

def reconstruct(st,pp,dt,m=LD(12)):
    # Shared mass/reference convention. K,P are the kinetic state and kinetic-energy interval difference.
    idx= moments(st,pp[0],dt)[0]; rows=[]
    for p in pp:
        i,f,g,h=moments(st,p,dt);assert np.array_equal(idx,i)
        j=np.real(p['beta'][i]*np.exp(-1j*p['Theta'][i])); K=m*np.sum(p['X'][i]**2,axis=1)*LD(st.AREF)**2/(2*LD(st.TAU)**2)
        P=m*np.sum(p['X'][i]*p['A'][i],axis=1)*LD(st.AREF)**2/LD(st.TAU)**3
        d=np.hypot(np.sqrt(2*LD(st.TAU)**2*K/(m*LD(st.AREF)**2)),LD(st.TAU)**3*P/(m*LD(st.AREF)**2))
        s=np.where(p['S'][i]>0,(e+d)*np.exp(-j)-e,0)
        M=s*np.cos(p['Theta'][i]);O=s*np.sin(p['Theta'][i]);rows.append((K,P,f,g,h,M,O))
    K,P,f,g,h=[sum(r[k] for r in rows) for k in range(5)]
    dm=np.sqrt(f*g);do=np.sqrt(f*h)
    M=np.divide(sum(np.sqrt(r[2]*r[3])*r[5] for r in rows),dm,out=np.zeros_like(dm),where=dm>0)
    O=np.divide(sum(np.sqrt(r[2]*r[4])*r[6] for r in rows),do,out=np.zeros_like(do),where=do>0)
    D=np.hypot(np.sqrt(2*LD(st.TAU)**2*K/(m*LD(st.AREF)**2)),LD(st.TAU)**3*P/(m*LD(st.AREF)**2))
    S=np.hypot(M,O);J=np.log1p((D-S)/(e+S));U=np.divide(M.astype(np.clongdouble)+1j*O,S,out=np.zeros_like(M,dtype=np.clongdouble),where=S>0)
    return idx,st.PC*J*U,M,O,D

def run(source,stable,out):
    spec=importlib.util.spec_from_file_location('stable',stable);st=importlib.util.module_from_spec(spec);spec.loader.exec_module(st)
    out.mkdir(parents=True,exist_ok=True)
    # Mathematically distinct components; scale only a prior block in one. Zero interface slots preserve all derivatives.
    n=10; dt=.25; scale=1000
    p=np.array([0,0,3,-2,4,1,-2,0,0,0,0,2,-1,3,0,1,-2,2,3,4,5,6],dtype=np.int64)
    q=np.array([0,0,-3,1,1,-2,3,0,0,0,0,3,1,-2,2,-1,0,3,-2,1,4,5],dtype=np.int64)
    k=19
    refs=[];examples=[];history=[]
    for fac in (1,2,5,10,25,100):
        x=p.copy();x[:n]*=fac;I=np.stack([x,q],axis=1).astype(object)
        pp=[st.pipeline(I[:,i:i+1],scale,dt) for i in range(2)]
        full=st.pipeline(I,scale,dt);idx,rec,*_=reconstruct(st,pp,dt);loc=np.flatnonzero(idx==k)[0]
        assert abs(rec[loc]-full['b'][k])<1e-12
        individual=[complex(r['b'][k]) for r in pp]
        theta=[float(r['Theta'][k]) for r in pp]
        phys=[(float(6*np.sum(r['X'][k]**2)),float(12*np.sum(r['X'][k]*r['A'][k]))) for r in pp]
        if not refs:refs=[individual,theta,phys]
        assert np.max(abs(np.array(individual)-refs[0]))<1e-12 and np.max(abs(np.array(theta)-refs[1]))<1e-12 and phys==refs[2]
        agg=complex(full['b'][k]);examples.append(dict(old_amplitude_factor=fac,decision_s=k*dt,b1_real=individual[0].real,b1_imag=individual[0].imag,b2_real=individual[1].real,b2_imag=individual[1].imag,theta1=theta[0],theta2=theta[1],K1_J=phys[0][0],P1_W=phys[0][1],K2_J=phys[1][0],P2_W=phys[1][1],joint_b_real=agg.real,joint_b_imag=agg.imag,additive_b_real=sum(individual).real,additive_b_imag=sum(individual).imag,abs_error_reconstruction=float(abs(rec[loc]-full['b'][k]))))
        for z in range(len(x)):history.append(dict(factor=fac,t_s=z*dt,x_m=x[z]/scale,y_m=q[z]/scale))
    ex=pd.DataFrame(examples);ex.to_csv(out/'contre_exemple.csv',index=False);pd.DataFrame(history).to_csv(out/'contre_exemple_trajectoires.csv',index=False)
    d=pd.read_parquet(source);d.campagne=d.campagne.astype(str).str.zfill(3);data=[]
    for (campaign,experiment),g in d.groupby(['campagne','experience']):
        for names in [('Short','Explorer'),('Safe','Erratique'),('Long','JERPAT-9')]:
            a,z=[g[g.robot==name].sort_values('t_s') for name in names]
            if not len(a) or not len(z):continue
            assert np.array_equal(a.t_s.to_numpy(),z.t_s.to_numpy())
            dt=round(float(np.median(np.diff(a.t_s))),10); cols=['position_x_m','position_y_m','position_z_m'];arr=np.concatenate([a[cols].to_numpy(),z[cols].to_numpy()],axis=1)
            I,scale=st.integer_positions(arr);pp=[st.pipeline(I[:,:3],scale,dt),st.pipeline(I[:,3:],scale,dt)];full=st.pipeline(I,scale,dt)
            idx,rec,M,O,D=reconstruct(st,pp,dt)
            delta=abs(rec-full['b'][idx]);assert np.max(delta)<1e-8,(campaign,experiment,names,np.max(delta))
            # Two different contracts: joint vector CRM vs sum of independently defined fluxes.
            additive=pp[0]['b'][idx]+pp[1]['b'][idx]
            dif=abs(full['b'][idx]-additive);equaldif=abs(full['b'][idx]-additive/2)
            data.append(dict(campagne=campaign,experience=experiment,part1=names[0],part2=names[1],n=len(idx),composition_max_error=float(delta.max()),M_max_error=float(np.max(abs(M-full['M'][idx]))),O_max_error=float(np.max(abs(O-full['O'][idx]))),D_max_error=float(np.max(abs(D-full['D'][idx]))),average_difference_joint_vs_sum=float(dif.mean()),max_difference_joint_vs_sum=float(dif.max()),mean_difference_equal_power_comparison=float(equaldif.mean()),max_difference_equal_power_comparison=float(equaldif.max())))
    table=pd.DataFrame(data);table.to_csv(out/'verification_paires.csv',index=False)
    jj=ex.joint_b_real+1j*ex.joint_b_imag;res=dict(pairs=len(table),rows=int(table.n.sum()),max_reconstruction_error=float(table.composition_max_error.max()),max_joint_vs_sum=float(table.max_difference_joint_vs_sum.max()),max_equal_power_comparison=float(table.max_difference_equal_power_comparison.max()),counterexample_joint_difference=float(max(abs(jj-jj.iloc[0]))),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),stable_sha256=hashlib.sha256(stable.read_bytes()).hexdigest(),meaning='Direct-sum virtual concatenation of independent recorded paths; not a physical multi-agent interaction experiment; fixed common reference mass & normalization; scalar additive theory is distinct.')
    (out/'manifest_composition.json').write_text(json.dumps(res,indent=2));print(ex.to_string(index=False));print(json.dumps(res,indent=2))
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(7,4));ax.plot(ex.joint_b_real,ex.joint_b_imag,'o-',label='CRM vectoriel joint');ax.scatter(ex.additive_b_real,ex.additive_b_imag,marker='x',label='somme des flux individuels');
    for k,r in ex.iterrows():ax.annotate(str(int(r.old_amplitude_factor)),(r.joint_b_real,r.joint_b_imag),xytext=(3,3),textcoords='offset points',fontsize=8)
    ax.set(xlabel='Re b (W·nat)',ylabel='Im b (W·nat)',title='Même β, Θ individuels et même état cinétique local');ax.legend();fig.tight_layout();fig.savefig(out/'composition.png',dpi=150);plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--stable',required=True,type=Path);p.add_argument('--out',default=HERE/'resultats',type=Path);a=p.parse_args();run(a.source,a.stable,a.out)
