"""Mixed feasible-set relation from the archived position-based vector CRM.
The classical Gram constraint is not a new physical law. No theory modification.
"""
from pathlib import Path
import argparse,importlib.util,hashlib,json
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('stable',HERE.parent/'stabilisation'/'calcul_stable.py');st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
LD=np.longdouble; e=np.exp(LD(1)); PC=LD(6); SQ=np.sqrt(LD(2)); EPS=LD('1e-12')
KEY=['campagne','experience','robot']

def corr_old(p,q,n,N):
 # Same flattened Hilbert metric used by the vector CRM. Three genuinely nonconstant centered blocks needed.
 x=p[n:]; y=p[:-n]; z=q[:-n]
 xx=np.sum(x*x,axis=(1,2));yy=np.sum(y*y,axis=(1,2));zz=np.sum(z*z,axis=(1,2));yz=np.sum(y*z,axis=(1,2))
 den=np.sqrt(yy)*np.sqrt(zz); r=np.divide(yz,den,out=np.zeros_like(den),where=den>0)
 rho=np.full(N,np.nan,dtype=LD);rho[2*n-1:]=np.clip(r,-1,1)
 ok=np.zeros(N,bool);ok[2*n-1:]=(xx>0)&(yy>0)&(zz>0)
 return rho,ok

def interval(j,cap):
 lo=np.maximum(0,e*np.expm1(j));hi=e*np.expm1(j)+cap*np.exp(j)
 return lo,hi

