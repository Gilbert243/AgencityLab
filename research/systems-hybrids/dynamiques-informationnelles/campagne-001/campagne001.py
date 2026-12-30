"""Laboratoire de mobilité : unités SI, moteur CC réversible quasi-statique.
Usage: python campagne001.py --out resultats
"""
import argparse, csv, json, math, heapq, random, pathlib, hashlib
from dataclasses import dataclass, asdict
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.collections import LineCollection
P=pathlib.Path
NAMES=['Short','Long','Safe','Erratique','Explorer','JERPAT-9']
COLORS=['#0072B2','#999999','#009E73','#D55E00','#CC79A7','#E69F00']
@dataclass
class Material:
    m:float=12.; I:float=0.48; r:float=.10; track:float=.40
    wheel_I:float=.006; R:float=1.2; k:float=.18; Umax:float=12.
    Emax:float=100000.; E0:float=70000.; C:float=180.; G:float=1.5
    T0:float=293.15; g:float=9.81; mu:float=.65
    @property
    def mass(self): return self.m+2*self.wheel_I/self.r**2
    @property
    def inertia(self): return self.I+2*self.wheel_I*(self.track/(2*self.r))**2
M=Material()
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
def edge(a,b): return tuple(sorted((a,b)))
class World:
    def __init__(self,level,seed=12,scale=1.,start=(0,0)):
        self.level=level; self.seed=seed; self.scale=scale; self.start=start; self.goal=(5,4)
        self.nodes=[(i,j) for i in range(6) for j in range(5)]
        self.xy={n:np.array(n)*12*scale for n in self.nodes}
        self.z={n:(4.5*scale*math.exp(-((n[0]-2.6)**2+(n[1]-2.1)**2)/3.2) if level>=2 else 0.) for n in self.nodes}
        self.adj={n:[] for n in self.nodes}; self.links={}
        blocked={edge((1,0),(2,0)),edge((1,1),(2,1)),edge((3,2),(4,2)),edge((4,3),(4,4)),edge((0,2),(1,2)),edge((2,3),(3,3)),edge((1,4),(2,4)),edge((4,0),(5,0)),edge((0,3),(0,4)),edge((1,3),(1,4))}
        if level==0: blocked=set()
        elif seed!=12: blocked={edge((1,0),(2,0)),edge((2,2),(3,2)),edge((4,1),(4,2)),edge((0,2),(1,2)),edge((3,3),(3,4)),edge((1,4),(2,4))}
        for a in self.nodes:
            for b in [(a[0]+1,a[1]),(a[0],a[1]+1)]:
                if b not in self.xy or edge(a,b) in blocked: continue
                dx=np.linalg.norm(self.xy[b]-self.xy[a]); dz=self.z[b]-self.z[a]
                L=math.hypot(dx,dz); rough=level>=2 and (a[0]+2*a[1]+b[0]+b[1])%4==0
                self.links[edge(a,b)]=(L,3.5 if rough else 1.1, 0.65 if rough else 1.4)
                self.adj[a].append(b);self.adj[b].append(a)
        self.signals={(2,2),(2,3),(4,3)} if level>=3 else set()
        self.gate=edge((2,3),(2,4)) if level>=4 else None
    def red(self,n,t): return n in self.signals and (t+3*n[0])%18<7
    def closed(self,a,b,t): return self.gate==edge(a,b) and 5<=t%35<23
    def cost(self,a,b,kind,learn):
        L,c,limit=self.links[edge(a,b)]
        if kind=='Safe': return L*(1+.12*c+2*abs(self.z[b]-self.z[a])/L)+ (4 if b in self.signals else 0)
        if kind=='JERPAT-9': return learn.get(edge(a,b),L*(1+.035*c))
        return L
    def path(self,a,kind,learn):
        pq=[(0.,a,[])];seen=set()
        while pq:
            d,n,path=heapq.heappop(pq)
            if n in seen: continue
            if n==self.goal:return path
            seen.add(n)
            for v in self.adj[n]:
                if v not in seen:heapq.heappush(pq,(d+self.cost(n,v,kind,learn),v,path+[v]))
        raise RuntimeError('destination inaccessible')
