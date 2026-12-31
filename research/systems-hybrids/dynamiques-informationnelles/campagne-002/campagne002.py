"""Campagne 002 — ville unique, trajectoires longues, trafic exogène mobile.
Direction scientifique : Ir Gilbert BEMWIZ.
Exécution : python campagne002.py --out resultats
"""
import argparse, csv, json, math, random, heapq, pathlib, hashlib, time
from dataclasses import asdict
import numpy as np
from moteur import Robot, M, NAMES, COLORS, edge, wrap
M.Emax=600000.; M.E0=450000.
P=pathlib.Path
N=21; SP=18.; R_CONTACT=.85; SENSOR=15.; TRAFFIC_SPEED=1.8
GOALS=[(19,18),(1,18),(18,2),(2,2),(19,10),(10,19),(1,10),(10,1)]
START=(1,1)
class City:
    def __init__(self):
        rng=random.Random(20261231)
        self.nodes=[(i,j) for i in range(N) for j in range(N)]
        self.xy={n:np.array(n,dtype=float)*SP for n in self.nodes}
        self.z={n:float(12*math.exp(-((n[0]-7)**2+(n[1]-12)**2)/28)+8*math.exp(-((n[0]-16)**2+(n[1]-5)**2)/22)+1.5*math.sin(n[0]/3)*math.sin(n[1]/4)) for n in self.nodes}
        self.adj={n:[] for n in self.nodes};self.links={};self.signals=set();self.level=4; self.start=START; self.goal=GOALS[0]
        for a in self.nodes:
            if (a[0]+2*a[1])%7==0:self.signals.add(a)
            for b in [(a[0]+1,a[1]),(a[0],a[1]+1)]:
                if b not in self.xy:continue
                # All horizontals and selected vertical corridors ensure connectedness.
                if a[0]==b[0] and a[0]%4!=0 and rng.random()<.22:continue
                if a[1]==b[1] and a[1]%5!=0 and a[0]%4!=0 and rng.random()<.09:continue
                L=math.hypot(SP,self.z[b]-self.z[a]);q=rng.random()
                drag=3.2 if q<.18 else (1.9 if q<.38 else .9)
                limit=.9 if q<.18 else (1.4 if q<.38 else 2.0)
                self.links[edge(a,b)]=(L,drag,limit);self.adj[a].append(b);self.adj[b].append(a)
        self.gates=set(rng.sample(list(self.links),44))
        assert len(self.reachable())==len(self.nodes)
    def reachable(self):
        seen={START};stack=[START]
        while stack:
            for b in self.adj[stack.pop()]:
                if b not in seen:seen.add(b);stack.append(b)
        return seen
    def red(self,n,t):return n in self.signals and (t+3*n[0]+5*n[1])%27<9
    def closed(self,a,b,t):return edge(a,b) in self.gates and (t+13*a[0]+13*b[0]+17*a[1]+17*b[1])%170<55
    def cost(self,a,b,kind,learn):
        L,c,lim=self.links[edge(a,b)]
        if kind=='Safe':return L*(1+.20*c+5*abs(self.z[b]-self.z[a])/L)+(6 if b in self.signals else 0)
        if kind=='JERPAT-9':return learn.get(edge(a,b),L/lim+0.6*c*L)
        return L
    def path(self,a,kind,learn,goal,t):
        pq=[(0.,a)];best={a:0.};parent={}
        while pq:
            d,n=heapq.heappop(pq)
            if d!=best[n]:continue
            if n==goal:
                path=[]
                while n!=a:path.append(n);n=parent[n]
                return path[::-1]
            for v in self.adj[n]:
                cost=self.cost(n,v,kind,learn)
                if kind in ('Safe','JERPAT-9') and self.closed(n,v,t):cost+=40
                nd=d+cost
                if nd<best.get(v,float('inf')):best[v]=nd;parent[v]=n;heapq.heappush(pq,(nd,v))
        raise RuntimeError('No path')
