"""Campagne physique 003 : robot sur rail, trois substrats effectifs.
Aucune grandeur d'agencité dans ce programme. SI. Python 3.10+, NumPy, Matplotlib.
"""
import argparse,csv,gzip,hashlib,json,math,platform,io,sys
from dataclasses import asdict,replace
from pathlib import Path
import numpy as np
if (Path(__file__).resolve().parent.parent / "banc_hybride.py").is_file():
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from banc_hybride import Material,allocate,clip

DURATION=420.
CONTROL=.1
PROGRAMS=('open','balanced','mechanical_first','thermal_first','electrical_first','balanced_gain')
# Le dernier programme change uniquement un gain thermique de 10 %.
CP=900.                 # modèle de corps équivalent en aluminium, J/(kg K)
DENSITY=2700.           # kg/m3, constant par hypothèse
MOLAR_MASS=.0269815385  # kg/mol ; matériau thermique équivalent
COAX_A=.001; COAX_B=.004; PROBE_R=.002
MU0=4*math.pi*1e-7      # approximation SI dans ce modèle de ligne
TREF=293.15
PHASES=[(0,30,'repos'),(30,90,'mouvement'),(90,150,'thermique'),
        (150,210,'electrique'),(210,270,'perturbations_separees'),
        (270,330,'couplage'),(330,420,'recuperation')]

def pulse(t,a,b,ramp=3.):
    d=min(t-a,b-t,ramp)/ramp
    return 0. if d<=0 else .5*(1-math.cos(math.pi*d))

def environment(t):
    # Consignes communes ; aucune adaptation du monde aux programmes.
    xref=1.2*pulse(t,30,57,5)-.8*pulse(t,60,90,5)+1.0*pulse(t,270,307,5)-.6*pulse(t,310,330,4)
    tref=303.15+1.5*pulse(t,90,150,8)+1.0*pulse(t,270,330,5)
    vref=6.+.6*pulse(t,150,190,5)+.4*pulse(t,270,330,5)
    # impulsions extérieures signées ; charge résistive de service
    fext=-7.*pulse(t,210,230)+5.*pulse(t,260,270)-12.*pulse(t,278,312)
    qext=-12.*pulse(t,230,250)+6.*pulse(t,255,265)-20.*pulse(t,275,317)
    gload=.18*pulse(t,186,210)+.22*pulse(t,250,270)+.30*pulse(t,273,320)+.08*pulse(t,335,350)
    return xref,tref,vref,fext,qext,gload

def controller(y,env,program,m):
    x,v,i,T,V=y[:5]; xr,tr,vr,*_=env
    gain=m.kt_W_K*(1.1 if program=='balanced_gain' else 1.)
    if program=='open':
        return (0.,m.base_heat,0.,0.,0.,gain,'fixed')
    R=m.motor_R*(1+m.alpha_R*(T-m.ambient_K))
    force_req=m.kp_N_m*(xr-x)-m.kd_N_s_m*v
    iref=clip(force_req/(2*m.motor_k/m.radius),-m.motor_target_max_A,m.motor_target_max_A)
    u=clip(m.motor_k*v/m.radius+R*iref,-m.bus_V,m.bus_V)
    h=clip(m.thermal_G*(tr-m.ambient_K)+gain*(tr-T),0,m.heater_max_W)
    ic=max(0.,min(m.cap_max_A,m.kv_A_V*(vr-V)))
    return (u,h,ic,force_req,iref,gain,'balanced' if program=='balanced_gain' else program)