class Robot:
    def __init__(self,w,name,seed,dt):
        self.w=w;self.name=name;self.rng=random.Random(seed);self.dt=dt
        self.node=w.start;self.dest=None;self.s=0.;self.theta=0.;self.v=0.;self.omega=0.
        self.T=M.T0;self.E=M.E0;self.t=0.;self.distance=0.;self.visits={self.node:1};self.learn={}
        self.mode='choose';self.target=0.;self.diss=0.;self.joule=0.;self.heat=0.;self.regen=0.;self.draw=0.;self.motorwork=0.;self.stoploss=0.;self.entropy=0.;self.arrival=None
        self.last=dict(U=0.,i=0.,F=0.,tau=0.,Pelec=0.,Pmech=0.,Pjoule=0.,Pdrag=0.,acc=0.,alpha=0.,slope=0.,ref=0.,Qdot=0.,emf=0.,active_fraction=0.)
        self.Einit=self.total()
        self.depart_t=0.;self.depart_E=self.E
    def pose(self):
        if self.dest is None or self.mode!='drive':return (*self.w.xy[self.node],self.w.z[self.node])
        L=self.w.links[edge(self.node,self.dest)][0];f=self.s/L
        x,y=self.w.xy[self.node]*(1-f)+self.w.xy[self.dest]*f
        return x,y,self.w.z[self.node]*(1-f)+self.w.z[self.dest]*f
    def total(self):return self.E+.5*M.mass*self.v**2+.5*M.inertia*self.omega**2+M.m*M.g*self.pose()[2]+M.C*(self.T-M.T0)+self.diss+self.stoploss+self.heat
    def choose(self):
        w=self.w;a=self.node;opts=w.adj[a]
        path=w.path(a,self.name,self.learn);best=path[0]
        if self.name=='Erratique' and self.rng.random()<.35:
            weights=[1/(1+self.visits.get(n,0)) for n in opts];return self.rng.choices(opts,weights=weights)[0]
        if self.name=='Explorer':
            return min(opts,key=lambda n:(self.visits.get(n,0),abs(n[0]-w.goal[0])+abs(n[1]-w.goal[1]),n))
        return best
    def thermal(self,dt,q):
        old=self.T; self.T=(old+dt*(q+M.G*(M.T0-old/2))/M.C)/(1+dt*M.G/(2*M.C))
        mid=(old+self.T)/2;flux=M.G*(mid-M.T0)
        self.heat+=flux*dt;self.entropy+=(q/mid+flux*(1/M.T0-1/mid))*dt
        return flux
    def physics(self,dt,q,ref,drag,load,remaining,turn):
        # q = generalized velocity; u controls a pair of identical motors.
        J=M.inertia if turn else M.mass; a=M.track/(2*M.r) if turn else 1/M.r
        # motor generalized force 2*a*k*i; clamp wheel traction conservatively.
        Fmax=M.mu*M.m*M.g*(M.track/2 if turn else 1)
        requested=J*3*(ref-q)+load+drag*q
        desired=max(-Fmax,min(Fmax,requested))
        U=max(-M.Umax,min(M.Umax, M.R*desired/(2*a*M.k)+M.k*a*q))
        # with full/depleted source, zero terminal voltage (dynamic braking, no draw)
        if self.E<100 or self.E>M.Emax-100: U=0.
        # Enforce traction at midpoint by voltage interval iteratively.
        for _ in range(3):
            damping=drag+2*(a*M.k)**2/M.R
            force=2*a*M.k*U/M.R-load
            mid=(q+dt*force/(2*J))/(1+dt*damping/(2*J))
            i=(U-M.k*a*mid)/M.R
            max_i=Fmax/(2*a*M.k)
            if abs(i)<=max_i+1e-10:break
            U=M.k*a*mid+M.R*max(-max_i,min(max_i,i))
        def calc(h):
            mid=(q+h*force/(2*J))/(1+h*damping/(2*J))
            return mid,mid*h
        damping=drag+2*(a*M.k)**2/M.R;force=2*a*M.k*U/M.R-load
        mid,ds=calc(dt);hit=False
        # stop exactly at endpoint; event energy is separately accounted.
        if ds>remaining:
            lo,hi=0.,dt
            for _ in range(35):
                h=(lo+hi)/2
                if calc(h)[1]>remaining:hi=h
                else:lo=h
            h=(lo+hi)/2;mid,ds=calc(h);hit=True
        else:h=dt
        qnew=2*mid-q;i=(U-M.k*a*mid)/M.R
        Pj=2*M.R*i*i; Pe=2*U*i; F=2*a*M.k*i; Pm=F*mid; Pd=drag*mid*mid
        self.E-=Pe*h;self.joule+=Pj*h;self.draw+=max(Pe,0)*h;self.regen+=max(-Pe,0)*h
        self.diss+=Pd*h;self.motorwork+=Pm*h;self.entropy+=Pd*h/M.T0
        heat=self.thermal(h,Pj)
        if hit:
            loss=.5*J*qnew*qnew;self.stoploss+=loss;self.entropy+=loss/M.T0
            qnew=0.;ds=remaining
            if dt>h:self.thermal(dt-h,0.)
        self.last=dict(U=U,i=i,F=0. if turn else F,tau=F if turn else 0.,Pelec=Pe,Pmech=Pm,Pjoule=Pj,Pdrag=Pd,acc=(qnew-q)/dt if not turn else 0.,alpha=(qnew-q)/dt if turn else 0.,slope=load/(M.m*M.g) if not turn else 0.,ref=ref,Qdot=heat,emf=M.k*a*mid,active_fraction=h/dt)
        return qnew,ds,hit
    def step(self):
        dt=self.dt;w=self.w
        if self.mode=='choose':
            if self.node==w.goal:
                self.mode='arrived';self.arrival=self.t
            else:
                self.dest=self.choose();delta=w.xy[self.dest]-w.xy[self.node]
                self.target=math.atan2(delta[1],delta[0]);self.mode='turn'
        if self.mode=='turn':
            err=wrap(self.target-self.theta)
            if abs(err)<1e-9:
                self.theta=self.target;self.mode='wait'
            else:
                sign=1 if err>0 else -1
                q,ds,hit=self.physics(dt,self.omega*sign,min(1.4,math.sqrt(2*2.5*abs(err))),.18,0.,abs(err),True)
                self.omega=q*sign;self.theta=wrap(self.theta+sign*ds)
                if hit:self.theta=self.target;self.omega=0.;self.mode='wait'
                self.t+=dt;return
        if self.mode=='wait':
            if not w.red(self.node,self.t) and not w.closed(self.node,self.dest,self.t):
                self.mode='drive';self.s=0.;self.depart_t=self.t;self.depart_E=self.E
        if self.mode=='drive':
            L,drag,limit=w.links[edge(self.node,self.dest)]
            slope=(w.z[self.dest]-w.z[self.node])/L
            ref=min(limit if w.level>=3 else 1.4, math.sqrt(max(0,2*1.25*(L-self.s))))
            if self.name=='Safe':ref=min(ref,1.05)
            self.v,ds,hit=self.physics(dt,self.v,ref,drag,M.m*M.g*slope,L-self.s,False)
            self.s+=ds;self.distance+=abs(ds)
            if hit:
                elapsed=self.t+dt-self.depart_t
                key=edge(self.node,self.dest)
                self.learn[key]=.6*self.learn.get(key,L)+.4*(elapsed+max(0,self.depart_E-self.E)/50)
                self.node=self.dest;self.visits[self.node]=self.visits.get(self.node,0)+1
                self.dest=None;self.mode='choose';self.s=0.
        else:
            self.last={k:0. for k in self.last};self.last['Qdot']=self.thermal(dt,0.)
        self.t+=dt
    def row(self):
        x,y,z=self.pose();v=self.v;omega=self.omega;l=self.last
        return dict(t_s=self.t,x_m=x,y_m=y,z_m=z,heading_rad=self.theta,velocity_m_s=v,omega_rad_s=omega,
          acceleration_m_s2=l['acc'],alpha_rad_s2=l['alpha'],distance_m=self.distance,
          momentum_kg_m_s=M.m*v,angular_momentum_kg_m2_s=M.I*omega,
          kinetic_translation_J=.5*M.m*v*v,kinetic_rotation_J=.5*M.I*omega**2,
          kinetic_wheels_J=.5*(M.mass-M.m)*v*v+.5*(M.inertia-M.I)*omega**2,
          potential_J=M.m*M.g*z,battery_J=self.E,temperature_K=self.T,internal_delta_J=M.C*(self.T-M.T0),
          mass_kg=M.m,inertia_kg_m2=M.I,road_slope_sine=l['slope'],voltage_motor_V=l['U'],current_motor_A=l['i'],resistance_ohm=M.R,
          back_emf_V=l['emf'],active_step_fraction=l['active_fraction'],
          motor_force_N=l['F'],turn_torque_N_m=l['tau'],power_electric_W=l['Pelec'],power_mechanical_W=l['Pmech'],
          power_joule_W=l['Pjoule'],power_drag_W=l['Pdrag'],heat_flux_W=l['Qdot'],reference_speed=l['ref'],
          joule_loss_J=self.joule,drag_loss_J=self.diss,stop_loss_J=self.stoploss,heat_to_environment_J=self.heat,
          gross_draw_J=self.draw,regenerated_J=self.regen,motor_work_J=self.motorwork,entropy_production_J_K=self.entropy,
          energy_balance_residual_J=self.total()-self.Einit,mode=self.mode,node=str(self.node),destination=str(self.dest),
          signal_red=int(self.w.red(self.node,self.t)),gate_closed=int(self.dest is not None and self.w.closed(self.node,self.dest,self.t)))
