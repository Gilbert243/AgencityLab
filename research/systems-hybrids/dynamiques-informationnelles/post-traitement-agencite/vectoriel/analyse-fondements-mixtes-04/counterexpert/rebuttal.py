"""Exact time-reversal duality for archived vector CRM; no theory changes."""
import argparse, hashlib, importlib.util, json
from pathlib import Path
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
DEFAULT_STABLE=HERE.parents[1]/"agencity-mixed/repo/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py"
LD=np.longdouble
def loadstable(path):
 spec=importlib.util.spec_from_file_location("stable",path)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def analyze(p,scale,dt,st):
 n=round(st.W/dt);N=len(p)
 f=st.pipeline(p,scale,dt);r=st.pipeline(p[::-1],scale,dt)
 idx=np.arange(2*n,N-1);rev=N+2*n-2-idx
 # x and y two centered positional blocks, n* integer centered by exact archived routine.
 dx=st.centered(f['I'],n)/(LD(n)*LD(str(scale)))
 dv=st.centered(f['xn'],n)/(LD(n)*LD(str(scale))*2*LD(str(dt)))
 ends=idx-n+1; old=ends-n
 x,y=dx[ends],dx[old];vx,vy=dv[ends],dv[old]
 def norm(v):return np.sqrt(np.sum(v*v,axis=(1,2)))
 nx,ny,nvx,nvy=map(norm,(x,y,vx,vy))
 # Use exact integer centered collars before conversion to avoid cancellation.
 I=f['I']; sx=np.array([I[j:j+n].sum(axis=0) for j in ends],object);sy=np.array([I[j:j+n].sum(axis=0) for j in old],object)
 def centered_collar(js,total):return (n*I[js]-total).astype(LD)/(LD(n)*LD(str(scale)))
 x0=centered_collar(ends-1,sx);x1=centered_collar(ends+n,sx)
 y0=centered_collar(old-1,sy);y1=centered_collar(old+n,sy)
 edge=(np.sum(x[:,:,-1]*y1+y[:,:,-1]*x1-x[:,:,0]*y0-y[:,:,0]*x0,axis=1))/2
 # d from kinetic centered velocity, discrete variation of adjacent interval kinetic energy, using mass.
 m=LD(12); dpos=np.diff(I,axis=0).astype(LD)/(LD(str(scale))*LD(str(dt)))
 v=(dpos[1:]+dpos[:-1])/2
 K=m*np.sum(v*v,axis=1)/2
 Pi=m*(np.sum(dpos[1:]*dpos[1:],axis=1)-np.sum(dpos[:-1]*dpos[:-1],axis=1))/(2*LD(str(dt)))
 D_phys=np.sqrt(2*st.TAU**2*K/(m*st.AREF**2)+(st.TAU**3*Pi/(m*st.AREF**2))**2)
 di,dj=D_phys[idx-1],D_phys[old-1]
 B,C=f['beta'][idx],r['beta'][rev];th,ph=f['Theta'][idx],r['Theta'][rev]
 J=np.real(B*np.exp(-1j*th)); L=np.real(C*np.exp(-1j*ph))
 sf=di+(np.exp(LD(1))+di)*np.expm1(-J);sr=dj+(np.exp(LD(1))+dj)*np.expm1(-L)
 ok=(nx>0)&(ny>0)&(nvx>0)&(nvy>0)&(f['S'][idx]>0)&(r['S'][rev]>0)
 # exact mixed identity: Δt*(norm x norm vy S_f sinΘ_f - norm y norm vx S_r sinΘ_r) = boundary.
 a=LD(str(dt))*nx*nvy; d=LD(str(dt))*ny*nvx
 lhs=a*sf*np.sin(th)-d*sr*np.sin(ph)
 scale_err=np.maximum(LD('1e-30'),abs(a*sf*np.sin(th))+abs(d*sr*np.sin(ph))+abs(edge))
 m_err=abs(sf*np.cos(th)-sr*np.cos(ph)); abs_err=abs(lhs-edge)
 # Reverse β reconstructed from forward final quantities, classical norm/dispersion, two end kinetic states, boundary.
 rr_cos=sf*np.cos(th)
 rr_sin=np.divide(a*sf*np.sin(th)-edge,d,out=np.zeros_like(d),where=d>0)
 rr=np.hypot(rr_cos,rr_sin)
 rr_dir=np.divide(rr_cos+1j*rr_sin,rr,out=np.zeros_like(rr,dtype=np.clongdouble),where=rr>0)
 beta_hat=np.log1p((dj-rr)/(np.exp(LD(1))+rr))*rr_dir
 beta_error=abs(beta_hat-C)
 # Conditional numerical amplification indicators. Explicitly separate true denominator and cancellations.
 den_ratio=np.divide(a,d,out=np.full_like(a,np.inf),where=d>0)
 cancellation=np.divide(abs(a*sf*np.sin(th))+abs(edge),d,out=np.full_like(a,np.inf),where=d>0)
 # Normed error bound for perturbed Cartesian recovered structural pair.
 # If S_r>0 and epsilon bounds Euclidean errors of Cartesian coordinates, beta error <= epsilon*(1/e+2|J_r|/S_r).
 true_coordinates=sr*np.cos(ph)+1j*sr*np.sin(ph)
 pair_error=abs(rr_cos+1j*rr_sin-true_coordinates)
 beta_error_bound=pair_error*(1/np.exp(LD(1))+np.divide(2*abs(L),sr,out=np.full_like(sr,np.inf),where=sr>0))
 ref = pd.DataFrame(dict(index=idx,reverse_index=rev,valid=ok,edge_m2=edge.astype(float),lhs_m2=lhs.astype(float),absolute_residual=abs_err.astype(float),relative_residual=(abs_err/scale_err).astype(float),memory_residual=m_err.astype(float),reversal_reconstruction_error_W_nat=(st.PC*beta_error).astype(float),actual_reversal_difference_W_nat=(st.PC*abs(B-C)).astype(float),theta_forward=th.astype(float),theta_reverse=ph.astype(float),b_forward_re_W_nat=(st.PC*B.real).astype(float),b_forward_im_W_nat=(st.PC*B.imag).astype(float),b_reverse_re_W_nat=(st.PC*C.real).astype(float),b_reverse_im_W_nat=(st.PC*C.imag).astype(float),
 reverse_dispersion_product_m2=d.astype(float),forward_to_reverse_product_ratio=den_ratio.astype(float),
 cancellation_scale=cancellation.astype(float),reverse_structure_norm=sr.astype(float),
 pair_error=pair_error.astype(float),b_error_bound_W_nat=(st.PC*beta_error_bound).astype(float)))
 return ref