def rhs(y,env,cmd,m,details=False):
    x,v,i,T,V=y[:5]; xr,tr,vr,fext,qext,gload=env
    u_req,h_req,ic_req,force_req,iref,gain,rule=cmd
    # Cap current request held over command period; physical voltage limit enforced continuously.
    ic_req=max(0.,min(ic_req,(m.bus_V-V)/m.cap_R))
    R=m.motor_R*(1+m.alpha_R*(T-m.ambient_K)); emf=m.motor_k*v/m.radius
    pm_req=2*u_req*i; pc_req=(V+m.cap_R*ic_req)*ic_req
    demands=(max(0.,pm_req),h_req,pc_req)
    am,h,ac=allocate(demands,'open' if rule=='fixed' else rule,m.source_W)
    u=u_req*am/pm_req if pm_req>0 else u_req
    ic=2*ac/(V+math.sqrt(V*V+4*m.cap_R*ac)) if ac>0 else 0.
    pm=2*u*i; pc=(V+m.cap_R*ic)*ic
    draw=max(0.,pm)+h+pc; regen=max(0.,-pm)
    jm=2*R*i*i; jc=m.cap_R*ic*ic; F=2*m.motor_k*i/m.radius
    drag=m.drag*v*v; heat_out=m.thermal_G*(T-m.ambient_K)
    iload=gload*V; load=V*iload
    dv=(F+fext-m.drag*v)/m.mass; di=(u-R*i-emf)/m.motor_L
    dT=(jm+jc+h+qext-heat_out)/m.thermal_C; dV=(ic-iload)/m.cap_F
    # Energy integrals, plus individual branch energies and partial entropy production.
    conduction_entropy=heat_out*(1/m.ambient_K-1/T)
    joule_entropy=(jm+jc+h)/T
    dy=np.array([v,dv,di,dT,dV,draw,regen,fext*v,qext,heat_out,drag,load,
                 jm,jc,h,F*v,pm,pc,joule_entropy,conduction_entropy])
    if not details:return dy
    power_balance=(m.mass*v*dv+2*m.motor_L*i*di+m.thermal_C*dT+m.cap_F*V*dV
                   -(draw-regen+fext*v+qext-heat_out-drag-load))
    return dy,dict(R=R,emf=emf,u=u,ic=ic,iload=iload,pm=pm,pc=pc,draw=draw,regen=regen,
                   jm=jm,jc=jc,F=F,drag=drag,heat_out=heat_out,load=load,h=h,
                   demand=sum(demands),pm_req=pm_req,pc_req=pc_req,am=am,ac=ac,
                   power_balance=power_balance,joule_entropy=joule_entropy,
                   conduction_entropy=conduction_entropy)

def field(v,i):
    # Local TEM approximation in an ideal coaxial measurement segment.
    # e_r and e_phi are orthogonal local unit vectors; no full robot field is inferred.
    return v/(PROBE_R*math.log(COAX_B/COAX_A)),MU0*i/(2*math.pi*PROBE_R)

