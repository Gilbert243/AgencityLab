/* A3 independent resistor-star lab; JS ES module, node >=18. No dependency.
   All inputs synthetic; conductance grid unit arbitrary; no Joule claims. */
const abs=x=>x<0n?-x:x;
const key=p=>p.join(',');
const sum=(p,f)=>p[0]+p[1]+f;
const frac=(p,f,k)=>[p[k],sum(p,f)];
const err=(p,f,k,t)=>{const [num,den]=frac(p,f,k);return [num*t[1]-t[0]*den,den*t[1]];};
const ok=(p,f,k,t,tol)=>{const [n,d]=err(p,f,k,t);return abs(BigInt(n))*BigInt(tol[1])<=BigInt(d)*BigInt(tol[0]);};
const loss=(p,f,k,t)=>{const [n,d]=err(p,f,k,t);return .5*(n/d)**2;};
const grad=(p,f,k,t)=>{const z=sum(p,f),v=p[k]/z,r=v-t[0]/t[1];return [0,1].map(j=>r*((j===k?1:0)-v)/z);};
function points(c){const out=[];for(let x=1;x<=c.K;x++)for(let y=1;y<=c.K;y++)out.push([x,y]);return out;}
function edges(c,p){const out=[];for(let j=0;j<2;j++)for(let d of [-1,1]){
 if(c.fixed===j || (c.upOnly && d<0))continue;
 const t=p.slice();t[j]+=d;if(t[j]>=1&&t[j]<=c.K)out.push({p:t,j,d});
}return out;}
const satA=(c,p)=>ok(p,c.f,0,c.A,c.tolA),satB=(c,p)=>ok(p,c.f,1,c.B,c.tolB);
const joint=(c,p)=>satA(c,p)&&satB(c,p);
function bfs(c,continuous){
 const q=[c.start],seen=new Set([key(c.start)]),dist=new Map([[key(c.start),0]]),parents=new Map(),nodes=new Map([[key(c.start),c.start]]);
 let visited=0,tests=0,hit=null,hitKey=null;
 while(q.length){const p=q.shift();visited++;if(joint(c,p)&&hit===null){hit=dist.get(key(p));hitKey=key(p);}
 for(const e of edges(c,p)){tests++;const h=key(e.p);
 if(continuous&&!satA(c,e.p))continue;if(!seen.has(h)){seen.add(h);dist.set(h,dist.get(key(p))+1);parents.set(h,key(p));nodes.set(h,e.p);q.push(e.p);}}}
 const path=[];for(let k=hitKey;k!=null;k=parents.get(k))path.unshift(nodes.get(k));if(hit!==null&&(path.length!==hit+1||!joint(c,path.at(-1))))throw Error('path');return {count:seen.size,minWrites:hit,visited,edgeTests:tests,path};
}
// independent closure by Boolean transitive matrix rows; no BFS or shared edges generator.
function closure(c,continuous){
 const ps=points(c);let r=ps.map(p=>key(p)===key(c.start));let changed=true,depth=0,minWrites=joint(c,c.start)?0:null;
 while(changed){changed=false;const n=r.slice();for(let i=0;i<ps.length;i++)if(r[i])for(let j=0;j<ps.length;j++){
  if(n[j]||(continuous&&!satA(c,ps[j])))continue;
  const dx=ps[j][0]-ps[i][0],dy=ps[j][1]-ps[i][1];
  if(Math.abs(dx)+Math.abs(dy)!==1||(c.fixed===0&&dx!==0)||(c.fixed===1&&dy!==0)||(c.upOnly&&(dx<0||dy<0)))continue;
  n[j]=true;changed=true;
 }r=n;depth++;if(minWrites===null&&ps.some((p,j)=>r[j]&&joint(c,p)))minWrites=depth;}
 return {count:r.filter(Boolean).length,can:ps.some((p,j)=>r[j]&&joint(c,p)),minWrites};
}
function oracle(c){const ps=points(c),O0=ps.filter(p=>joint(c,p)).length;return {O0,staticA:ps.filter(p=>satA(c,p)).length,staticB:ps.filter(p=>satB(c,p)).length,O1terminal:bfs(c,false),O1continuous:bfs(c,true)};}
// Strategies compare on exactly identical legal one-coordinate writes and horizon.
// 'gradient' and 'threshold': local linearized steepest coordinate; strict actual loss descent;
// 'anchor': same B loss plus quadratic distance from start (requires 2 retained coordinates);
// 'projection': B descent restricted to A-feasible neighboring states (requires prior A);
// 'joint': descent total A+B (requires prior A);
// 'localVoltage': edge update signal (v-target)*(Vedge-v), no divide by G.
// It uses a broadcast error and local voltage drops, is NOT EP/CL/AL.
function policy(c,mode,{tau=.008,lambda=.006,limit=100}={}){
 let p=c.start.slice(),path=[p],oldChecks=0,newChecks=0,gradCalls=0,writes=0,stop='limit';
 const knowA=mode==='projection'||mode==='joint';
 const L=(x)=>{newChecks++;let v=loss(x,c.f,1,c.B);
 if(mode==='joint'){oldChecks++;v+=loss(x,c.f,0,c.A);}
 if(mode==='anchor')v+=.5*lambda*((x[0]-c.start[0])**2+(x[1]-c.start[1])**2);
 return v;};
 const fB=(x)=>{newChecks++;return satB(c,x);};
 for(let t=0;t<limit;t++){
  if(fB(p)&&(!knowA||(oldChecks++,satA(c,p)))){stop='accepted';break;}
  const z=sum(p,c.f),g=grad(p,c.f,1,c.B);newChecks++;gradCalls++;
  if(mode==='localVoltage')for(let j=0;j<2;j++)g[j]*=z;
  if(mode==='anchor')for(let j=0;j<2;j++)g[j]+=lambda*(p[j]-c.start[j]);
  if(mode==='joint'){const ga=grad(p,c.f,0,c.A);oldChecks++;gradCalls++;for(let j=0;j<2;j++)g[j]+=ga[j];}
  const current=L(p),choices=edges(c,p).filter(e=>g[e.j]*e.d<0&&(mode!=='threshold'||Math.abs(g[e.j])>=tau)).sort((a,e)=>g[a.j]*a.d-g[e.j]*e.d||a.j-e.j||a.d-e.d);
  let found=false;for(const e of choices){
   if(mode==='projection'){oldChecks++;if(!satA(c,e.p))continue;}
   if(L(e.p)<current-1e-14){p=e.p;path.push(p);writes++;found=true;break;}
  }if(!found){stop='no-strict-descent';break;}
 }
 // Posthoc independent evaluator; A checks here not counted as policy access.
 return {mode,states:path,B:satB(c,p),Aterminal:satA(c,p),Acontinuous:path.every(x=>satA(c,x)),joint:joint(c,p),writes,oldChecks,newChecks,gradCalls,retainedStartCoordinates:mode==='anchor'?2:0,stop};
}
function valid(c){if(!satA(c,c.start))throw Error('A start');}
function mk(id,K,f,start,target,tolA,tolB,fixed=-1,upOnly=false){return {id,K,f,start,A:frac(start,f,0),B:frac(target,f,1),tolA,tolB,fixed,upOnly,target};}
const controls=[
 mk('identity',4,1,[2,2],[2,2],[0,1],[0,1]),
 mk('continuous-block',4,1,[2,1],[3,2],[0,1],[0,1]),
 mk('joint-accessible',4,1,[2,1],[3,2],[1,10],[0,1]),
 mk('lock-block',4,1,[2,1],[3,2],[0,1],[0,1],0),
 {...mk('incompatible',4,1,[2,1],[3,2],[0,1],[0,1]),B:[2,3]},
 mk('irreversible',4,1,[4,3],[2,1],[0,1],[0,1],-1,true)
];
let seed=0x1268af4;function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return Math.floor(seed*n/0x100000000);}
function corpus(n,phase,K0){
 const out=[];for(let i=0;i<n;i++){
 const K=K0+rng(3),f=1+rng(3),w=[1+rng(K),1+rng(K)],start=[1+rng(K),1+rng(K)];
 const c=mk(phase+i,K,f,start,w,[1,20],[1,40]);
 c.A=frac(w,f,0); // common exact witness w. Rechoose start from all A-feasible states.
 const ps=points(c).filter(p=>satA(c,p));const need=ps.filter(p=>!satB(c,p));c.start=(need.length?need:ps)[rng((need.length?need:ps).length)];
 c.fixed=(i%5===1)?0:(i%5===2)?1:-1;c.upOnly=i%7===3;
 out.push(c);
 }return out;
}
const calibration=corpus(24,'calibration-',4),holdout=corpus(48,'holdout-',6),all=[...controls,...calibration,...holdout];
let oracleChecks=0,kclChecks=0,gradientChecks=0,maxKcl=0,maxGrad=0,continuityChecks=0,maxNumericErr=0;
for(const c of all){valid(c);const o=oracle(c);for(const [continuous,a] of [[false,o.O1terminal],[true,o.O1continuous]]){const d=closure(c,continuous);if(d.count!==a.count||d.can!==(a.minWrites!==null)||d.minWrites!==a.minWrites)throw Error('oracle mismatch '+c.id);if(a.minWrites!==null){if(key(a.path[0])!==key(c.start)||!joint(c,a.path.at(-1))||a.path.length!==a.minWrites+1)throw Error('invalid path');for(let k=1;k<a.path.length;k++){if(!edges(c,a.path[k-1]).some(e=>key(e.p)===key(a.path[k])))throw Error('illegal path');if(continuous&&!satA(c,a.path[k]))throw Error('trajectory');}}oracleChecks++;}
 for(const p of points(c)){for(const k of [0,1]){const z=sum(p,c.f),v=p[k]/z,V=[k===0?1:0,k===1?1:0,0],I=p[0]*(V[0]-v)+p[1]*(V[1]-v)-c.f*v;maxKcl=Math.max(maxKcl,Math.abs(I));if(Math.abs(I)>1e-12)throw Error('KCL');kclChecks++;
 const target=k?c.B:c.A,calc=grad(p,c.f,k,target),h=1e-5;
 for(let j=0;j<2;j++){const q=p.slice(),r=p.slice();q[j]+=h;r[j]-=h;const df=(loss(q,c.f,k,target)-loss(r,c.f,k,target))/(2*h);maxGrad=Math.max(maxGrad,Math.abs(df-calc[j]));if(Math.abs(df-calc[j])>1e-9)throw Error('gradient');gradientChecks++;}
 const [n,d]=err(p,c.f,k,target),numeric=v-target[0]/target[1];maxNumericErr=Math.max(maxNumericErr,Math.abs(n/d-numeric));
 }
 for(const e of edges(c,p)){if(satA(c,p)&&satA(c,e.p))for(let j=1;j<8;j++){const q=p.map((x,i)=>8*x+j*(e.p[i]-x)),f8=8*c.f;if(!ok(q,f8,0,c.A,c.tolA))throw Error('edge feasibility');continuityChecks++;}}
 }}
