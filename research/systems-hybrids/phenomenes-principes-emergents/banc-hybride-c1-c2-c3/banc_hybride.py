"""Banc macroscopique C1–C3, pilote numérique. Python 3.10+, numpy.
Aucun calcul de b dans ce pilote : qualification indépendante du monde physique.
"""
from dataclasses import dataclass, asdict, replace
from pathlib import Path
import argparse, csv, json, math
import numpy as np

@dataclass(frozen=True)
class Material:
    m: float = 12.
    wheel_I: float = .006
    radius: float = .1
    motor_R: float = 1.2
    motor_L: float = .05
    motor_k: float = .18
    alpha_R: float = .0039  # hypothèse linéaire de résistance thermique, à calibrer matériellement
    bus_V: float = 12.
    source_W: float = 40.
    drag: float = 1.1
    thermal_C: float = 180.
    thermal_G: float = 1.5
    ambient_K: float = 293.15
    target_K: float = 303.15
    cap_F: float = 10.
    cap_R: float = .5
    cap_target_V: float = 6.
    cap_max_A: float = 3.
    motor_target_max_A: float = 6.
    heater_max_W: float = 45.
    kp_N_m: float = 18.
    kd_N_s_m: float = 25.
    kt_W_K: float = 10.
    kv_A_V: float = 2.
    @property
    def mass(self):
        return self.m+2*self.wheel_I/self.radius**2
    @property
    def base_heat(self):
        return self.thermal_G*(self.target_K-self.ambient_K)

M = Material()
POLICIES=('open','balanced','mechanical_first','thermal_first','electrical_first')
EPISODES={'mechanical':(20,35),'thermal':(45,60),'electrical':(70,85),'joint':(95,110)}
DURATION=140.
OBS=.05

def pulse(t,a,b):
    # rampes cosinus d'une seconde : mêmes entrées pour tous les robots
    x=min(t-a,b-t,1.)
    return 0. if x<=0 else .5*(1-math.cos(math.pi*x))

def disturbances(t,scenario):
    if scenario=='all':
        a,h,e,j=(pulse(t,*EPISODES[k]) for k in EPISODES)
    else:
        a,h,e,j=(pulse(t,20,35) if scenario==k else 0. for k in EPISODES)
    return -12*(a+j), -20*(h+j), .3*(e+j)

def clip(x,lo,hi):
    return max(lo,min(x,hi))

def allocate(request, policy, budget):
    if sum(request)<=budget: return tuple(request)
    if policy in ('balanced','open'):
        return tuple(p*budget/sum(request) for p in request)
    first={'mechanical_first':0,'thermal_first':1,'electrical_first':2}[policy]
    # premier service privilégié ; les deux autres partagent proportionnellement
    out=[0.]*3; out[first]=min(request[first],budget)
    remaining=budget-out[first]; total=sum(request)-request[first]
    for k in range(3):
        if k!=first: out[k]=request[k]*min(1,remaining/total) if total else 0.
    return tuple(out)

