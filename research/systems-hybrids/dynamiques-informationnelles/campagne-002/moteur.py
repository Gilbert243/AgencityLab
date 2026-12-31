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
