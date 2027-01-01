"""Exact discrete cross-spectrum representation of the mixed polygon loop integral."""
from pathlib import Path
import argparse,json
import numpy as np,pandas as pd
from temporal_cycles import load,cadence,find_cycles,poly,KEY,KC,BCOLS
def spectral(k,z):
    n=len(k);a=np.fft.fft(k);c=np.fft.fft(z)
    freq=np.arange(n);minus=(-freq)%n
    terms=1j*np.sin(2*np.pi*freq/n)*c[minus]*a/n
    return np.sum(terms),terms
def polygon(k,z):
    return np.sum((z+np.roll(z,-1))*.5*(np.roll(k,-1)-k))
def run(source,manifest,out):
    d=load(source,manifest);rows=[]
    for key,g0 in d.groupby(KEY,sort=True):
     for dt in (.5,1.,2.):
      g=cadence(g0,dt)
      if len(g)<100:continue
      for i,c in enumerate(find_cycles(g)):
       u,v,ws,we,a,z,q,amp=c
       K=poly(g[KC].to_numpy(),u,v,ws,we);K[0]=K[-1]=q
       B=poly((g.b_re_W_nat+1j*g.b_im_W_nat).to_numpy(),u,v,ws,we)
       area=polygon(K,B);sp,terms=spectral(K,B)
       denom=np.sum(np.abs(terms))
       n=len(K)
       rows.append(dict(zip(KEY,key),cadence_s=dt,cycle=i,n_vertices=n,area_re=area.real,area_im=area.imag,spectral_re=sp.real,spectral_im=sp.imag,error=abs(area-sp),sum_abs_spectral_terms=float(denom),spectral_first_pair_fraction=float((abs(terms[1])+abs(terms[-1]))/denom) if denom>0 else np.nan))
    t=pd.DataFrame(rows);t.to_csv(out/'spectral_cycle_verification.csv',index=False)
    # Exact analytic generic signal family K=K0+a cos θ, b=B cos(θ−δ) (not a constructed physical agencity).
    # Discrete uniform polygon's integral is -N/2*a*B*sin(step)*sin(delta).
    syn=[]
    for n in [8,32,128,512]:
      th=2*np.pi*np.arange(n)/n
      for phi in [-np.pi/2,-np.pi/4,0,np.pi/4,np.pi/2]:
        K=5+2*np.cos(th);B=.8*np.cos(th-phi)
        expected=-n/2*2*.8*np.sin(2*np.pi/n)*np.sin(phi)
        a=polygon(K,B);s,_=spectral(K,B)
        assert abs(a-expected)<1e-12 and abs(s-expected)<1e-12
        syn.append({'n':n,'phase':phi,'polygon':a,'spectral_re':s.real,'discrete_formula':expected,'continuous_formula':-np.pi*2*.8*np.sin(phi)})
    pd.DataFrame(syn).to_csv(out/'spectral_signal_example.csv',index=False)
    result={'cycles':len(t),'max_spectral_polygon_error':float(t.error.max()),'max_relative_error_per_unit':float((t.error/np.maximum(1,np.hypot(t.area_re,t.area_im))).max()),'synthetic_generic_signal_cases':len(syn),'meaning':'Discrete Fourier index parameter, not physical frequency at nonuniform interpolated endpoints. Synthetic signals demonstrate mathematical phase effect, not realizable b of any prescribed mechanical motion.'}
    (out/'manifest_spectral.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
    assert result['max_relative_error_per_unit']<1e-10
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--manifest',required=True,type=Path);p.add_argument('--out',default=Path(__file__).parent/'resultats',type=Path);a=p.parse_args();run(a.source,a.manifest,a.out)