def physics(t,y,policy,m=M,scenario="all"):
    x,v,i,T,V=y[:5]
    force_ext,heat_ext,load_G=disturbances(t,scenario)
    R=m.motor_R*(1+m.alpha_R*(T-m.ambient_K))
    emf=m.motor_k*v/m.radius
    if policy=='open':
        u_req=0.; heater_req=m.base_heat; cap_req=0.
    else:
        iref=clip((-m.kp_N_m*x-m.kd_N_s_m*v)/(2*m.motor_k/m.radius),
                     -m.motor_target_max_A,m.motor_target_max_A)
        u_req=float(clip(emf+R*iref,-m.bus_V,m.bus_V))
        heater_req=float(clip(m.base_heat+m.kt_W_K*(m.target_K-T),0,m.heater_max_W))
        cap_req=max(0.,min(m.cap_max_A,m.kv_A_V*(m.cap_target_V-V),(m.bus_V-V)/m.cap_R))
    motor_req=2*u_req*i
    cap_power_req=(V+m.cap_R*cap_req)*cap_req
    demand=(max(0.,motor_req),heater_req,cap_power_req)
    am,heater,ac=allocate(demand,policy,m.source_W)
    u=u_req*am/motor_req if motor_req>0 else u_req
    # stable positive root of R I^2 + V I = allocated source power
    ic=2*ac/(V+math.sqrt(V*V+4*m.cap_R*ac)) if ac>0 else 0.
    motor_power=2*u*i
    cap_power=(V+m.cap_R*ic)*ic
    draw=max(0.,motor_power)+heater+cap_power
    regen=max(0.,-motor_power)  # returned to external reversible supply; no reuse assumed
    motor_joule=2*R*i*i
    cap_joule=m.cap_R*ic*ic
    motor_force=2*m.motor_k*i/m.radius
    motor_work=motor_force*v
    drag_loss=m.drag*v*v
    heat_out=m.thermal_G*(T-m.ambient_K)
    iload=load_G*V
    load_power=V*iload
    ds=np.array([v,(motor_force+force_ext-m.drag*v)/m.mass,
                 (u-R*i-emf)/m.motor_L,
                 (motor_joule+cap_joule+heater+heat_ext-heat_out)/m.thermal_C,
                 (ic-iload)/m.cap_F,
                 draw,regen,force_ext*v,heat_ext,heat_out,drag_loss,load_power])
    power_stored=(m.mass*v*ds[1]+2*m.motor_L*i*ds[2]+
                  m.thermal_C*ds[3]+m.cap_F*V*ds[4])
    balance=power_stored-(draw-regen+force_ext*v+heat_ext-heat_out-drag_loss-load_power)
    data=dict(t_s=t,x_m=x,y_m=0.,z_m=0.,velocity_m_s=v,acceleration_m_s2=ds[1],
              mass_kg=m.m,effective_inertial_mass_kg=m.mass,
              momentum_kg_m_s=m.m*v,effective_momentum_kg_m_s=m.mass*v,
              kinetic_energy_J=.5*m.mass*v*v,temperature_K=T,
              internal_delta_J=m.thermal_C*(T-m.target_K),voltage_motor_V=u,
              current_motor_A=i,motor_resistance_ohm=R,back_emf_V=emf,
              motor_force_N=motor_force,power_motor_mechanical_W=motor_work,
              motor_magnetic_energy_J=m.motor_L*i*i,power_motor_electrical_W=motor_power,
              power_motor_joule_W=motor_joule,capacitor_voltage_V=V,
              capacitor_charge_C=m.cap_F*V,capacitor_energy_J=.5*m.cap_F*V*V,
              capacitor_current_A=ic,capacitor_load_current_A=iload,
              power_capacitor_source_W=cap_power,power_capacitor_joule_W=cap_joule,
              power_load_W=load_power,power_heater_W=heater,heat_flux_environment_W=heat_out,
              force_external_N=force_ext,heat_external_W=heat_ext,load_conductance_S=load_G,
              power_drag_W=drag_loss,power_source_draw_W=draw,power_source_regen_W=regen,
              power_demand_W=sum(demand),power_balance_residual_W=balance,
              cumulative_draw_J=y[5],cumulative_regen_J=y[6],cumulative_external_work_J=y[7],
              cumulative_external_heat_J=y[8],cumulative_heat_out_J=y[9],
              cumulative_drag_loss_J=y[10],cumulative_load_energy_J=y[11])
    data['energy_balance_residual_J']=(data['kinetic_energy_J']+data['motor_magnetic_energy_J']+
                data['internal_delta_J']+data['capacitor_energy_J']-.5*m.cap_F*m.cap_target_V**2
                -(y[5]-y[6]+y[7]+y[8]-y[9]-y[10]-y[11]))
    return ds,data