const candidates=[.001,.004,.008,.016,.032],anchors=[.0005,.002,.006,.02,.08];const select=(mode,vals,n)=>{const rows=vals.map(v=>{const a=calibration.filter(c=>!satB(c,c.start)).map(c=>policy(c,mode,{[n]:v}));return {v,joint:a.filter(x=>x.joint).length,B:a.filter(x=>x.B).length,writes:a.reduce((s,x)=>s+x.writes,0)};});rows.sort((x,y)=>y.joint-x.joint||y.B-x.B||x.writes-y.writes||x.v-y.v);return rows;};
const tc=select('threshold',candidates,'tau'),ac=select('anchor',anchors,'lambda'),opts={tau:tc[0].v,lambda:ac[0].v};
const modes=['gradient','threshold','anchor','projection','joint','localVoltage'];
const rows=all.map(c=>({config:c,oracle:oracle(c),results:modes.map(m=>policy(c,m,opts))}));
function aggregate(rs){const eligible=rs.filter(x=>!satB(x.config,x.config.start)),o=eligible.map(x=>x.oracle);
 return {n:rs.length,needB:eligible.length,feasible:o.filter(x=>x.O0>0).length,terminalAccessible:o.filter(x=>x.O1terminal.minWrites!==null).length,continuousAccessible:o.filter(x=>x.O1continuous.minWrites!==null).length,methods:modes.map(mode=>{const xs=eligible.flatMap(r=>r.results.filter(x=>x.mode===mode));return {mode,B:xs.filter(x=>x.B).length,joint:xs.filter(x=>x.joint).length,continuousJoint:xs.filter(x=>x.joint&&x.Acontinuous).length,failedWhileOracleContinuous:eligible.filter(r=>r.oracle.O1continuous.minWrites!==null&&!r.results.find(x=>x.mode===mode).joint).length,writes:xs.reduce((s,x)=>s+x.writes,0),oldChecks:xs.reduce((s,x)=>s+x.oldChecks,0),newChecks:xs.reduce((s,x)=>s+x.newChecks,0),gradCalls:xs.reduce((s,x)=>s+x.gradCalls,0)};})};}