class Traffic:
    """Continuous piecewise-linear prescribed vehicles. External actuators maintain motion;
    no back-reaction on traffic. Same trajectory in all independent robot worlds."""
    def __init__(self,w,seed,dt,T,count=70):
        rng=random.Random(seed);steps=round(T/dt)+1
        self.p=np.empty((steps,count,2),np.float32);self.v=np.empty_like(self.p)
        self.seed=seed;self.count=count
        for k in range(count):
            a=rng.choice([n for n in w.nodes if n!=START]);prev=None;idx=0
            while idx<steps:
                opts=[b for b in w.adj[a] if b!=prev] or w.adj[a]
                b=rng.choice(opts);speed=rng.uniform(.9,2.5)
                d=w.xy[b]-w.xy[a];duration=SP/speed;nk=max(1,round(duration/dt))
                # One vehicle trajectory is continuous at the joins of successive segments.
                end=min(steps,idx+nk);u=np.arange(end-idx)/nk
                self.p[idx:end,k]=w.xy[a]+u[:,None]*d
                self.v[idx:end,k]=d/(nk*dt)
                idx=end;prev,a=a,b
                if idx<steps and rng.random()<.22:
                    end=min(steps,idx+round(rng.uniform(1,8)/dt))
                    self.p[idx:end,k]=w.xy[a];self.v[idx:end,k]=0;idx=end