def run(source,out):
 out.mkdir(parents=True,exist_ok=True)
 data=pd.read_parquet(source);data.campagne=data.campagne.astype(str).str.zfill(3); summary=[];raw=[];verify=[];histtotal=0
 for key,g in data.groupby(KEY,sort=True):
  g=g.sort_values('t_s').reset_index(drop=True);N=len(g); t=g.t_s.to_numpy();dt=round(float(np.median(np.diff(t))),10);n=round(st.W/dt)
  I,scale=st.integer_positions(g[['position_x_m','position_y_m','position_z_m']].to_numpy());p=st.pipeline(I,scale,dt)
  old_b=g.b_re_W_nat.to_numpy()+1j*g.b_im_W_nat.to_numpy();max_b=float(np.max(abs(np.asarray(p['b'],complex)-old_b)));assert max_b<1e-11,(key,max_b)
  rho,ok=corr_old(st.centered(p['I'],n),st.centered(p['xn'],n),n,N);hist=p['history']; hist[0]=False;hist[-1]=False;histtotal+=int(hist.sum());mask=hist&ok&(p['S']>0)
  # Physical discrete kinetic state and resultant kinetic-power identity using exact interval differences.
  dx=np.diff(p['I'],axis=0).astype(LD)/(LD(str(dt))*LD(str(scale)));plus,minus=dx[1:],dx[:-1];m=LD(str(g.mass_kg.iloc[0]));v=(plus+minus)/2
  K=np.full(N,np.nan,dtype=LD);P=K.copy();K[1:-1]=m*np.sum(v*v,axis=1)/2;P[1:-1]=m*(np.sum(plus*plus,axis=1)-np.sum(minus*minus,axis=1))/(2*LD(str(dt)))
  D=np.sqrt(2*st.TAU**2*K/(m*st.AREF**2)+(st.TAU**3*P/(m*st.AREF**2))**2)
  derr=float(np.max(abs(D[hist]-p['D'][hist])));assert derr<1e-10
  ix=np.flatnonzero(mask);q=rho[ix];th=p['Theta'][ix];u=np.cos(th)+1j*np.sin(th);beta=p['beta'][ix];j=np.real(beta*np.conj(u)); imagerr=float(np.max(abs(np.imag(beta*np.conj(u))),initial=0));assert imagerr<1e-12
  # Algebraic inverse, stable expression; uses only physical D and final beta/theta.
  d=D[ix];s=d+(e+d)*np.expm1(-j);s_err=float(np.max(abs(s-p['S'][ix]),initial=0));assert s_err<1e-10
  c=np.cos(th);si=np.sin(th);twosin=2*c*si
  # Necessary mixed relation: square cap and determinant of 3-vector Gram (recent r, previous r, previous derivative).
  square=1/np.maximum(abs(c),abs(si));det=1-q*q-s*s*(1-q*twosin)
  cap_num=1-q*q;cap_den=1-q*twosin
  # At degenerate rank use conservative square bound; determinant still checked, no theory threshold or hidden violation.
  regular=(cap_num>EPS)&(cap_den>EPS);ell=np.where(regular,np.sqrt(np.divide(np.maximum(0,cap_num),cap_den,out=np.zeros_like(cap_num),where=regular)),square)
  cap=np.minimum(ell,square);assert np.min(det,initial=0)>-1e-10
  lo,hi=interval(j,cap);lo2,hi2=interval(j,square);lo0,hi0=interval(j,np.full(len(ix),SQ,dtype=LD));assert np.min(hi-d,initial=0)>-1e-9 and np.min(d-lo,initial=0)>-1e-9
  # |b| alone: both contrast signs possible, retaining only intervals with nonnegative upper endpoint.
  a=abs(beta);lp,hp=interval(a,np.full(len(ix),SQ,dtype=LD));ln,hn=interval(-a,np.full(len(ix),SQ,dtype=LD));validneg=hn>=0
  # Envelope span of the union, not falsely declaring entire gap feasible.
  unsigned_lo=np.where(validneg,np.minimum(lp,ln),lp);unsigned_hi=np.where(validneg,np.maximum(hp,hn),hp)
  # Inverse bound for a purely classical correlation from the mixed final pair and kinetic state.
  aa=s*c; bb=s*si;rad=(1-aa*aa)*(1-bb*bb);assert np.min(rad,initial=0)>-1e-10
  root=np.sqrt(np.maximum(0,rad));center=aa*bb;rho_lo=np.maximum(-1,center-root);rho_hi=np.minimum(1,center+root)
  assert np.min(q-rho_lo,initial=0)>-1e-9 and np.min(rho_hi-q,initial=0)>-1e-9
  # Physically measurable unknown resultant-power magnitude, if K is known and delta-derived state used.
  kterm=2*st.TAU**2*K[ix]/(m*st.AREF**2);factor=m*st.AREF**2/st.TAU**3
  Plo=factor*np.sqrt(np.maximum(0,lo*lo-kterm));Phi=factor*np.sqrt(np.maximum(0,hi*hi-kterm));P0=factor*np.sqrt(np.maximum(0,hi0*hi0-kterm));pmag=abs(P[ix])
  # Squared normalized bound avoids ill-conditioned square roots at zero power.
  pu=(pmag/factor)**2;lo_sq=np.maximum(0,lo*lo-kterm);hi_sq=np.maximum(0,hi*hi-kterm)
  pow_sq_err=float(max(0,np.max(lo_sq-pu,initial=0),np.max(pu-hi_sq,initial=0)));assert pow_sq_err<1e-9,(key,pow_sq_err)
  pow_W_err=float(max(0,np.max(Plo-pmag,initial=0),np.max(pmag-Phi,initial=0)))
  # Wrong substitution arg(b) for structural theta would flip sign on J<0, compare its asserted interval.
  badj=abs(beta);badlo,badhi=interval(badj,cap);wrong=(d<badlo-LD('1e-10'))|(d>badhi+LD('1e-10'))
  # Avoid division by zero in diagnostics, preserve exact degeneracies in raw data.
  width=hi-lo;w0=hi0-lo0;w2=hi2-lo2;wu=unsigned_hi-unsigned_lo
  frame=pd.DataFrame(dict(campagne=key[0],experience=key[1],robot=key[2],t_s=t[ix],Kc_J=np.asarray(K[ix],float),P_delta_W=np.asarray(P[ix],float),beta_re=np.asarray(beta.real,float),beta_im=np.asarray(beta.imag,float),theta=np.asarray(th,float),b_abs_W=np.asarray(abs(beta)*PC,float),signed_contrast=np.asarray(j,float),rho_classic=np.asarray(q,float),D_physics=np.asarray(d,float),D_lower=np.asarray(lo,float),D_upper=np.asarray(hi,float),D_width_without_rho=np.asarray(w2,float),D_width_signed_only=np.asarray(w0,float),D_envelope_abs_only=np.asarray(wu,float),rho_lower=np.asarray(rho_lo,float),rho_upper=np.asarray(rho_hi,float),P_abs_lower_W=np.asarray(Plo,float),P_abs_upper_W=np.asarray(Phi,float),P_upper_without_rho_W=np.asarray(P0,float),regular=regular,determinant=np.asarray(det,float),wrong_arg_interval_miss=wrong,negative_contrast=j<0))
  raw.append(frame)
  v=dict(zip(KEY,key));v.update(N=N,history=int(hist.sum()),eligible=len(ix),rank_diagnostic_exclusions=int((~regular).sum()),max_b_replay_error=max_b,max_D_identity_error=derr,max_s_inverse_error=s_err,max_beta_phase_imag_error=imagerr,det_min=float(det.min(initial=0)),max_D_interval_violation=float(max(0,np.max(lo-d,initial=0),np.max(d-hi,initial=0))),max_rho_interval_violation=float(max(0,np.max(rho_lo-q,initial=0),np.max(q-rho_hi,initial=0))),negative=int((j<0).sum()),wrong_arg_miss=int(wrong.sum()),max_power_square_violation=pow_sq_err,max_power_interval_roundoff_W=pow_W_err);verify.append(v)
  print(*key,len(ix),flush=True)
 df=pd.concat(raw,ignore_index=True); vv=pd.DataFrame(verify);vv.to_csv(out/'verification_trajectoires.csv',index=False)
 # One raw dataset per block of ten trajectories, to keep binary transfers and reproduction manageable.
 for campaign,g in df.groupby('campagne'):
  unique=g[KEY].drop_duplicates().reset_index(drop=True)
  for i in range(0,len(unique),10):g.merge(unique.iloc[i:i+10],on=KEY,validate='many_to_one').to_parquet(out/f'contraintes_{campaign}_{i//10:02d}.parquet',index=False,compression='zstd')
 for name,h in [('all',df),('regular',df[df.regular]),('negative',df[df.negative_contrast])]+[(c,df[df.campagne==c]) for c in ['001','002']]:
  w=h.D_upper-h.D_lower;rhow=h.rho_upper-h.rho_lower;unsigned=h.D_envelope_abs_only
  valid=h.D_width_signed_only>1e-12;valid2=h.D_width_without_rho>1e-12
  summary.append(dict(subset=name,n=len(h),D_width_med=float(w.median()),signed_only_width_med=float(h.D_width_signed_only.median()),theta_only_width_med=float(h.D_width_without_rho.median()),abs_only_envelope_med=float(unsigned.median()),median_absolute_width_reduction_vs_sign=float((h.D_width_signed_only-w).median()),median_fraction_reduction_vs_sign=float(1-(w[valid]/h.D_width_signed_only[valid]).median()),median_fraction_reduction_rho_vs_theta=float(1-(w[valid2]/h.D_width_without_rho[valid2]).median()),rho_inverse_width_med=float(rhow.median()),rho_inverse_width_lt_half=int((rhow<.5).sum()),P_upper_mean=float(h.P_abs_upper_W.mean()),P_upper_without_rho_mean=float(h.P_upper_without_rho_W.mean()),wrong_arg_miss=int(h.wrong_arg_interval_miss.sum()),negative=int(h.negative_contrast.sum())))
 sm=pd.DataFrame(summary);sm.to_csv(out/'synthese.csv',index=False)
 # Explicit forbidden abstract Gram example, compatible with prior magnitude bound but not mixed constraint.
 s=LD(1);theta=np.pi/4;j=LD('.2');r=LD('-.8');d=(e+s)*np.exp(j)-e;det=1-r*r-s*s*(1-r*np.sin(2*theta));ex={'beta_re':float(j*np.cos(theta)),'beta_im':float(j*np.sin(theta)),'theta':float(theta),'D':float(d),'rho':float(r),'Gram_determinant':float(det),'square_admissible':True,'mixed_admissible':False,'interpretation':'abstract algebraically forbidden triple; not asserted to be a physically realizable trajectory'};assert det<0;(out/'contre_exemple_abstrait.json').write_text(json.dumps(ex,indent=2))
 fig,axs=plt.subplots(1,2,figsize=(12,5));h=df[df.regular].sample(min(15000,int(df.regular.sum())),random_state=21);axs[0].scatter(h.D_width_signed_only,h.D_upper-h.D_lower,s=3,alpha=.2);lim=max(h.D_width_signed_only.max(),(h.D_upper-h.D_lower).max());axs[0].plot([0,lim],[0,lim],'k--',label='aucun resserrement');axs[0].set(xlabel='Largeur D : contraste signé seul',ylabel='Largeur D : phase et corrélation classique',title='Contrainte mixte sur la cinétique et puissance');axs[0].legend();axs[1].hist(df.rho_upper-df.rho_lower,bins=35,color='#3c7c8e');axs[1].set(xlabel='Largeur de l’intervalle admissible de corrélation',ylabel='Nombre de points',title='Information classique contrainte par b + physique');fig.tight_layout();fig.savefig(out/'01_contrainte_mixte.png',dpi=150);plt.close(fig)
 meta={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'stable_source_sha256':hashlib.sha256(Path(sp.origin).read_bytes()).hexdigest(),'observations':len(data),'history_interior':histtotal,'nondegenerate_with_direction':len(df),'rank_regular':int(df.regular.sum()),'b_replay_max':float(vv.max_b_replay_error.max()),'physical_D_max_error':float(vv.max_D_identity_error.max()),'S_inverse_max_error':float(vv.max_s_inverse_error.max()),'determinant_min':float(vv.det_min.min()),'max_D_interval_violation':float(vv.max_D_interval_violation.max()),'max_rho_interval_violation':float(vv.max_rho_interval_violation.max()),'max_power_square_violation':float(vv.max_power_square_violation.max()),'max_power_interval_roundoff_W':float(vv.max_power_interval_roundoff_W.max()),'parameters':{'Pc_W':6,'tau_s':1,'w_s':2.5,'Aref_m':1},'rank_tol_diagnostic_only':float(EPS),'conditions':'all three nonzero centered vectors, S>0; no sufficiency claim for trajectories'};(out/'manifest_contraintes.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2));print(sm.to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();run(a.source,a.out)