def simulate(policy,dt=.01,m=M,scenario="all",observation=OBS):
    n=round(DURATION/dt); stride=round(observation/dt)
    assert stride>0 and abs(stride*dt-observation)<1e-10 and abs(n*dt-DURATION)<1e-10
    y=np.zeros(12); y[3:5]=m.target_K,m.cap_target_V
    rows=[]; max_res=0.;max_draw=0.;max_current=0.;min_voltage=m.cap_target_V
    for j in range(n+1):
        t=j*dt
        k1,row=physics(t,y,policy,m,scenario)
        max_res=max(max_res,abs(row['power_balance_residual_W']))
        max_draw=max(max_draw,row['power_source_draw_W'])
        max_current=max(max_current,abs(y[2]));min_voltage=min(min_voltage,y[4])
        if j%stride==0: rows.append(row)
        if j==n: break
        k2,_=physics(t+dt/2,y+dt*k1/2,policy,m,scenario)
        k3,_=physics(t+dt/2,y+dt*k2/2,policy,m,scenario)
        k4,_=physics(t+dt,y+dt*k3,policy,m,scenario)
        y+=dt*(k1+2*k2+2*k3+k4)/6
    # Qualifier le budget sur les instants d'intégration, pas uniquement les CSV.
    assert max_draw<=m.source_W+1e-8
    assert max_res<1e-8
    assert min_voltage>=-1e-9 and max_current<=m.motor_target_max_A+1e-6
    assert max(abs(r['energy_balance_residual_J']) for r in rows)<.1
    assert all(math.isfinite(a) for r in rows for a in r.values())
    return rows,dict(max_power_residual_W=max_res,max_draw_W=max_draw,max_motor_current_A=max_current,
                     max_energy_residual_J=max(abs(r['energy_balance_residual_J']) for r in rows))

def summarize(rows,m=M,scenario="all"):
    out={}
    for k,(a,z) in (EPISODES if scenario=="all" else {scenario:(20,35)}).items():
        sub=[r for r in rows if a<=r['t_s']<=z]
        out[k]=dict(max_abs_x_m=max(abs(r['x_m']) for r in sub),
                    max_abs_temperature_error_K=max(abs(r['temperature_K']-m.target_K) for r in sub),
                    min_capacitor_voltage_V=min(r['capacitor_voltage_V'] for r in sub),
                    max_source_demand_W=max(r['power_demand_W'] for r in sub),
                    max_source_draw_W=max(r['power_source_draw_W'] for r in sub))
    out['total_draw_J']=rows[-1]['cumulative_draw_J']
    out['total_regen_J']=rows[-1]['cumulative_regen_J']
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=Path('resultats'))
    ap.add_argument('--dt',type=float,default=.01)
    ap.add_argument('--observation-s',type=float,default=OBS)
    ap.add_argument('--source-w',type=float,default=M.source_W)
    ap.add_argument('--scenario',choices=['all',*EPISODES],default='all')
    args=ap.parse_args(); args.out.mkdir(parents=True,exist_ok=True)
    m=replace(M,source_W=args.source_w)
    results={'model':'banc C1-C3 v0.1','parameters':asdict(m),'policies':{},
             'duration_s':DURATION,'observation_s':args.observation_s,'dt_s':args.dt,
             'scenario':args.scenario,'episodes_s':EPISODES if args.scenario=='all' else {args.scenario:(20,35)},'numpy':np.__version__}
    previous=None
    for policy in POLICIES:
        rows,checks=simulate(policy,args.dt,m,args.scenario,args.observation_s)
        fine,fine_checks=simulate(policy,args.dt/2,m,args.scenario,args.observation_s)
        cols=['x_m','velocity_m_s','current_motor_A','temperature_K','capacitor_voltage_V']
        errors={k:max(abs(r[k]-s[k]) for r,s in zip(rows,fine)) for k in cols}
        # Seuils numériques du pilote (pas incertitudes instrumentales).
        assert all(e<.002 for e in errors.values()),errors
        init=np.array([[r[k] for k in cols] for r in rows if r['t_s']<=20])
        if previous is not None: np.testing.assert_array_equal(init,previous)
        previous=init
        assert np.all(init==init[0])
        with (args.out/f'{policy}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        results['policies'][policy]=dict(observations=len(rows),qualification=checks,
                                 fine_qualification=fine_checks,convergence_max_abs=errors,
                                 summary=summarize(rows,m,args.scenario))
    results['tests']='PASS : stationnarité et identité avant perturbation ; finitude ; bilan ; budget ; convergence dt/2 ; domaines des courants et tension.'
    (args.out/'qualification.json').write_text(json.dumps(results,indent=2)+'\n')
    print(results['tests'])
    for pol,data in results['policies'].items():
        print(pol,data['summary']['joint' if args.scenario=='all' else args.scenario],data['qualification'])
if __name__=='__main__': main()