class Mobile(Robot):
    def __init__(self,w,name,seed,dt,traffic):
        super().__init__(w,name,seed,dt)
        self.traffic=traffic;self.mission=0;self.completed=0;self.contacts=0
        self.contact_energy=0.;self.contact_diss=0.;self.contact_external=0.;self.constraint_correction=0.;self.contact_ids=set()
        self.events=[];self.step_i=0;self.nearest=999.;self.sensing_brake=False;self.wait_time=0.;self.sensed_count=0;self.red_wait=0.;self.gate_wait=0.;self.traffic_wait=0.
    def total(self):
        return super().total()-getattr(self,'contact_energy',0.)-getattr(self,'constraint_correction',0.)
    @property
    def goal(self):return GOALS[self.mission%len(GOALS)]
    def choose(self):
        w=self.w;a=self.node;opts=w.adj[a];path=w.path(a,self.name,self.learn,self.goal,self.t);best=path[0]
        if self.name=='Erratique' and self.rng.random()<.23:
            return self.rng.choices(opts,weights=[1/(1+self.visits.get(n,0)) for n in opts])[0]
        if self.name=='Explorer':
            # Exploration with destination progress; novelty can justify a bounded detour.
            return min(opts,key=lambda n:abs(n[0]-self.goal[0])+abs(n[1]-self.goal[1])+1.5*min(self.visits.get(n,0),4))
        return best
    def perceive(self,h,remaining):
        pos=np.array(self.pose()[:2]);pp=self.traffic.p[self.step_i];vv=self.traffic.v[self.step_i]
        rel=pp-pos;dist=np.hypot(rel[:,0],rel[:,1]);self.nearest=float(dist.min());self.sensed_count=int(np.sum(dist<=SENSOR))
        forward=rel@h;cross=np.abs(rel[:,0]*h[1]-rel[:,1]*h[0]);approach=self.v-vv@h
        # predicted nearest approach in next few seconds under locally constant velocities
        rv=vv-self.v*h;tz=np.clip(-np.sum(rel*rv,axis=1)/np.maximum(np.sum(rv*rv,axis=1),1e-8),0,4)
        miss=np.linalg.norm(rel+tz[:,None]*rv,axis=1)
        gap=dist-R_CONTACT
        horizon=3.8 if self.name=='Safe' else (2.8 if self.name=='JERPAT-9' else 1.75)
        danger=(dist<SENSOR)&(forward>-.3)&(((miss<R_CONTACT+.25)&(tz<horizon))|((cross<1.05)&(forward<max(2.,self.v*horizon+1.))))
        self.sensing_brake=bool(np.any(danger))
        if not self.sensing_brake:return float('inf')
        return max(0.,min(float(np.sqrt(2*1.05*max(0.,float(np.min(gap[danger]))-.6))),float(np.max([0.,float(np.min((vv@h)[danger]))]))))
    def collide(self):
        pos=np.array(self.pose()[:2]);pp=self.traffic.p[self.step_i+1];vv=self.traffic.v[self.step_i+1]
        rel=pos-pp;d=np.linalg.norm(rel,axis=1);hits=set(np.where(d<R_CONTACT)[0].tolist())
        if self.dest is not None and self.mode=='drive':
            h=(self.w.xy[self.dest]-self.w.xy[self.node])/SP;L=self.w.links[edge(self.node,self.dest)][0];horizontal_ratio=SP/L
        else:h=np.zeros(2);horizontal_ratio=0.
        for k in sorted(hits):
            if k not in self.contact_ids:
                self.contacts+=1;self.events.append(dict(t_s=self.t+self.dt,event='contact',vehicle=k,mission=self.mission,x_m=float(pos[0]),y_m=float(pos[1]),speed_m_s=self.v))
            if d[k]<1e-9:continue
            n=rel[k]/d[k];a=float(h@n)*horizontal_ratio
            # Frictionless normal impulse on constrained mobile against prescribed moving obstacle.
            vr=a*self.v-float(vv[k]@n)
            if vr<0 and abs(a)>.15 and self.mode=='drive':
                impulse=-(1+.05)*vr*M.mass/(a*a)
                delta=impulse*a/M.mass
                # avoid excessive reaction at grazing contact; no impulse if constraint cannot support it
                if abs(delta)>5:continue
                old=self.v;self.v+=delta;change=.5*M.mass*(self.v*self.v-old*old)
                self.contact_energy+=change
                work=impulse*float(vv[k]@n);self.contact_external+=work
                self.contact_diss+=max(0.,work-change)
        self.contact_ids=hits
    def step(self):
        dt=self.dt;w=self.w;self.sensing_brake=False
        if self.mode=='choose':
            if self.node==self.goal:
                self.completed+=1;self.events.append(dict(t_s=self.t,event='destination',vehicle=-1,mission=self.mission,x_m=float(w.xy[self.node][0]),y_m=float(w.xy[self.node][1]),speed_m_s=0.))
                self.mission+=1
            self.dest=self.choose();delta=w.xy[self.dest]-w.xy[self.node];self.target=math.atan2(delta[1],delta[0]);self.mode='turn'
        if self.mode=='turn':
            err=wrap(self.target-self.theta)
            if abs(err)<1e-9:self.theta=self.target;self.mode='wait'
            else:
                sign=1 if err>0 else -1
                q,ds,hit=self.physics(dt,self.omega*sign,min(1.6,math.sqrt(2*2.5*abs(err))),.18,0.,abs(err),True)
                self.omega=q*sign;self.theta=wrap(self.theta+sign*ds)
                if hit:self.theta=self.target;self.omega=0.;self.mode='wait'
                self.collide();self.t+=dt;self.step_i+=1;return
        if self.mode=='wait':
            red=w.red(self.node,self.t);closed=w.closed(self.node,self.dest,self.t)
            h=(w.xy[self.dest]-w.xy[self.node])/SP
            limit=self.perceive(h,SP)
            if not red and not closed and limit>0:
                self.mode='drive';self.s=0.;self.depart_t=self.t;self.depart_E=self.E
            else:
                self.wait_time+=dt;self.red_wait+=dt*red;self.gate_wait+=dt*closed;self.traffic_wait+=dt*self.sensing_brake
        if self.mode=='drive':
            L,drag,limit=w.links[edge(self.node,self.dest)];slope=(w.z[self.dest]-w.z[self.node])/L
            h=(w.xy[self.dest]-w.xy[self.node])/SP
            ref=min(limit,math.sqrt(max(0,2*1.25*(L-self.s))),self.perceive(h,L-self.s))
            if self.name=='Safe':ref=min(ref,1.35)
            if self.sensing_brake:self.traffic_wait+=dt
            old_s=self.s
            self.v,ds,hit=self.physics(dt,self.v,ref,drag,M.m*M.g*slope,L-self.s,False)
            self.s+=ds;self.distance+=abs(ds)
            if self.s<0:
                # Explicit endpoint constraint: remove remaining kinetic energy, record numerical position correction.
                correction=M.m*M.g*slope*(-self.s);self.constraint_correction+=correction
                self.s=0.;self.stoploss+=.5*M.mass*self.v*self.v;self.v=0.
            if hit:
                elapsed=self.t+dt-self.depart_t;key=edge(self.node,self.dest)
                self.learn[key]=.6*self.learn.get(key,L/limit+.6*drag*L)+.4*(elapsed+max(0,self.depart_E-self.E)/30)
                self.node=self.dest;self.visits[self.node]=self.visits.get(self.node,0)+1;self.dest=None;self.mode='choose';self.s=0.
        else:
            self.last={k:0. for k in self.last};self.last['Qdot']=self.thermal(dt,0.)
        self.collide();self.t+=dt;self.step_i+=1
    def row(self):
        r=super().row();p=np.array(self.pose()[:2]);dist=np.linalg.norm(self.traffic.p[self.step_i]-p,axis=1)
        r.update(mission=self.mission,completed_destinations=self.completed,goal=str(self.goal),contacts=self.contacts,nearest_traffic_m=float(dist.min()),traffic_in_sensor=int(np.sum(dist<=SENSOR)),traffic_brake=int(self.sensing_brake),traffic_wait_s=self.traffic_wait,red_wait_s=self.red_wait,closure_wait_s=self.gate_wait,contact_delta_kinetic_J=self.contact_energy,obstacle_work_J=self.contact_external,contact_dissipation_J=self.contact_diss,numerical_constraint_J=self.constraint_correction,traffic_overlap_count=len(self.contact_ids))
        return r