def run(w,name,seed,dt,T,output=None):
    r=Robot(w,name,seed,dt);rows=[r.row()];stride=round(.1/dt)
    for i in range(round(T/dt)):
        r.step()
        if (i+1)%stride==0:rows.append(r.row())
    if output:
        with open(output,'w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    return r,rows
def qualify():
    tests=[]
    def test(name,ok,value,tol):tests.append(dict(test=name,passed=bool(ok),observed=value,tolerance=tol))
    w=World(0)
    r=Robot(w,'Short',1,.02)
    q,ds,hit=r.physics(.02,0,0,1.1,0,100,False)
    test('repos',q==0 and ds==0,q,0)
    r=Robot(w,'Short',1,.02);q,ds,_=r.physics(.02,0,1,0,0,100,False)
    test('acceleration',q>0,q,'>0')
    r=Robot(w,'Short',1,.02);q,ds,_=r.physics(.02,1,0,0,0,100,False)
    test('freinage',0<q<1,q,'0<q<1')
    r=Robot(w,'Short',1,.02);q,ds,_=r.physics(.02,0,1,0,0,100,True)
    test('rotation',q>0,q,'>0')
    r=Robot(w,'Short',1,.02);q,ds,_=r.physics(.02,1,1,0,0,100,False)
    test('vitesse uniforme',abs(q-1)<1e-12,q,1e-12)
    r=Robot(w,'Short',1,.02);q,ds,_=r.physics(.02,1,1,0,15,100,False)
    test('pente compensée',abs(q-1)<1e-12,q,1e-12)
    r=Robot(w,'Short',1,.02);r.thermal(1,20)
    test('chauffage',r.T>M.T0,r.T,'>293.15')
    r=Robot(w,'Short',1,.02);r.T=310;r.thermal(1,0)
    test('refroidissement',M.T0<r.T<310,r.T,'293.15<T<310')
    a,A=run(World(3),'Short',1,.02,100);b,B=run(World(3),'Long',1,.02,100)
    test('temoin Short Long',A==B,len(A), 'identité exacte')
    test('bilan energie',max(abs(z['energy_balance_residual_J']) for z in A)<1e-5,max(abs(z['energy_balance_residual_J']) for z in A),1e-5)
    test('source positive',all(0<=z['battery_J']<=M.Emax for z in A),min(z['battery_J'] for z in A),'[0,100000]')
    test('horodatage',len(A)==1001 and max(abs(z['t_s']-i*.1) for i,z in enumerate(A))<1e-8,len(A),1001)
    c,C=run(World(3),'Short',1,.01,100)
    diff=abs(a.E-c.E);test('convergence énergie dt/2',diff<30,diff,30)
    test('convergence distance dt/2',abs(a.distance-c.distance)<1.5,abs(a.distance-c.distance),1.5)
    test('identité puissance CC',max(abs(z['power_electric_W']-z['power_mechanical_W']-z['power_joule_W']) for z in A)<1e-9,max(abs(z['power_electric_W']-z['power_mechanical_W']-z['power_joule_W']) for z in A),1e-9)
    return tests
def mapplot(ax,w):
    ax.set_facecolor('#e3e9e0')
    for i in range(5):
        for j in range(4):
            x,y=np.array([i,j])*12*w.scale
            ax.add_patch(plt.Rectangle((x+2*w.scale,y+2*w.scale),8*w.scale,8*w.scale,color='#a4acae',ec='#737b80',lw=.6))
    for (a,b),(L,c,limit) in w.links.items():
        p,q=w.xy[a],w.xy[b];ax.plot([p[0],q[0]],[p[1],q[1]],color='#f6f1dd' if c==1.1 else '#c9a479',lw=8,solid_capstyle='round',zorder=2)
        ax.plot([p[0],q[0]],[p[1],q[1]],color='#a0a0a0',ls='--',lw=.7,zorder=3)
    for n in w.signals:ax.scatter(*w.xy[n],s=35,c='crimson',marker='s',zorder=5)
    if w.gate:
        p,q=[w.xy[k] for k in w.gate];ax.scatter(*((p+q)/2),s=70,marker='X',c='black',zorder=6)
    ax.scatter(*w.xy[w.start],marker='o',c='green',s=65,zorder=5);ax.scatter(*w.xy[w.goal],marker='*',c='black',s=110,zorder=5)
    ax.set_aspect('equal');ax.set(xlabel='x (m)',ylabel='y (m)',title='Ville expérimentale — copies indépendantes superposées')
def plots(out,w,allrows):
    fig,ax=plt.subplots(figsize=(10,7));mapplot(ax,w)
    for name,col in zip(NAMES,COLORS):
        rows=allrows[name];ax.plot([r['x_m'] for r in rows],[r['y_m'] for r in rows],c=col,label=name,lw=1.7,alpha=.85)
    ax.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.12));fig.tight_layout();fig.savefig(out/'trajectoires.png',dpi=150);plt.close(fig)
    fig,axs=plt.subplots(3,2,figsize=(13,9),sharex=True)
    keys=[('velocity_m_s','Vitesse (m/s)'),('z_m','Altitude (m)'),('battery_J','Énergie disponible (J)'),('power_electric_W','Puissance électrique (W)'),('temperature_K','Température (K)'),('distance_m','Distance (m)')]
    for ax,(key,label) in zip(axs.flat,keys):
        for name,col in zip(NAMES,COLORS):
            rows=allrows[name];ax.plot([r['t_s'] for r in rows],[r[key] for r in rows],c=col,label=name,lw=.9)
        ax.set_ylabel(label);ax.grid(alpha=.2)
    axs[2,0].set_xlabel('Temps (s)');axs[2,1].set_xlabel('Temps (s)');axs[0,0].legend(fontsize=8,ncol=2);fig.tight_layout();fig.savefig(out/'grandeurs.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,6));mapplot(ax,w)
    dots=[ax.plot([],[],marker='o',linestyle='',color=c,label=n,markersize=7,zorder=10)[0] for n,c in zip(NAMES,COLORS)]
    trails=[ax.plot([],[],color=c,lw=1.3,zorder=8)[0] for c in COLORS]
    title=ax.set_title('');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.12),ncol=3,fontsize=8);fig.tight_layout()
    def update(i):
        for name,d,tr in zip(NAMES,dots,trails):
            rows=allrows[name];r=rows[i];d.set_data([r['x_m']],[r['y_m']]);tr.set_data([x['x_m'] for x in rows[:i+1:5]],[x['y_m'] for x in rows[:i+1:5]])
        title.set_text(f'Temps physique : {allrows[NAMES[0]][i]["t_s"]:.1f} s');return dots+trails+[title]
    frames=np.linspace(0,len(allrows[NAMES[0]])-1,70,dtype=int)
    FuncAnimation(fig,update,frames=frames,blit=False).save(out/'rejeu.gif',writer=PillowWriter(fps=8),dpi=85);plt.close(fig)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default='resultats');ap.add_argument('--qualify-only',action='store_true');args=ap.parse_args()
    out=P(args.out);out.mkdir(parents=True,exist_ok=True)
    tests=qualify();(out/'qualification.json').write_text(json.dumps(tests,indent=2))
    print(json.dumps(tests,indent=2),flush=True)
    if not all(t['passed'] for t in tests):raise SystemExit('Qualification échouée')
    if args.qualify_only:return
    configs=[('A01',0,12,17,1.,(0,0)),('B01',1,12,17,1.,(0,0)),('C01',2,12,17,1.,(0,0)),('D01',3,12,17,1.,(0,0)),('E01',4,12,17,1.,(0,0)),('F01_repetition',4,12,17,1.,(0,0)),('F02_graine',4,12,31,1.,(0,0)),('F03_geometrie',4,25,17,1.,(0,0)),('F04_echelle',4,12,17,1.25,(0,0)),('F05_depart',4,12,17,1.,(0,1))]
    summary=[];T=180.;dt=.02
    for ident,level,geom,seed,scale,start in configs:
        w=World(level,geom,scale,start);folder=out/ident;folder.mkdir(exist_ok=True)
        (folder/'configuration.json').write_text(json.dumps(dict(id=ident,level=level,geometry_seed=geom,policy_seed=seed,scale=scale,start=start,goal=w.goal,dt_s=dt,sample_s=.1,horizon_s=T,material=asdict(M),nodes=[dict(node=n,xy_m=w.xy[n].tolist(),z_m=w.z[n]) for n in w.nodes],links=[dict(nodes=e,length_m=x[0],drag_N_s_m=x[1],speed_limit_m_s=x[2]) for e,x in w.links.items()],signals=list(w.signals),gate=w.gate),indent=2))
        rows={}
        for name in NAMES:
            robot,data=run(w,name,seed,dt,T,folder/(name+'.csv'));rows[name]=data
            summary.append(dict(experiment=ident,robot=name,arrival_s=robot.arrival,distance_m=robot.distance,net_energy_J=M.E0-robot.E,gross_draw_J=robot.draw,regenerated_J=robot.regen,peak_speed_m_s=max(x['velocity_m_s'] for x in data),peak_temperature_K=max(x['temperature_K'] for x in data),joule_J=robot.joule,drag_J=robot.diss,stop_loss_J=robot.stoploss,max_balance_error_J=max(abs(x['energy_balance_residual_J']) for x in data),samples=len(data)))
        if rows['Short']!=rows['Long']:raise RuntimeError('témoin divergent')
        if ident=='E01':plots(out,w,rows)
        print(ident,'done',flush=True)
    with open(out/'synthese.csv','w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=summary[0]);wr.writeheader();wr.writerows(summary)
    replay=all((out/'E01'/f'{n}.csv').read_bytes()==(out/'F01_repetition'/f'{n}.csv').read_bytes() for n in NAMES)
    (out/'verification.json').write_text(json.dumps(dict(repetition_identique=replay,temoins_identiques=True,experiences=len(configs),robot_runs=len(summary),samples=sum(a['samples'] for a in summary),max_balance_error_J=max(a['max_balance_error_J'] for a in summary)),indent=2))
if __name__=='__main__':main()