def record(t,y,env,cmd,m,program,iteration):
    dy,d=rhs(y,env,cmd,m,True)
    x,v,i,T,V=y[:5]; xr,tr,vr,fe,qe,gl=env
    u_req,h_req,ic_req,fr,ir,gain,rule=cmd
    Em,Bm=field(d['u'],i)
    Ec,Bc=field(V,d['iload'])
    Ecap=.5*m.cap_F*V*V; K=.5*m.mass*v*v; EL=m.motor_L*i*i
    U=m.thermal_C*(T-TREF)
    energy=K+EL+m.thermal_C*(T-m.target_K)+Ecap-.5*m.cap_F*m.cap_target_V**2
    net=y[5]-y[6]+y[7]+y[8]-y[9]-y[10]-y[11]
    thermal_mass=m.thermal_C/CP
    return dict(t_s=t,program=program,phase=next(name for a,b,name in PHASES if a<=t<b or t==DURATION and b==DURATION),
        command_iteration=iteration,allocation_rule=rule,
        q_x_m=x,q_y_m=0.,q_z_m=0.,dq_x_m_s=v,dq_y_m_s=0.,dq_z_m_s=0.,acceleration_m_s2=dy[1],
        mass_kg=m.m,effective_mass_kg=m.mass,p_kg_m_s=m.m*v,p_effective_kg_m_s=m.mass*v,
        wheel_angle_rad=x/m.radius,wheel_omega_rad_s=v/m.radius,
        kinetic_chassis_J=.5*m.m*v*v,kinetic_wheels_J=.5*(m.mass-m.m)*v*v,kinetic_total_J=K,
        force_motor_N=d['F'],force_external_N=fe,force_drag_N=-m.drag*v,force_net_N=m.mass*dy[1],
        power_mechanical_W=d['F']*v,power_external_mechanical_W=fe*v,power_drag_W=d['drag'],
        thermal_T_K=T,thermal_U_relative_J=U,thermal_volume_m3=thermal_mass/DENSITY,
        thermal_amount_mol=thermal_mass/MOLAR_MASS,thermal_equivalent_mass_kg=thermal_mass,
        thermal_entropy_relative_J_K=m.thermal_C*math.log(T/TREF),
        thermal_dU_dt_W=m.thermal_C*dy[3],thermal_dT_dt_K_s=dy[3],
        thermal_heat_external_W=qe,thermal_heat_out_W=d['heat_out'],
        thermal_entropy_generation_joule_heater_W_K=d['joule_entropy'],
        thermal_entropy_generation_conduction_W_K=d['conduction_entropy'],
        motor_I_A=i,motor_V_V=d['u'],motor_R_ohm=d['R'],motor_emf_V=d['emf'],
        motor_flux_linkage_Wb_turn=m.motor_L*i,motor_magnetic_energy_J=EL,motor_dI_dt_A_s=dy[2],
        motor_probe_E_radial_V_m=Em,motor_probe_B_azimuthal_T=Bm,
        cap_V_V=V,cap_Q_C=m.cap_F*V,cap_energy_J=Ecap,cap_current_charge_A=d['ic'],
        cap_current_load_A=d['iload'],cap_dQ_dt_A=m.cap_F*dy[4],cap_dV_dt_V_s=dy[4],
        load_probe_E_radial_V_m=Ec,load_probe_B_azimuthal_T=Bc,load_conductance_S=gl,
        power_motor_electric_W=d['pm'],power_motor_joule_W=d['jm'],
        power_cap_source_W=d['pc'],power_cap_joule_W=d['jc'],power_load_W=d['load'],power_heater_W=d['h'],
        power_source_draw_W=d['draw'],power_source_regen_W=d['regen'],power_source_demand_W=d['demand'],
        power_source_limit_W=m.source_W,power_saturated=int(d['demand']>m.source_W+1e-9),
        cmd_x_target_m=xr,cmd_T_target_K=tr,cmd_V_target_V=vr,
        cmd_force_request_N=fr,cmd_motor_current_target_A=ir,cmd_motor_voltage_request_V=u_req,
        cmd_heater_request_W=h_req,cmd_cap_current_request_A=ic_req,cmd_thermal_gain_W_K=gain,
        cmd_motor_voltage_applied_V=d['u'],cmd_heater_applied_W=d['h'],cmd_cap_current_applied_A=d['ic'],
        cmd_motor_power_request_W=d['pm_req'],cmd_cap_power_request_W=d['pc_req'],
        cum_source_draw_J=y[5],cum_source_regen_J=y[6],cum_external_work_J=y[7],cum_external_heat_J=y[8],
        cum_heat_out_J=y[9],cum_drag_J=y[10],cum_load_J=y[11],cum_motor_joule_J=y[12],
        cum_cap_joule_J=y[13],cum_heater_J=y[14],cum_motor_work_J=y[15],cum_motor_electric_J=y[16],
        cum_cap_source_J=y[17],cum_entropy_joule_heater_J_K=y[18],cum_entropy_conduction_J_K=y[19],
        power_balance_residual_W=d['power_balance'],energy_balance_residual_J=energy-net)