def write_csv(path,rows):
    if not rows:return
    with open(path,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def simulate(w,tr,name,seed,dt,T,out=None,sample=.5):
    r=Mobile(w,name,seed,dt,tr);rows=[r.row()];stride=round(sample/dt)
    for i in range(round(T/dt)):
        r.step()
        if (i+1)%stride==0:rows.append(r.row())
    if out:
        write_csv(out/f'{name}.csv',rows)
        write_csv(out/f'{name}_events.csv',r.events or [dict(t_s='',event='none',vehicle='',mission='',x_m='',y_m='',speed_m_s='')])
    return r,rows
def qualify(w):
    tests=[]
    def check(name,value,tol,passed):tests.append(dict(test=name,value=value,tolerance=tol,passed=bool(passed)))
    check('connectivité',len(w.reachable()),N*N,len(w.reachable())==N*N)
    dt=.05;T=120;tr=Traffic(w,901,dt,T,25)
    a,A=simulate(w,tr,'Short',901,dt,T);b,B=simulate(w,tr,'Long',901,dt,T)
    check('témoin exact Short/Long',A==B,'égalité',A==B)
    check('bilan énergétique',max(abs(z['energy_balance_residual_J']) for z in A),.01,max(abs(z['energy_balance_residual_J']) for z in A)<.01)
    check('batterie positive',min(z['battery_J'] for z in A),'>0',min(z['battery_J'] for z in A)>0)
    check('identité moteur CC',max(abs(z['power_electric_W']-z['power_mechanical_W']-z['power_joule_W']) for z in A),1e-8,max(abs(z['power_electric_W']-z['power_mechanical_W']-z['power_joule_W']) for z in A)<1e-8)
    check('temps des observations',len(A),241,len(A)==241 and abs(A[-1]['t_s']-T)<1e-7)
    tr2=Traffic(w,901,.025,T,25);c,C=simulate(w,tr2,'Short',901,.025,T)
    # Traffic trajectories themselves discretize time; compare both scenarios approximately.
    check('convergence distance 120 s',abs(a.distance-c.distance),5,abs(a.distance-c.distance)<5)
    check('convergence énergie 120 s',abs(a.E-c.E),250,abs(a.E-c.E)<250)
    # Analytic collision test: positive incident velocity on motionless normal plane.
    q=1.7;vwall=.4;e=.05;m=M.mass;j=(1+e)*m*(q-vwall);qp=q-j/m
    W=-j*vwall;loss=W-.5*m*(qp*qp-q*q)
    check('impact : bilan et restitution',abs(loss-.5*m*(1-e*e)*(q-vwall)**2),1e-10,abs(loss-.5*m*(1-e*e)*(q-vwall)**2)<1e-10)
    # Exercise actual handler on a controlled head-on contact.
    r=Mobile(w,'Short',901,dt,tr);r.dest=w.adj[START][0];r.mode='drive';r.s=6.;r.v=1.7
    h=(w.xy[r.dest]-w.xy[r.node])/SP
    fake=type('TrafficTest',(),{})();fake.p=np.array([[r.pose()[:2]],[np.array(r.pose()[:2])+.7*h]])
    fake.v=np.array([[np.zeros(2)],[-.4*h]])
    r.traffic=fake;r.collide()
    check('contact moteur exécuté',r.contacts,1,r.contacts==1 and r.v<0 and r.contact_diss>0 and abs(r.contact_external-r.contact_energy-r.contact_diss)<1e-8)
    check('trafic continu par pas',float(np.max(np.linalg.norm(np.diff(tr.p,axis=0),axis=2))),.14,np.max(np.linalg.norm(np.diff(tr.p,axis=0),axis=2))<.14)
    r=Mobile(w,'Short',901,dt,tr); q,ds,_=r.physics(dt,0.,1.,.18,0.,math.pi,True)
    check('rotation sous couple',q,'>0',q>0 and ds>0)
    check('température',max(z['temperature_K'] for z in A),'>293.15',max(z['temperature_K'] for z in A)>293.15)
    return tests
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default='resultats');ap.add_argument('--duration',type=float,default=3600);ap.add_argument('--dt',type=float,default=.05);ap.add_argument('--seeds',type=int,nargs='+',default=[901,1901]);ap.add_argument('--traffic',type=int,default=70);ap.add_argument('--qualify-only',action='store_true');args=ap.parse_args()
    out=P(args.out);out.mkdir(parents=True,exist_ok=True);w=City();tests=qualify(w)
    (out/'qualification.json').write_text(json.dumps(tests,indent=2,ensure_ascii=False))
    print(tests,flush=True)
    if args.qualify_only:return
    if not all(t['passed'] for t in tests):raise SystemExit('Qualification refusée')
    cfg=dict(duration_s=args.duration,dt_s=args.dt,observation_s=.5,seeds=args.seeds,traffic=args.traffic,grid=N,spacing_m=SP,missions=GOALS,start=START,material=asdict(M),sensor_m=SENSOR,contact_radius_m=R_CONTACT,city_seed=20261231)
    (out/'configuration.json').write_text(json.dumps(cfg,indent=2))
    city=dict(nodes=[dict(node=n,x_m=w.xy[n][0],y_m=w.xy[n][1],z_m=w.z[n],signal=n in w.signals) for n in w.nodes],edges=[dict(a=a,b=b,length_m=v[0],drag_N_s_m=v[1],speed_limit_m_s=v[2],gate=(a,b) in w.gates) for (a,b),v in w.links.items()])
    (out/'ville.json').write_text(json.dumps(city,indent=2))
    summaries=[]
    for seed in args.seeds:
        folder=out/f'graine_{seed}';folder.mkdir(exist_ok=True);tr=Traffic(w,seed,args.dt,args.duration,args.traffic)
        # Store traffic sampled exactly at observations for replay.
        np.savez_compressed(folder/'trafic.npz',t_s=np.arange(0,len(tr.p),round(.5/args.dt))*args.dt,position_m=tr.p[::round(.5/args.dt)],velocity_m_s=tr.v[::round(.5/args.dt)])
        witness=None
        for name in NAMES:
            r,A=simulate(w,tr,name,seed,args.dt,args.duration,folder)
            if name=='Short':witness=A
            if name=='Long' and A!=witness:raise RuntimeError('Witness mismatch')
            row=A[-1];summary=dict(seed=seed,robot=name,observations=len(A),duration_s=args.duration,distance_m=r.distance,destinations=r.completed,contacts=r.contacts,traffic_wait_s=r.traffic_wait,red_wait_s=r.red_wait,closure_wait_s=r.gate_wait,net_battery_J=M.E0-r.E,gross_draw_J=r.draw,regenerated_J=r.regen,joule_J=r.joule,drag_J=r.diss,peak_temperature_K=max(x['temperature_K'] for x in A),max_abs_balance_J=max(abs(x['energy_balance_residual_J']) for x in A),contact_external_J=r.contact_external,contact_dissipation_J=r.contact_diss,numerical_constraint_J=r.constraint_correction,max_speed_m_s=max(x['velocity_m_s'] for x in A),unique_nodes=len(r.visits))
            summaries.append(summary);write_csv(out/'synthese.csv',summaries);print(summary,flush=True)
    print('Terminé',flush=True)
if __name__=='__main__':main()