def main():
 ap=argparse.ArgumentParser();ap.add_argument("--source",type=Path,required=True);ap.add_argument("--stable",type=Path,default=DEFAULT_STABLE);ap.add_argument("--out",type=Path,default=HERE/'resultats');a=ap.parse_args();a.out.mkdir(exist_ok=True)
 st=loadstable(a.stable)
 data=pd.read_parquet(a.source,columns=['campagne','experience','robot','t_s','position_x_m','position_y_m','position_z_m'])
 summaries=[]; sample=[]; conditioning=[]
 for key,g in data.groupby(['campagne','experience','robot']):
  g=g.sort_values('t_s');p,scale=st.integer_positions(g[['position_x_m','position_y_m','position_z_m']].to_numpy());dt=round(float(np.median(np.diff(g.t_s))),10)
  x=analyze(p,scale,dt,st);valid=x[x.valid]
  summ=dict(campagne=str(key[0]),experience=key[1],robot=key[2],dt_s=dt,total=len(x),valid=len(valid))
  for col in ['absolute_residual','relative_residual','memory_residual','reversal_reconstruction_error_W_nat','actual_reversal_difference_W_nat']:
   summ[col+'_max']=valid[col].max();summ[col+'_median']=valid[col].median()
  summ['different_gt_1e_6']=int((valid.actual_reversal_difference_W_nat>1e-6).sum())
  # Exact history preserved; all rows summarized, selected raw residuals incl worst each.
  sample.append(pd.concat([valid.iloc[::max(1,len(valid)//20)],valid.nlargest(5,'reversal_reconstruction_error_W_nat')]).drop_duplicates('index').assign(campagne=str(key[0]),experience=key[1],robot=key[2]))
  for level,sub in valid.groupby(pd.cut(valid.cancellation_scale,[-np.inf,1,1e3,1e6,1e9,1e12,np.inf],include_lowest=True),observed=True):
   conditioning.append(dict(campagne=str(key[0]),experience=key[1],robot=key[2],category=str(level),n=len(sub),max_error=float(sub.reversal_reconstruction_error_W_nat.max()),number_error_gt_1e_6=int((sub.reversal_reconstruction_error_W_nat>1e-6).sum()),max_error_bound=float(sub.b_error_bound_W_nat.max()),number_bound_violation_gt_1e_12=int((sub.reversal_reconstruction_error_W_nat-sub.b_error_bound_W_nat>1e-12).sum())))
  summaries.append(summ)
 print('robot rows done', len(summaries))
 cond=pd.DataFrame(conditioning);cond.to_csv(a.out/'conditioning_per_trajectory.csv',index=False);grouped=cond.groupby('category').agg(n=('n','sum'),max_error=('max_error','max'),number_error_gt_1e_6=('number_error_gt_1e_6','sum'),max_error_bound=('max_error_bound','max'),number_bound_violation_gt_1e_12=('number_bound_violation_gt_1e_12','sum')).reset_index();grouped.to_csv(a.out/'conditioning.csv',index=False)
 print(grouped.to_string(index=False))
 tab=pd.DataFrame(summaries);tab.to_csv(a.out/'reversal_campaigns_summary.csv',index=False);pd.concat(sample).to_csv(a.out/'reversal_campaigns_selected.csv',index=False)
 # Conservative oscillator, harmonic potential, exact analytic continuous solution (sampled positions).
 # Momentum reversal gives the same constant energy without heat production in an isolated ideal system.
 out=[]
 for dt in [.1,.05,.025,.0125]:
  t=np.arange(0.,10.+dt/2,dt)
  for omega in [.4,.8,1.3,2.3]:
   pos=np.column_stack([.7*np.cos(omega*t+.23),np.zeros_like(t),np.zeros_like(t)])
   velocity=-.7*omega*np.sin(omega*t+.23);E=6*(velocity**2+omega**2*(pos[:,0]**2))
   assert np.max(abs(E-E[0]))<1e-12
   p,scale=st.integer_positions(pos.astype(str));x=analyze(p,scale,dt,st);v=x[x.valid]
   out.append(dict(dt=dt,omega=omega,energy_J=E[0],energy_error_J=max(abs(E-E[0])),entropy_production_J_per_K=0,total_valid=len(v),reversal_difference_max_W_nat=v.actual_reversal_difference_W_nat.max(),reconstruct_error_max_W_nat=v.reversal_reconstruction_error_W_nat.max(),raw=v.to_dict('records')))
 for i,row in enumerate(out):
  pd.DataFrame(row.pop('raw')).to_csv(a.out/f'oscillator_{i:02d}.csv',index=False)
 pd.DataFrame(out).to_csv(a.out/'oscillator_summary.csv',index=False)
 summary=dict(source_sha256=hashlib.sha256(a.source.read_bytes()).hexdigest(),stable_sha256=hashlib.sha256(a.stable.read_bytes()).hexdigest(),trajectory_count=len(tab),total_pairs=int(tab.total.sum()),valid_pairs=int(tab.valid.sum()),different_1e_6=int(tab.different_gt_1e_6.sum()),max_abs_boundary_residual_m2=float(tab.absolute_residual_max.max()),max_rel_boundary_residual=float(tab.relative_residual_max.max()),max_memory_residual=float(tab.memory_residual_max.max()),max_b_reconstruction_error_W_nat=float(tab.reversal_reconstruction_error_W_nat_max.max()),max_actual_reversal_difference_W_nat=float(tab.actual_reversal_difference_W_nat_max.max()),ideal_oscillator_cases=len(out),oscillator_max_difference_W_nat=max(x['reversal_difference_max_W_nat'] for x in out),oscillator_max_reconstruct_error_W_nat=max(x['reconstruct_error_max_W_nat'] for x in out))
 print(json.dumps(summary,indent=2));(a.out/'manifest.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':main()