def simulate(program,m,dt,obs):
    steps=round(DURATION/dt); sc=round(CONTROL/dt); so=round(obs/dt)
    assert sc>0 and so>0 and abs(sc*dt-CONTROL)<1e-10 and abs(so*dt-obs)<1e-10
    y=np.zeros(20); y[3:5]=m.target_K,m.cap_target_V
    rows=[]; instruction=-1
    for j in range(steps+1):
        t=j*dt; env=environment(t)
        if j%sc==0:
            cmd=controller(y,env,program,m);instruction+=1
        if j%so==0:rows.append(record(t,y,env,cmd,m,program,instruction))
        if j==steps:break
        mid=environment(t+dt/2); fin=environment(t+dt)
        k1=rhs(y,env,cmd,m); k2=rhs(y+dt*k1/2,mid,cmd,m)
        k3=rhs(y+dt*k2/2,mid,cmd,m); k4=rhs(y+dt*k3,fin,cmd,m)
        y+=dt*(k1+2*k2+2*k3+k4)/6
        # These are qualification checks on integration nodes (budget enforced at each stage).
        assert np.isfinite(y).all() and y[3]>0 and -1e-8<=y[4]<=m.bus_V+1e-8
        assert abs(y[2])<m.motor_target_max_A+1e-3, (program,t,y[2])
    return rows

def stats(rows,m):
    vals=lambda k:np.array([r[k] for r in rows])
    errx=vals('q_x_m')-vals('cmd_x_target_m')
    errT=vals('thermal_T_K')-vals('cmd_T_target_K')
    errV=vals('cap_V_V')-vals('cmd_V_target_V')
    a=vals('t_s'); joint=(a>=270)&(a<=330)
    res=dict(rows=len(rows),max_power_balance_W=float(np.max(np.abs(vals('power_balance_residual_W')))),
             max_energy_balance_J=float(np.max(np.abs(vals('energy_balance_residual_J')))),
             max_draw_W=float(np.max(vals('power_source_draw_W'))),max_current_A=float(np.max(np.abs(vals('motor_I_A')))),
             end_draw_J=float(vals('cum_source_draw_J')[-1]),end_regen_J=float(vals('cum_source_regen_J')[-1]),
             joint_max_position_error_m=float(np.max(np.abs(errx[joint]))),
             joint_max_temperature_error_K=float(np.max(np.abs(errT[joint]))),
             joint_max_voltage_error_V=float(np.max(np.abs(errV[joint]))),
             joint_saturated_samples=int(np.sum(vals('power_saturated')[joint])),
             ranges={k:[float(np.min(vals(k))),float(np.max(vals(k)))] for k in
                     ['q_x_m','dq_x_m_s','thermal_T_K','cap_V_V','motor_I_A','motor_probe_E_radial_V_m','motor_probe_B_azimuthal_T']})
    assert res['max_power_balance_W']<1e-8 and res['max_energy_balance_J']<.05 and res['max_draw_W']<=m.source_W+1e-8
    return res

