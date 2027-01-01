import numpy as np, pandas as pd, json, hashlib, sys
from pathlib import Path
p=Path(sys.argv[1])
cols=['campagne','experience','robot','mass_kg','crm_history_complete','orientation_defined','derivative_centered','D','S','J','Theta','M','O','X_star_x','X_star_y','X_star_z','A_star_x','A_star_y','A_star_z','b_re_W_nat','b_im_W_nat','b_abs_W_nat','kinetic_translation_J','velocity_m_s']
d=pd.read_parquet(p,columns=cols)
e=np.e;pc=6.; tol=1e-10
z=(d.b_re_W_nat.to_numpy()+1j*d.b_im_W_nat.to_numpy())/pc
J=d.J.to_numpy(); S=d.S.to_numpy(); D=d.D.to_numpy(); theta=d.Theta.to_numpy()
valid=(d.crm_history_complete & d.orientation_defined & d.derivative_centered).to_numpy()
z=z[valid];J=J[valid];S=S[valid];D=D[valid];theta=theta[valid]
r=abs(z); ang=np.angle(z); L=1/np.maximum(abs(np.cos(ang)),abs(np.sin(ang)))
nonzero=r>tol
Ltheta=1/np.maximum(abs(np.cos(theta)),abs(np.sin(theta)))
Jhat=np.real(z*np.exp(-1j*theta))
Dhat=(e+S)*np.exp(Jhat)-e
Splus=(e+D)*np.exp(-r)-e; Sminus=(e+D)*np.exp(r)-e
pos=(Splus>tol)&(Splus<=L+tol); neg=(Sminus>tol)&(Sminus<=L+tol)
sign_unique=nonzero&(pos^neg); sign_amb=nonzero&pos&neg
X=d.loc[valid,['X_star_x','X_star_y','X_star_z']].values;A=d.loc[valid,['A_star_x','A_star_y','A_star_z']].values;m=d.mass_kg[valid].values
Kc=m*np.sum(X*X,axis=1)/2; P=m*np.sum(X*A,axis=1)
D2=2*Kc/m+(P/m)**2
pwr=d.b_abs_W_nat.to_numpy()
G=6.67430e-11;c=299792458.;hbar=6.62607015e-34/(2*np.pi)
mu=G*12**2/(hbar*c)
pi=G*pwr/c**5
factor=hbar*pwr/(12**2*c**4)
res={'file_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':len(d),'qualified':int(valid.sum()),'mass_values':d.mass_kg.unique().tolist(),'nonzero':int(nonzero.sum()),'negative_J':int((J<0).sum()),'positive_J':int((J>0).sum()),'J_projected_max_error':float(np.max(abs(Jhat-J))),'D_reconstructed_max_error':float(np.max(abs(Dhat-D))),'D2_mechanical_relative_error':float(np.max(abs(D2-D**2)/(1+D**2))),'phase_bound_violation_max':float(np.max(np.maximum(S-Ltheta,0))),'nonzero_negative_sign_excluded_by_magnitude':int(np.sum(nonzero&(r>np.log1p(L/e)+tol))),'both_signs_algebraically_possible_given_D_b':int(sign_amb.sum()),'one_sign_possible_given_D_b':int(sign_unique.sum()),'neither_sign_given_D_b':int((nonzero&~(pos|neg)).sum()),'b_abs_min':float(pwr.min()),'b_abs_max':float(pwr.max()),'b_abs_std':float(pwr.std()),'G_m2_hbar_c':mu,'G_b_c5_abs_range':[float(pi.min()),float(pi.max())],'factor_product_abs_error':float(np.max(abs(pi-mu*factor)))}
bad=nonzero&~(pos|neg)
res['singular_practical_tolerance']=tol
res['S_below_tolerance']=int((S<=tol).sum())
res['unclassified_all_S_below_tolerance']=bool(np.all(S[bad]<=tol))
res['S_below_tolerance_range']=[float(S[bad].min()),float(S[bad].max())]
res['b_abs_S_below_tolerance_range_W_nat']=[float(pc*r[bad].min()),float(pc*r[bad].max())]
res['tangential_condition_abs_J_over_S_max']=float(np.max(abs(J)/S))
res['tangential_condition_abs_J_over_S_median']=float(np.median(abs(J)/S))
res['singular_rows_by_campaign_robot']={str(k):int(v) for k,v in d.loc[valid].iloc[np.flatnonzero(bad)].groupby(['campagne','robot']).size().items()}
res['false_unique_sign_on_nonsingular']=int(np.sum(sign_unique&((J>0)!=pos)))
print(json.dumps(res,indent=2))
