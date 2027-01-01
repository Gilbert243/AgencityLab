"""Independent thought experiment: reversible Hamiltonian trajectories versus observed arrow.

Uses unchanged vector CRM implementation, finite-difference window, exact integer decimal inputs.
No observational data is fitted; the synthetic trajectory is a solution of Newton's equation.
"""
from pathlib import Path
import argparse, importlib.util, numpy as np, json, pandas as pd
from numpy.lib.stride_tricks import sliding_window_view
LD=np.longdouble
ROOT=Path(__file__).resolve().parents[2]
DEFAULT=ROOT/'agencity-mixed/repo/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py'
def load_stable(p):
    s=importlib.util.spec_from_file_location('stable',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def check_boundary(st,I,scale,dt,forward,reverse,raw=False):
    # k with outside sample on both sides, central derivatives only.
    n=round(st.W/dt);N=len(I);k=np.arange(2*n,N-1)
    z=I-I[0]
    ii=np.arange(n)
    indices_x=k[:,None]-n+1+ii[None,:];indices_y=indices_x-n
    X=z[indices_x].astype(LD);Y=z[indices_y].astype(LD)
    mx=X.mean(1);my=Y.mean(1);X-=mx[:,None,:];Y-=my[:,None,:]
    scale=LD(str(scale));X/=scale;Y/=scale
    h=LD(str(dt))
    # D centered on original index; means removed because X,Y centered.
    vx=(z[indices_x+1]-z[indices_x-1]).astype(LD)/(2*scale*h)
    vy=(z[indices_y+1]-z[indices_y-1]).astype(LD)/(2*scale*h)
    vx-=vx.mean(1)[:,None,:];vy-=vy.mean(1)[:,None,:]
    sig=lambda x:np.sqrt(np.mean(np.sum(x*x,axis=2),axis=1))
    sx,sy,svx,svy=map(sig,(X,Y,vx,vy))
    # Reconstruct S only via final beta/theta and the physical kinetic state.
    def inverse(idx,p):
        ipos=p['I'];vminus=(ipos[idx]-ipos[idx-1]).astype(LD)/(scale*h);vplus=(ipos[idx+1]-ipos[idx]).astype(LD)/(scale*h)
        mass=LD(str(st.MU));tau=LD(str(st.TAU));aref=LD(str(st.AREF))
        kc=mass/2*np.sum(((vminus+vplus)/2)**2,axis=1)
        power=mass/(2*h)*np.sum(vplus*vplus-vminus*vminus,axis=1)
        d=np.sqrt(2*tau**2*kc/(mass*aref**2)+(tau**3*power/(mass*aref**2))**2)
        assert np.max(abs(d-p['D'][idx]))<1e-10
        beta=p['beta'][idx];th=p['Theta'][idx]
        j=np.real(beta*np.exp(-1j*th.astype(np.clongdouble)))
        return d+(np.exp(LD(1))+d)*np.expm1(-j)
    ki=N-k+2*n-2
    SF=inverse(k,forward);SR=inverse(ki,reverse)
    angleF=forward['Theta'][k];angleR=reverse['Theta'][ki]
    OF=SF*np.sin(angleF);OR=SR*np.sin(angleR)
    ends=lambda idx,mu:(z[idx].astype(LD)-mu)/scale
    Xminus=ends(indices_x[:,0]-1,mx);Yminus=ends(indices_y[:,0]-1,my)
    Xplus=ends(indices_x[:,-1]+1,mx);Yplus=ends(indices_y[:,-1]+1,my)
    dot=lambda x,y:np.sum(x*y,axis=1)
    B=(dot(X[:,-1],Yplus)+dot(Xplus,Y[:,-1])-dot(X[:,0],Yminus)-dot(Xminus,Y[:,0]))/(2*h*n)
    Cxy=np.mean(np.sum(X*Y,axis=2),axis=1)
    # We exclude directionless S=0 because beta=0 convention then cannot invert.
    ok=(sx>0)&(sy>0)&(svx>0)&(svy>0)&(forward['S'][k]>0)&(reverse['S'][ki]>0)
    lhs=OF*sx*svy-OR*sy*svx
    err=abs(lhs[ok]-B[ok]);scale_err=np.maximum(1,abs(B[ok]))
    # Additional version directly with final orientation, if Cxy nonzero and cos nonzero.
    ok2=ok&(np.abs(Cxy)>LD('1e-8'))&(abs(np.cos(angleF))>LD('1e-6'))&(abs(np.cos(angleR))>LD('1e-6'))
    lhs2=Cxy[ok2]*(svy[ok2]/sy[ok2]*np.tan(angleF[ok2])-svx[ok2]/sx[ok2]*np.tan(angleR[ok2]))
    err2=abs(lhs2-B[ok2])
    m={'rows':int(ok.sum()),'angle_only_rows':int(ok2.sum()),
       'max_error':float(err.max(initial=0)),'max_relative_scale_error':float((err/scale_err).max(initial=0)),
       'max_angle_only_error':float(err2.max(initial=0)),'max_abs_B':float(abs(B[ok]).max(initial=0))}
    if raw:return m,pd.DataFrame(dict(k=k[ok],forward_t_s=k[ok]*dt,reverse_t_s=ki[ok]*dt,OF=OF[ok].astype(float),OR=OR[ok].astype(float),lhs_m2_s=lhs[ok].astype(float),boundary_m2_s=B[ok].astype(float),absolute_error=err.astype(float)))
    return m

def run(st,out):
    out.mkdir(exist_ok=True,parents=True)
    rows=[];raw=[];boundary=[]
    E=12.;m=12.
    for dt in [.1,.05,.025,.0125]:
        for period in [2.5,4.,5.,10.]:
            om=2*np.pi/period
            length=int(round((4*period+12)/dt))+1
            t=np.arange(length)*dt
            i=np.flatnonzero((t>=6+period)&(t<6+2*period-1e-9))
            for r in [0.,.1,.3,.6,1.]:
                amp=np.sqrt(2*E/(m*om**2*(1+r*r)))
                p=np.column_stack([amp*np.cos(om*t),r*amp*np.sin(om*t),t*0])
                v=np.column_stack([-amp*om*np.sin(om*t),r*amp*om*np.cos(om*t),t*0])
                force=-m*om**2*p
                K=m*np.sum(v*v,axis=1)/2;U=m*om**2*np.sum(p*p,axis=1)/2
                P=(force*v).sum(1)
                assert len(i)==int(round(period/dt))
                assert np.max(abs(K+U-E))<1e-12
                I,sc=st.integer_positions(np.char.mod('%.14f',p))
                f=st.pipeline(I,sc,dt);rr=st.pipeline(I[::-1],sc,dt);j=len(t)-1-i
                ff=f['b'][i];rev=rr['b'][j];bd=check_boundary(st,I,sc,dt,f,rr)
                delta_mod=abs(ff)-abs(rev);delta_vec=abs(ff-rev)
                # Circular path maps time reversal to orthogonal reflection; magnitude
                # and phase-agnostic discrepancy are invariant under that transformation.
                row=dict(dt_s=dt,period_s=period,axis_ratio=r,energy_J=E,energy_error_J=float(np.max(abs(K+U-E))),net_work_cycle_J=float(np.sum(P[i])*dt),entropy_production_J_K=0.,
                         n=int(len(i)),A_module_rms_W_nat=float(np.sqrt(np.mean(delta_mod**2))),A_module_max_W_nat=float(abs(delta_mod).max()),A_complex_rms_W_nat=float(np.sqrt(np.mean(delta_vec**2))),b_mod_mean=float(abs(ff).mean()),mean_module_forward_minus_reverse=float(np.mean(delta_mod)),**bd)
                rows.append(row)
                if dt==.0125 and period==4.:
                    raw.append(pd.DataFrame(dict(t_s=t[i],axis_ratio=r,K_J=K[i],U_J=U[i],b_forward_re=np.asarray(ff.real,float),b_forward_im=np.asarray(ff.imag,float),b_reverse_re=np.asarray(rev.real,float),b_reverse_im=np.asarray(rev.imag,float),delta_module=np.asarray(delta_mod,float),theta_f=np.asarray(f['Theta'][i],float),theta_r=np.asarray(rr['Theta'][j],float))))
                    bd2,tmp=check_boundary(st,I,sc,dt,f,rr,raw=True);tmp['ratio']=r;boundary.append(tmp)
    z=pd.DataFrame(rows);z.to_csv(out/'stress_reversal.csv',index=False);pd.concat(raw).to_csv(out/'raw_reversal.csv',index=False);pd.concat(boundary).to_csv(out/'raw_boundary.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    return z

def check_archived(st,out,source):
    p=pd.read_parquet(source,columns=['campagne','experience','robot','t_s','position_x_m','position_y_m','position_z_m'])
    rows=[]
    for key,g in p.groupby(['campagne','experience','robot']):
        g=g.sort_values('t_s');dt=round(float(np.median(np.diff(g.t_s))),10)
        I,sc=st.integer_positions(g[['position_x_m','position_y_m','position_z_m']].to_numpy());f=st.pipeline(I,sc,dt);rev=st.pipeline(I[::-1],sc,dt)
        # Direct batch verification of paired boundary balance.
        v=check_boundary(st,I,sc,dt,f,rev)
        rows.append(dict(campagne=key[0],experience=key[1],robot=key[2],**v))
    z=pd.DataFrame(rows);z.to_csv(out/'archived_boundary_by_trajectory.csv',index=False);return z

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,default=DEFAULT);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats');p.add_argument('--source',type=Path)
    a=p.parse_args();s=load_stable(a.stable);r=run(s,a.out)
    totals={'synthetic_settings':len(r),'synthetic_boundary_rows':int(r.rows.sum()),'energy_error_max_J':float(r.energy_error_J.max()),'max_cycle_net_work_J':float(abs(r.net_work_cycle_J).max()),'synthetic_boundary_abs_error_max':float(r.max_error.max()),'synthetic_angle_only_abs_error_max':float(r.max_angle_only_error.max()),'circle_A_max':float(r[r.axis_ratio==1].A_module_rms_W_nat.max())}
    if a.source:
        v=check_archived(s,a.out,a.source);totals.update(archived_trajectories=len(v),archived_boundary_rows=int(v.rows.sum()),archived_angle_only_rows=int(v.angle_only_rows.sum()),archived_boundary_abs_error_max=float(v.max_error.max()),archived_relative_scale_error_max=float(v.max_relative_scale_error.max()),archived_angle_only_abs_error_max=float(v.max_angle_only_error.max()))
    (a.out/'manifest.json').write_text(json.dumps(totals,indent=2)+'\n')
    print(r[(r.dt_s==.0125)&(r.period_s==4.)].to_string(index=False));print(json.dumps(totals,indent=2))