def write_csv(path,rows):
    # gzip deterministic; full precision, no postprocessing/rounding.
    with path.open('wb') as raw:
        with gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0) as gz:
            with io.TextIOWrapper(gz,encoding='utf-8',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def figures(allrows,out):
    import matplotlib
    matplotlib.use('Agg')
    matplotlib.rcParams['svg.fonttype']='none'
    matplotlib.rcParams['svg.hashsalt']='campagne003'
    import matplotlib.pyplot as plt
    colors=dict(zip(PROGRAMS,['#777777','#0072B2','#D55E00','#CC79A7','#009E73','#E69F00']))
    def arr(rows,k):return np.array([r[k] for r in rows])
    def phases(ax):
        for a,b,n in PHASES:
            if a:ax.axvline(a,color='.75',ls=':',lw=.8)
        ax.grid(alpha=.2)
    def panel(ax,cols,ylabel,ref=None,selected=PROGRAMS):
        for name in selected:
            r=allrows[name]
            ax.plot(arr(r,'t_s'),arr(r,cols),color=colors[name],label=name,lw=1.15)
        if ref:
            r=allrows['balanced'];ax.plot(arr(r,'t_s'),arr(r,ref),'k--',lw=1,label='consigne')
        ax.set_ylabel(ylabel); phases(ax)
    def save(fig,name):
        fig.savefig(out/name,dpi=150,metadata={'Date':None});plt.close(fig)
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True,constrained_layout=True)
    for ax,col,lab,ref in zip(axs,['q_x_m','thermal_T_K','cap_V_V'],['Position (m)','Température (K)','Tension (V)'],['cmd_x_target_m','cmd_T_target_K','cmd_V_target_V']):
        panel(ax,col,lab,ref,PROGRAMS[1:])
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s)')
    fig.suptitle('Trois manifestations effectives — cinq programmes actifs (témoin séparé)')
    save(fig,'01_etats.svg')
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True,constrained_layout=True)
    for ax,col,lab in zip(axs,['dq_x_m_s','kinetic_total_J','force_net_N'],['Vitesse (m/s)','Énergie cinétique (J)','Force nette (N)']):
        panel(ax,col,lab,selected=PROGRAMS)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s)');fig.suptitle('Mécanique : mouvement, inertie et forces')
    save(fig,'02_mecanique.svg')
    r=allrows['balanced'];t=arr(r,'t_s')
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True,constrained_layout=True)
    panel(axs[0],'thermal_U_relative_J','U relatif (J)',selected=PROGRAMS)
    for k,lab in [('power_motor_joule_W','Joule moteur'),('power_heater_W','Chauffage'),('thermal_heat_external_W','Externe'),('thermal_heat_out_W','Vers ambiance')]:
        axs[1].plot(t,arr(r,k),label=lab,lw=1)
    axs[1].legend(ncol=2,fontsize=8);axs[1].set_ylabel('Puissance (W)');phases(axs[1])
    panel(axs[2],'thermal_entropy_relative_J_K','Entropie relative (J/K)',selected=PROGRAMS)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s)');fig.suptitle('Thermodynamique : corps fermé rigide et bilan thermique')
    save(fig,'03_thermodynamique.svg')
    fig,axs=plt.subplots(4,1,figsize=(10,9),sharex=True,constrained_layout=True)
    for ax,col,lab,scale in zip(axs,['motor_I_A','motor_probe_E_radial_V_m','motor_probe_B_azimuthal_T','cap_energy_J'],['Courant moteur (A)','Champ E local (V/m)','Champ B local (µT)','Énergie condensateur (J)'],[1,1,1e6,1]):
        for name in PROGRAMS[1:]:
            r=allrows[name];ax.plot(arr(r,'t_s'),scale*arr(r,col),color=colors[name],label=name,lw=1.1)
        ax.set_ylabel(lab);phases(ax)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s)');fig.suptitle('Électromagnétisme : circuit, stockage et champs dans les sondes idéales')
    save(fig,'04_electromagnetisme.svg')
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True,constrained_layout=True)
    for ax,name in zip(axs,['balanced','mechanical_first','thermal_first']):
        r=allrows[name];t=arr(r,'t_s')
        for k,lab in [('power_motor_electric_W','Moteurs (signé)'),('power_heater_W','Chauffage'),('power_cap_source_W','Recharge'),('power_source_demand_W','Demande totale')]:
            ax.plot(t,arr(r,k),label=lab,lw=1)
        ax.axhline(r[0]['power_source_limit_W'],color='k',ls='--',lw=.8,label='Limite')
        ax.set_ylabel(name+' (W)');phases(ax)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s)');fig.suptitle('Commandes demandées, répartition et puissance effectivement fournie')
    save(fig,'05_commandes_puissances.svg')

def read_csv(path):
    with gzip.open(path,'rt',encoding='utf-8',newline='') as f:
        return [{k:(v if k in ('program','phase','allocation_rule') else float(v))
                 for k,v in row.items()} for row in csv.DictReader(f)]

