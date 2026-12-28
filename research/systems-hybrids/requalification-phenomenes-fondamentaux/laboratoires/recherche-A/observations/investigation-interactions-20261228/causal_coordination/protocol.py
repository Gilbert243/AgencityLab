import json,random
from pathlib import Path
# Contexts fixed before solving. All included, not selected by result.
def ctx(id,cohort,K,start,worlds,tola,B,tolb,delta):
 return dict(id=id,cohort=cohort,K=K,start=start,worlds=[dict(perm=p,f=f) for p,f in worlds],tolA=tola,B=B,tolB=tolb,delta=delta)
p1=[(0,1),(1,1)]
p12=[(0,1),(1,1),(0,2),(1,2)]
ex=[
(3,[1,1],p1,'1/10','2/5','1/30','0'),
(3,[1,1],p1,'1/10','2/5','1/30','1/4'),
(3,[1,1],p1,'1/5','2/5','1/15','1/4'),
(3,[1,1],p1,'0','2/5','1/30','0'),
(3,[1,1],[(0,1)],'1/10','2/5','1/30','0'),
(3,[1,1],p12,'1/10','2/5','1/30','0'),
(3,[1,1],p12,'1/5','2/5','1/15','0'),
(4,[2,1],p1,'1/10','2/5','1/30','0'),
(4,[1,2],p12,'1/10','1/2','1/15','0'),
(4,[2,2],p1,'1/10','1/2','1/15','0'),
(3,[1,1],p12,'1/10','3/5','1/15','0'),
(3,[1,1],[(0,1),(1,2)],'1/10','1/3','1/30','0'),
]
rng=random.Random(2026122905)
hold=[]
for _ in range(12):
 K=rng.choice([3,4]); start=[rng.randrange(1,K),rng.randrange(1,K)]
 universe=[(p,f) for p in (0,1) for f in (1,2)]
 mask=rng.randrange(1,16); ws=[w for i,w in enumerate(universe) if mask&(1<<i)]
 hold.append((K,start,ws,rng.choice(['1/20','1/10','1/5']),rng.choice(['1/4','1/3','2/5','1/2','3/5']),rng.choice(['1/30','1/15','1/10']),rng.choice(['0','1/4'])))
contexts=[ctx('e'+str(i),'exploration',*row) for i,row in enumerate(ex)]+[ctx('c'+str(i),'confirmation',*row) for i,row in enumerate(hold)]
# Every value is a model budget, not an energetic measurement; setup is paid at t=0.
# Cost C = synthetic actuator + sensor + fixed setup units, no physical commensurability inferred.
def R(id,H,C,W,R,I,L,P=10000,S=5000):
 return dict(id=id,H=H,C=C,W=W,R=R,I=I,L=L,P=P,S=S)
resources=[
R('r0',2,2,2,0,0,4),
R('r1',2,3,2,1,4,8),
R('r2',3,3,2,1,4,8),
R('r3',3,4,2,2,8,12),
R('r4',4,5,3,2,8,12),
R('r5',4,6,4,2,8,12),
R('r6',3,4,2,2,8,2), # r3 except controller records
R('r7',3,4,2,2,8,12,P=12,S=12), # r3 except compile cap
R('r8',3,4,2,2,8,8), # r3 except controller records, intermediate
]
orgs=[dict(id='serial',couple=False,setup_time=0,setup_cost=0),
dict(id='coupled_ideal',couple=True,setup_time=0,setup_cost=0),
dict(id='coupled_setup1',couple=True,setup_time=1,setup_cost=1),
dict(id='coupled_setup2',couple=True,setup_time=1,setup_cost=2)]
sensors=[
dict(id='none',diagnose=False,feedback=None,snapshot=False),
dict(id='diagnose',diagnose=True,feedback=None,snapshot=False),
dict(id='feedback1',diagnose=False,feedback=1,snapshot=False),
dict(id='feedback2',diagnose=False,feedback=2,snapshot=False),
dict(id='snapshot',diagnose=False,feedback=None,snapshot=True),
dict(id='both',diagnose=True,feedback=1,snapshot=False)]
P=dict(scope='Exact symbolic civil resistive star, two increment-only actuators; no physical measurements',seed=2026122905,contexts=contexts,resources=resources,orgs=orgs,sensors=sensors,controller='Tree without shared nodes; total record cap L, fixed common encoding for both architectures. No implicit unbounded observation memory. Compile budget P candidate actions examined and S memo states; cap exhaustion UNKNOWN.',robustness='Transient independent box errors around nominal conductances, no drift. Linear-fractional response extrema at endpoints and box corners. Sensor reports exact nominal state or plant parameters; this is not a model of noisy physical sensors.',oracle_cases='All e0-e4 and c0-c3 with r0/r1/r2, org serial/coupled_ideal/setup1, none/diagnose/feedback1; independent per-world successful traces and compatible policy reconstruction may use a 200000-choice cap; abstention counted separately.',planned='Matched organization, setup, sensing, memory, compilation comparisons; no elimination based on success.')
Path('PROTOCOLE.json').write_text(json.dumps(P,indent=2)+'\n')
