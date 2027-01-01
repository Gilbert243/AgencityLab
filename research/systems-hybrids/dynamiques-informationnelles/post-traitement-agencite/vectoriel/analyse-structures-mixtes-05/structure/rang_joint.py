"""Joint Jacobian from constructive coordinates to independently integrated observables."""
from pathlib import Path
import argparse,numpy as np,pandas as pd,json
from region_ouverte import load,STABLE,design,HERE
def get(st,z,h):
    l,c=z[:2];t=z[2:]
    r=design(st,l,c,h,t)
    return np.array([r['beta_re_reached'],r['beta_im_reached'],r['K_reached_J'],r['current_reached_A'],r['voltage_reached_V'],r['Pj_reached_W'],r['temperature_reached_K'],r['Qdot_reached_W']])
def main(a):
    st=load(a.stable);base=np.array([.30,5.55,8.,1.8,11.,2.,305.,1.])
    # Coordinates scaled by nonzero baseline only to compare numerical conditioning.
    xs=np.array([.30,5.55,8.,1.8,11.,2.,305.,1.]);ys=np.array([1.,1.,8.,1.8,11.,2.,305.,1.])
    names=['Re_beta','Im_beta','K','courant','tension','P_J','temperature','Qdot']
    rows=[];raw=[]
    for h in [.1,.025]:
        for eps in [1e-4,1e-5]:
            J=np.empty((8,8))
            for k in range(8):
                d=np.zeros(8);d[k]=xs[k]*eps
                J[:,k]=(get(st,base+d,h)-get(st,base-d,h))/(2*eps*ys)
            sv=np.linalg.svd(J,compute_uv=False)
            rank=int(np.sum(sv>1e-6));assert rank==8
            l,j=np.linalg.slogdet(J)
            rows.append(dict(h=h,epsilon=eps,rank=rank,smallest_singular=float(sv[-1]),largest_singular=float(sv[0]),det=float(l*np.exp(j)),condition=float(sv[0]/sv[-1])))
            for i,y in enumerate(names):
                for k,x in enumerate(['amplitude','decalage','K_cible','I_cible','tension_cible','P_J_cible','T_cible','Qdot_cible']):
                    raw.append(dict(h=h,eps=eps,output=y,coordinate=x,derivative=J[i,k]))
    pd.DataFrame(rows).to_csv(a.out/'rang_joint.csv',index=False);pd.DataFrame(raw).to_csv(a.out/'jacobien_joint.csv',index=False);print(pd.DataFrame(rows).to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,default=STABLE);p.add_argument('--out',type=Path,default=HERE/'resultats');main(p.parse_args())