def tables(allrows,out,results):
    cols=['program','joint_max_position_error_m','joint_max_temperature_error_K','joint_max_voltage_error_V',
          'end_draw_J','end_regen_J','joint_saturated_samples','max_energy_balance_J']
    with (out/'synthese.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
        for name in PROGRAMS:
            s=results['programs'][name]['summary'];w.writerow(dict(program=name,**{k:s[k] for k in cols[1:]}))
    cols=['program','t_s','phase','q_x_m','dq_x_m_s','thermal_T_K','thermal_U_relative_J',
          'thermal_volume_m3','thermal_amount_mol','motor_I_A','motor_V_V','motor_probe_E_radial_V_m',
          'motor_probe_B_azimuthal_T','cap_V_V','cap_Q_C','load_probe_E_radial_V_m','load_probe_B_azimuthal_T',
          'power_motor_electric_W','power_heater_W','power_cap_source_W','power_source_draw_W']
    with (out/'exemples_tableau.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
        for name in PROGRAMS:
            rows=allrows[name]
            for t in (0,35,120,180,220,240,260,290,320,420):
                row=min(rows,key=lambda r:abs(r['t_s']-t));w.writerow({k:row[k] for k in cols})

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path('resultats003'))
    p.add_argument('--dt',type=float,default=.02);p.add_argument('--observation',type=float,default=.1)
    p.add_argument('--source-w',type=float,default=40.);p.add_argument('--skip-figures',action='store_true')
    p.add_argument('--figures-only',action='store_true',help='Relire les CSV existants, sans simuler')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);m=replace(Material(),source_W=a.source_w)
    if a.figures_only:
        allrows={name:read_csv(a.out/(name+'.csv.gz')) for name in PROGRAMS}
        results=json.loads((a.out/'manifest.json').read_text())
        tables(allrows,a.out,results);figures(allrows,a.out);return
    results={'parameters':asdict(m),'thermal_body':{'cp_J_kg_K':CP,'density_kg_m3':DENSITY,'molar_mass_kg_mol':MOLAR_MASS},
             'probe_geometry_m':{'a':COAX_A,'b':COAX_B,'r':PROBE_R},'duration_s':DURATION,
             'dt_s':a.dt,'fine_dt_s':a.dt/2,'obs_s':a.observation,'control_period_s':CONTROL,
             'phases':PHASES,'python':platform.python_version(),'numpy':np.__version__,'programs':{}}
    allrows={};previous=None
    cols=['q_x_m','dq_x_m_s','motor_I_A','thermal_T_K','cap_V_V']
    for prog in PROGRAMS:
        rows=simulate(prog,m,a.dt,a.observation); fine=simulate(prog,m,a.dt/2,a.observation)
        summary=stats(rows,m);fine_summary=stats(fine,m)
        errors={k:max(abs(r[k]-s[k]) for r,s in zip(rows,fine)) for k in cols}
        assert all(e<.02 for e in errors.values()),(prog,errors)
        initial=np.array([[r[k] for k in cols] for r in rows if r['t_s']<=30])
        np.testing.assert_array_equal(initial,np.broadcast_to(initial[0],initial.shape))
        if previous is not None:np.testing.assert_array_equal(previous,initial)
        previous=initial
        path=a.out/(prog+'.csv.gz');write_csv(path,rows)
        # Compact verified sample for quick reading; full gzip files have the same columns.
        allrows[prog]=rows
        results['programs'][prog]={'summary':summary,'fine_summary':fine_summary,'convergence_max_abs':errors,
                                    'csv_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'csv_gzip_bytes':path.stat().st_size}
        print(prog,summary['joint_max_position_error_m'],summary['joint_max_temperature_error_K'],
              summary['joint_max_voltage_error_V'],summary['max_energy_balance_J'],errors,flush=True)
    # Distinct software need not mean distinct dynamics. Check that 10% change acts at the intended phase.
    assert allrows['balanced'][0]['cmd_thermal_gain_W_K']*1.1==allrows['balanced_gain'][0]['cmd_thermal_gain_W_K']
    assert any(r['thermal_T_K']!=s['thermal_T_K'] for r,s in zip(allrows['balanced'],allrows['balanced_gain']) if r['t_s']>90)
    results['qualification']='PASS : états stationnaires initiaux identiques, limites, bilan énergétique et convergence au demi-pas ; variante de gain distinguée.'
    (a.out/'manifest.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    tables(allrows,a.out,results)
    if not a.skip_figures:figures(allrows,a.out)
if __name__=='__main__':main()