const sens=[0,1,2].map(q=>{const rs=holdout.map(c=>{const cc={...c,tolA:[q+1,40]};if(!satA(cc,cc.start))return null;return {config:cc,oracle:oracle(cc),results:modes.map(m=>policy(cc,m,opts))};}).filter(Boolean);return {tolA:[q+1,40],excluded:holdout.length-rs.length,summary:aggregate(rs)};});
const writeBudget=[0,1,2,4,8,16,64].map(H=>({H,terminal:rows.slice(controls.length+calibration.length).filter(r=>!satB(r.config,r.config.start)&&r.oracle.O1terminal.minWrites!==null&&r.oracle.O1terminal.minWrites<=H).length,continuous:rows.slice(controls.length+calibration.length).filter(r=>!satB(r.config,r.config.start)&&r.oracle.O1continuous.minWrites!==null&&r.oracle.O1continuous.minWrites<=H).length}));
const summary={writeBudget,contract:'resistor-star grid v1',seedInitial:0x1268af4,seedFinal:seed,opts,calibrationRank:{threshold:tc,anchor:ac},tests:{oracleChecks,kclChecks,maxKcl,gradientChecks,maxGrad,continuityChecks,maxNumericErr},controls:rows.slice(0,controls.length).map(r=>({id:r.config.id,oracle:r.oracle,results:r.results.map(x=>({mode:x.mode,B:x.B,joint:x.joint,Acontinuous:x.Acontinuous,writes:x.writes,stop:x.stop}))})),calibration:aggregate(rows.slice(controls.length,controls.length+calibration.length)),holdout:aggregate(rows.slice(controls.length+calibration.length)),sensitivity:sens};
if(summary.controls[0].oracle.O0<=0||summary.controls[1].oracle.O1terminal.minWrites===null||summary.controls[1].oracle.O1continuous.minWrites!==null||summary.controls[2].oracle.O1continuous.minWrites===null||summary.controls[3].oracle.O1terminal.minWrites!==null||summary.controls[4].oracle.O0!==0||summary.controls[4].oracle.staticA===0||summary.controls[4].oracle.staticB===0||summary.controls[5].oracle.O1terminal.minWrites!==null)throw Error('bad analytic control');
console.log(JSON.stringify({summary,rows},null,2));
