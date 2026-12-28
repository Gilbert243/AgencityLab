// L2 scientific instrument; all inputs synthetic. Node >=18; no dependency.
import {writeFileSync,mkdirSync} from 'node:fs';
import {performance} from 'node:perf_hooks';
import {pathToFileURL} from 'node:url';

const REC=32, COUNT=5, TAG=2, MAX_ROUNDS=24;
const bits=n=>Math.ceil(Math.log2(Math.max(1,n)));
const key=q=>q.join(',');
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const countMask=m=>{let n=0;for(;m;m&=m-1n)n++;return n};
export const points=K=>Array.from({length:K*K},(_,i)=>[1+Math.floor(i/K),1+i%K]);
const idx=(q,K)=>(q[0]-1)*K+q[1]-1;
const flag=i=>1n<<BigInt(i);
const allMask=K=>(1n<<BigInt(K*K))-1n;
export const sat=(q,t)=>{const v=q[0]*t.a[0]+q[1]*t.a[1];return v>=t.lo&&v<=t.hi};
const excess=(q,t)=>Math.max(0,t.lo-q[0]*t.a[0]-q[1]*t.a[1],q[0]*t.a[0]+q[1]*t.a[1]-t.hi);
const material=(q,cap)=>q[0]+q[1]<=cap;
const sameTask=(x,y)=>x.a.join(',')===y.a.join(',')&&x.lo===y.lo&&x.hi===y.hi;
function validate(c){
 if(!Number.isInteger(c.K)||c.K<2||c.K>12||!Array.isArray(c.start)||c.start.length!==2||c.start.some(x=>!Number.isInteger(x)||x<1||x>c.K)||!Array.isArray(c.rounds)||c.rounds.length>MAX_ROUNDS)throw Error('invalid grid or scenario');
 for(const r of c.rounds){let t=r.task;if(!Number.isInteger(r.H)||r.H<0||r.H>24||!Number.isInteger(r.cap)||r.cap<2||r.cap>2*c.K||!Array.isArray(t.a)||t.a.length!==2||t.a.some(x=>!Number.isInteger(x)||x < -8||x>8)||!Number.isInteger(t.lo)||!Number.isInteger(t.hi)||t.lo< -128||t.lo>127||t.hi< -128||t.hi>127||t.lo>t.hi)throw Error('invalid round');}
}
// Reused and narrowed A3 edges(c,p) (blob caf76e..., 7e9befa): same K,
// same coordinate writes. L2 adds resource cap in graph, no resistor physics.
export function edges(c,p){
 const out=[];for(let j=0;j<2;j++)for(let d of [-1,1]){
  if(c.fixed===j || (c.upOnly && d<0))continue;
  const t=p.slice();t[j]+=d;if(t[j]>=1&&t[j]<=c.K)out.push({p:t,j,d});
 }return out;
}
function meter(){return {predicates:0,maskOps:0,edges:0,prepPredicates:0,prepMaskOps:0,policyMaskReads:0,sortComparisons:0,prepSortComparisons:0,materialChecks:0,archiveReadRecords:0,archiveWriteRecords:0,archiveReadMetaBits:0,archiveWriteMetaBits:0,archiveReadBits:0,archiveWriteBits:0,transientBits:0,archiveBits:0}}
function maskTask(K,t,m,prep=false){let z=0n;for(const q of points(K)){m[prep?'prepPredicates':'predicates']++;if(sat(q,t))z|=flag(idx(q,K))}return z}
function recordsMask(K,records,m,prep=false){let z=allMask(K);for(const t of records){z&=maskTask(K,t,m,prep);m[prep?'prepMaskOps':'maskOps']++}return z}
function capMask(K,cap,m){let z=0n;for(const q of points(K)){m.materialChecks++;if(material(q,cap))z|=flag(idx(q,K))}return z}
function bitAt(m,q,K){return (m&flag(idx(q,K)))!==0n;}
function bfsPlan(K,start,cap,H,oldMask,newMask,continuous,m){
 const bit=(mask,q)=>{m.policyMaskReads++;return bitAt(mask,q,K)};
 const legal=q=>{m.materialChecks++;return material(q,cap)};
 if(!legal(start))return {status:'INVALID_MATERIAL_START',path:[start],count:0,best:null};
 if(continuous&&!bit(oldMask,start))return {status:'INVALID_RETAINED_START',path:[start],count:0,best:null};
 let queue=[start],parent=new Map([[key(start),null]]),depth=new Map([[key(start),0]]),byKey=new Map([[key(start),start]]);
 for(let i=0;i<queue.length;i++){let q=queue[i],d=depth.get(key(q));if(d===H)continue;
  for(let e of edges({K},q)){m.edges++;let z=e.p,k=key(z);if(!legal(z)||parent.has(k)||(continuous&&!bit(oldMask,z)))continue;parent.set(k,key(q));byKey.set(k,z);depth.set(k,d+1);queue.push(z)}
 }
 // Lexicographic priority: jointly compatible, new alone, old alone, neither;
 // shortest writes then deterministic coordinate order; no ground-truth history.
 let best=queue.slice().sort((x,y)=>{
  m.sortComparisons++;let rank=q=>2*Number(bit(newMask,q))+Number(bit(oldMask,q));
  return rank(y)-rank(x)||depth.get(key(x))-depth.get(key(y))||idx(x,K)-idx(y,K)
 })[0];let k=key(best),path=[];
 while(k!==null){path.unshift(byKey.get(k));k=parent.get(k)}
 // Logical workspace encoding bound: old/new/material masks; 3 indexed graph
 // stores (queue, predecessor, distance), rank candidate array and result path.
 // Not JS heap, not measured bytes. Parameters/current input separate below.
 m.transientBits=Math.max(m.transientBits,3*K*K+queue.length*(4*bits(K*K+1)+bits(H+1))+path.length*bits(K*K)+REC);
 return {status:'OK',path,count:queue.length,best:bit(oldMask,best)&&bit(newMask,best)?depth.get(key(best)):null};
}
export function oracle(c,old,start,r,continuous){
 if(!Number.isInteger(c.K)||c.K<2||c.K>12||!Number.isInteger(r.H)||r.H<0||r.H>24)return {status:'UNKNOWN',reason:'outside finite-grid qualification'};
 let m=meter(),oldMask=recordsMask(c.K,old,m),newMask=maskTask(c.K,r.task,m),cm=capMask(c.K,r.cap,m),jointMask=oldMask&newMask&cm;
 let plan=bfsPlan(c.K,start,r.cap,r.H,oldMask,newMask,continuous,m);
 return {staticCount:countMask(jointMask),oldCount:countMask(oldMask&cm),newCount:countMask(newMask&cm),status:plan.status==='OK'?(plan.best===null?'NO':'YES'):plan.status,minWrites:plan.best,witness:plan.best===null?null:plan.path,cost:{predicates:m.predicates,edges:m.edges,materialChecks:m.materialChecks,policyMaskReads:m.policyMaskReads,sortComparisons:m.sortComparisons}}
}
// Independent closure: no bitsets, no graph edges helper, no planner.
export function independentOracle(c,old,start,r,continuous){
 let P=points(c.K),pass=(q,t)=>{let v=t.a.reduce((n,a,j)=>n+a*q[j],0);return !(v<t.lo||v>t.hi)},legal=q=>q[0]+q[1]<=r.cap;
 let isOld=q=>old.every(t=>pass(q,t)),isNew=q=>pass(q,r.task);
 const staticCount=P.filter(q=>legal(q)&&isOld(q)&&isNew(q)).length,oldCount=P.filter(q=>legal(q)&&isOld(q)).length,newCount=P.filter(q=>legal(q)&&isNew(q)).length;
 let result={staticCount,oldCount,newCount,status:'NO',minWrites:null};
 if(!legal(start))return {...result,status:'INVALID_MATERIAL_START'};
 if(continuous&&!isOld(start))return {...result,status:'INVALID_RETAINED_START'};
 let reached=new Set([key(start)]),depth=0;
 while(true){
 if(P.some(q=>reached.has(key(q))&&isOld(q)&&isNew(q)))return {...result,status:'YES',minWrites:depth};
 if(depth===r.H)return result;
 let next=new Set(reached);
 for(const u of P)if(reached.has(key(u)))for(const v of P){
 if(Math.abs(u[0]-v[0])+Math.abs(u[1]-v[1])!==1||!legal(v)||(continuous&&!isOld(v)))continue;next.add(key(v))
 }if(next.size===reached.size)return result;reached=next;depth++;
 }
}
function rng(seed){let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n}}
const task=(a,lo,hi=lo)=>({a,lo,hi});
const round=(task,cap=14,H=6)=>({task,cap,H});
function controls(){
 return [
 {id:'C-stable',family:'calibration',regime:'control',K:7,start:[3,4],rounds:[round(task([0,1],4)),round(task([1,1],7)),round(task([0,1],4))]},
 {id:'C-conflict',family:'calibration',regime:'control',K:7,start:[3,4],rounds:[round(task([0,1],4)),round(task([0,1],6))]},
 {id:'C-terminal-only',family:'calibration',regime:'control',K:7,start:[2,2],rounds:[round(task([-1,1],0)),round(task([0,1],3))]},
 {id:'C-horizon',family:'calibration',regime:'control',K:7,start:[1,1],rounds:[round(task([0,1],1)),round(task([1,0],7),14,1)]},
 {id:'C-tolerance',family:'calibration',regime:'control',K:7,start:[3,4],rounds:[round(task([1,1],6,8)),round(task([1,1],8,9)),round(task([1,1],8,8))]},
 {id:'A-stable',family:'allocation',regime:'control',K:7,start:[2,2],rounds:[round(task([1,0],2,7),8),round(task([0,1],2,7),8),round(task([1,1],4,8),8)]},
 {id:'A-material',family:'allocation',regime:'control',K:7,start:[1,1],rounds:[round(task([1,0],3,7),8),round(task([0,1],3,7),5)]},
 {id:'A-invalid-start',family:'allocation',regime:'control',K:7,start:[5,2],rounds:[round(task([1,0],5),9),round(task([0,1],1,7),5)]},
 {id:'A-transfer',family:'allocation',regime:'control',K:7,start:[2,2],rounds:[round(task([1,1],4),8),round(task([1,0],3),8)]}
 ];
}
export function generate(seed,n,family,split){
 const rand=rng(seed),out=[];
 for(let i=0;i<n;i++){let K=5+2*rand(2),start=[1+rand(K),1+rand(K)],latent=start.slice(),regime=['stable','drift','noise','precision'][i%4],rounds=[];
 for(let j=0;j<5;j++){
  let H=[2,4,6,10][rand(4)],cap=2*K;
  if(family==='calibration'){
   // Physical prediction tick = gain_tick*x + offset_grid-(K+1)/2;
   // encoded constraint shifts the observed tick by same public origin.
   if(regime==='drift'&&j>0){latent[0]=1+rand(K);latent[1]=1+rand(K)}
   let x=rand(7)-3,y=x*latent[0]+latent[1],noise=regime==='noise'?rand(3)-1:0,tol=regime==='precision'?4-j:regime==='noise'?1:0;
   rounds.push(round(task([x,1],y+noise-tol,y+noise+tol),cap,H));
  }else{
   cap=regime==='drift'?2+rand(2*K-1):Math.min(2*K,Math.max(start[0]+start[1],K+2));
   const dirs=[[1,0],[0,1],[1,1],[1,-1]],a=dirs[rand(dirs.length)],target=a[0]*latent[0]+a[1]*latent[1];
   let width=regime==='precision'?Math.max(0,4-j):1,offset=regime==='noise'?rand(5)-2:0;
   if(regime==='drift'&&j>0){latent=[1+rand(K),1+rand(K)]}
   rounds.push(round(task(a,target+offset-width,target+offset+width),cap,H));
  }
 }out.push({id:family+'-'+split+'-'+i,family,regime,split,K,start,rounds,seed});
 }return out;
}
// Canonical finite encoding: coefficients + lo + hi signed bytes; record count
// 5 bits; representation tag 2 bits only for adaptive, no free archive.
function auxBits(state,K){
 if(state.kind==='params'||state.kind==='archive')return 0;
 if(state.kind==='region')return K*K;
 if(state.kind==='approx')return Math.ceil(K/2)**2;
 if(state.kind==='adaptive')return TAG+(state.mode==='region'?K*K:COUNT+REC*state.records.length);
 return COUNT+REC*state.records.length;
}
function init(policy,K){
 switch(policy){
 case 'params':return {kind:'params'};
 case 'region':return {kind:'region',mask:allMask(K)};
 case 'approx':return {kind:'approx',blocks:(1n<<BigInt(Math.ceil(K/2)**2))-1n};
 case 'adaptive':return {kind:'adaptive',mode:'records',records:[]};
 case 'archive':case 'archive-limited':return {kind:'archive',records:[]};
 default:return {kind:policy,records:[]};
 }
}
function blockIndex(q,K){let n=Math.ceil(K/2);return Math.floor((q[0]-1)/2)*n+Math.floor((q[1]-1)/2)}
function expand(blocks,K,m){let z=0n;for(const q of points(K)){m.prepMaskOps++;if(blocks&flag(blockIndex(q,K)))z|=flag(idx(q,K))}return z}
function compressBlocks(mask,K,m){let blocks=0n;for(const q of points(K)){m.prepMaskOps++;if(bitAt(mask,q,K))blocks|=flag(blockIndex(q,K))}return blocks}
function retainedMask(state,K,m,readLimit){
 if(state.kind==='params')return allMask(K);
 if(state.kind==='region'||(state.kind==='adaptive'&&state.mode==='region'))return state.mask;
 if(state.kind==='approx')return expand(state.blocks,K,m);
 if(state.kind==='archive'){
  let rows=state.records.slice(Math.max(0,state.records.length-readLimit));m.archiveReadRecords+=rows.length;m.archiveReadMetaBits+=COUNT;m.archiveReadBits+=COUNT+REC*rows.length;return recordsMask(K,rows,m,true)
 }
 return recordsMask(K,state.records,m,true);
}
function update(state,K,t,m){
 if(state.kind==='params')return state;
 if(state.kind==='archive'){m.archiveWriteRecords++;m.archiveWriteMetaBits+=COUNT;m.archiveWriteBits+=COUNT+REC;state.records.push(t);return state}
 if(state.kind==='region'||(state.kind==='adaptive'&&state.mode==='region')){m.prepMaskOps++;return {...state,mask:state.mask&maskTask(K,t,m,true)}}
 if(state.kind==='approx'){m.prepMaskOps++;return {...state,blocks:compressBlocks(expand(state.blocks,K,m)&maskTask(K,t,m,true),K,m)}}
 let rows=[...state.records,t];
 if(state.kind==='summary'){
   let norms=new Map();for(let x of rows){let k=x.a.join(','),p=norms.get(k);norms.set(k,p?task(x.a,Math.max(x.lo,p.lo),Math.min(x.hi,p.hi)):x)}
   rows=[...norms.values()]; // lo>hi deliberately denotes empty intersection
 }
 if(state.kind==='redundant'){
   let joint=recordsMask(K,rows,m,true);
   for(let i=rows.length-1;i>=0;i--){let trial=rows.filter((_,j)=>i!==j);if(recordsMask(K,trial,m,true)===joint)rows=trial}
 }
 if(state.kind==='limited'){
   // Score by feasible-grid cardinality, smaller means more restrictive;
   // deterministic ties by serialized record, exactly two retained records.
   rows=rows.map(x=>({x,n:countMask(maskTask(K,x,m,true))})).sort((p,q)=>{m.prepSortComparisons++;let x=JSON.stringify(p.x),y=JSON.stringify(q.x);return p.n-q.n||(x<y?-1:x>y?1:0)}).slice(0,2).map(p=>p.x)
 }
 if(state.kind==='adaptive'&&COUNT+REC*rows.length>K*K)return {kind:'adaptive',mode:'region',mask:recordsMask(K,rows,m,true)};
 return {...state,records:rows};
}
function audit(c,old,acquired,r,path){
 let z=path.at(-1),allOld=q=>old.every(t=>sat(q,t)),states=path.map(allOld);
 return {materialFeasible:material(z,r.cap),oldSAT:allOld(z),newSAT:sat(z,r.task),oldRealized:allOld(z)&&material(z,r.cap),newRealized:sat(z,r.task)&&material(z,r.cap),joint:allOld(z)&&sat(z,r.task)&&material(z,r.cap),
 continuous:states.every(Boolean)&&path.every(q=>material(q,r.cap)),
 restored:states.some((v,i)=>!v&&states.slice(i+1).some(Boolean)),
 initialRecovery:!states[0]&&states.at(-1),temporaryLossRestored:states[0]&&states.some((v,i)=>!v&&states.slice(i+1).some(Boolean)),
 retainedPreviouslyAcquired:acquired.every(t=>sat(z,t)),
 violationsOld:old.filter(t=>!sat(z,t)).length,violationNew:excess(z,r.task),maxViolationOld:Math.max(0,...old.map(t=>excess(z,t))),sumViolationOld:old.reduce((n,t)=>n+excess(z,t),0),
 validPath:path.length-1<=r.H&&path.every(q=>q.every(x=>Number.isInteger(x)&&x>=1&&x<=c.K))&&(path.length===1||path.every(q=>material(q,r.cap)))&&path.slice(1).every((q,i)=>Math.abs(path[i][0]-q[0])+Math.abs(path[i][1]-q[1])===1)
 };
}
export const policies=['params','summary','region','redundant','limited','approx','full','archive','archive-limited','adaptive'];
const encState=state=>state.mask!==undefined?{...state,mask:state.mask.toString(16)}:state.blocks!==undefined?{...state,blocks:state.blocks.toString(16)}:state;
export function runScenario(c,policy,continuous=false,budget=null,timing=null){
 validate(c);if(!policies.includes(policy))throw Error('invalid policy');let state=init(policy,c.K),old=[],acquired=[],q=c.start.slice(),traces=[],stopped=false,archive=policy.startsWith('archive'),qBits=2*bits(c.K);
 for(let j=0;j<c.rounds.length;j++){
  let r=c.rounds[j],qBefore=q.slice(),m=meter(),archiveBefore=archive?state.records.length:0,before=encState(state),memBefore=auxBits(state,c.K),eligible=!stopped&&(budget===null||memBefore+qBits<=budget),plan={status:'INELIGIBLE',path:[q],count:0},next=state;
  const tick=timing?performance.now():0;
  if(eligible){
   const om=retainedMask(state,c.K,m,policy==='archive-limited'?2:MAX_ROUNDS);
   const nm=maskTask(c.K,r.task,m);
   plan=bfsPlan(c.K,q,r.cap,r.H,om,nm,continuous,m);next=update(state,c.K,r.task,m);
   // Total encoded local persistent state includes q; an overflow invalidates
   // this round's comparison, not a proof of impossibility. No silent fallback.
   if(budget!==null&&auxBits(next,c.K)+qBits>budget){eligible=false;plan={status:'OVERFLOW',path:[q],count:0};next=state;stopped=true}
   q=plan.path.at(-1);
  }
  if(!eligible)stopped=true;
  if(timing)timing.push(performance.now()-tick);
  const end=encState(next),res=audit(c,old,acquired,r,plan.path),ot=oracle(c,old,qBefore,r,false),oc=oracle(c,old,qBefore,r,true);
  const archiveRecords=archive?next.records.length:0;
  m.archiveBits=archive?COUNT+REC*archiveRecords:0;
  // Preparation buffer bound: current and next encodings, one full record
  // workspace and four bitmaps; selection sort record+cardinality index array.
  const nrec=archive?0:(state.records?.length||0),read=m.archiveReadRecords;
  // Sum of modeled planning+preparation structures is a conservative logical
  // workspace estimate. It does not count JS object/allocator/stack overhead.
  m.transientBits+=qBits+memBefore+auxBits(next,c.K)+REC+(archive?read*REC+COUNT:0)+4*c.K*c.K+(Math.max(nrec,read)+1)*(REC+bits(c.K*c.K+1));
  const row={scenario:c.id,family:c.family,regime:c.regime,policy,continuousContract:continuous,budget,round:j,qBefore,qAfter:q.slice(),task:r.task,cap:r.cap,H:r.H,path:plan.path,eligible,status:plan.status,materialFeasible:res.materialFeasible,oldSAT:res.oldSAT,newSAT:res.newSAT,oldRealized:res.oldRealized,newRealized:res.newRealized,joint:res.joint,continuous:res.continuous,restored:res.restored,initialRecovery:res.initialRecovery,temporaryLossRestored:res.temporaryLossRestored,retainedPreviouslyAcquired:res.retainedPreviouslyAcquired,violationsOld:res.violationsOld,violationNew:res.violationNew,maxViolationOld:res.maxViolationOld,sumViolationOld:res.sumViolationOld,validPath:res.validPath,writes:plan.path.length-1,oracleTerminal:ot,oracleContinuous:oc,memory:{qBits,auxBefore:memBefore,auxAfter:auxBits(next,c.K),localAfter:qBits+auxBits(next,c.K),externalAfter:m.archiveBits,workspaceLogicalEstimate:m.transientBits},cost:m,retainedBefore:before,retainedAfter:end};
  // Archive state never exported in per-trace retainedBefore/After: explicit
  // archive cost plus source scenarios can reconstruct; avoid implying local cache.
  if(archive){row.retainedBefore={kind:'archive',recordsStored:archiveBefore};row.retainedAfter={kind:'archive',recordsStored:next.records.length}}
  traces.push(row);state=next;if(res.newSAT&&material(q,r.cap)&&eligible)acquired.push(r.task);old.push(r.task);
 }
 return traces;
}
export function suite(){
 const scenarios=[...controls(),...generate(101,12,'calibration','qualification'),...generate(202,12,'allocation','qualification'),...generate(9031,4,'calibration','validation'),...generate(9032,4,'allocation','validation')];
 const out=[];for(const c of scenarios)for(const p of policies)for(const cont of [false,true])for(const budget of [null,128])out.push(...runScenario(c,p,cont,budget));
 return {scenarios,out};
}
// Independent state-format accounting and entitlement check, with no access
// to auxBits() or update(). Returns violations instead of mutating a row.
function storageErrors(row,K){
 const errors=[];const state=row.retainedAfter,keys=Object.keys(state).sort().join(',');
 const w=Math.ceil(Math.log2(K));let expected=0,external=0;
 if(row.policy==='params'){if(keys!=='kind'||state.kind!=='params')errors.push('unexpected parameters-only history')}
 else if(row.policy.startsWith('archive')){if(keys!=='kind,recordsStored'||state.kind!=='archive')errors.push('archive local leak');external=5+32*state.recordsStored;}
 else if(row.policy==='region'){if(keys!=='kind,mask'||typeof state.mask!=='string'||BigInt('0x'+state.mask)>=(1n<<BigInt(K*K)))errors.push('region payload');expected=K*K}
 else if(row.policy==='approx'){if(keys!=='blocks,kind'||typeof state.blocks!=='string'||BigInt('0x'+state.blocks)>=(1n<<BigInt(Math.ceil(K/2)**2)))errors.push('approx payload');expected=Math.ceil(K/2)**2}
 else if(row.policy==='adaptive'){if(state.mode==='region'){expected=2+K*K;if(keys!=='kind,mask,mode')errors.push('adaptive region payload')}
  else{expected=2+5+32*(state.records||[]).length;if(keys!=='kind,mode,records')errors.push('adaptive records payload')}}
 else{expected=5+32*(state.records||[]).length;if(keys!=='kind,records')errors.push('unexpected record metadata')}
 if(row.memory.qBits!==2*w||row.memory.auxAfter!==expected||row.memory.localAfter!==2*w+expected||row.memory.externalAfter!==external)errors.push('bit accounting');
 if(row.eligible&&row.budget!==null&&row.memory.localAfter>row.budget)errors.push('budget');
 if(row.policy.startsWith('archive')){const n=row.retainedBefore.recordsStored;let reads=row.eligible?Math.min(n,row.policy==='archive-limited'?2:24):0,writes=Number(row.eligible);
 if(row.cost.archiveReadRecords!==reads||row.cost.archiveReadBits!==(row.eligible?5+32*reads:0)||row.cost.archiveWriteBits!==37*writes||row.cost.archiveWriteRecords!==writes)errors.push('archive accounting');}
 else if(row.cost.archiveReadRecords||row.cost.archiveWriteRecords||row.cost.archiveReadBits||row.cost.archiveWriteBits)errors.push('undeclared external access');
 if(row.memory.workspaceLogicalEstimate<row.memory.qBits)errors.push('workspace');return errors;
}
function qualification(){
 const started=performance.now(),{scenarios,out}=suite(),cache=new Map(),failures=[],stats={assertions:0,independentOracles:0,mutations:[]};
 let C=new Map(scenarios.map(c=>[c.id,c]));
 function check(ok,label){stats.assertions++;if(!ok)failures.push(label)}
 const omit=(o,...fields)=>Object.fromEntries(Object.entries(o).filter(([k])=>!fields.includes(k)));
 for(const z of out){let c=C.get(z.scenario),r=c.rounds[z.round],old=c.rounds.slice(0,z.round).map(x=>x.task);
 for(const cont of [false,true]){
  const k=JSON.stringify([z.scenario,z.round,z.qBefore,cont]);if(!cache.has(k)){cache.set(k,independentOracle(c,old,z.qBefore,r,cont));stats.independentOracles++}
  let ref=cache.get(k),got=cont?z.oracleContinuous:z.oracleTerminal;
  check(JSON.stringify(omit(got,'witness','cost'))===JSON.stringify(ref),'oracle '+k);
  if(got.witness){let a=audit(c,old,[],r,got.witness);check(a.validPath&&a.joint&&(!cont||a.continuous)&&got.witness.length-1===got.minWrites,'witness '+k)}
 }
 let v=audit(c,old,[],r,z.path);check(z.path[0].join(',')===z.qBefore.join(',')&&z.path.at(-1).join(',')===z.qAfter.join(',')&&v.validPath,'path');
 for(const f of ['joint','oldSAT','newSAT','materialFeasible','oldRealized','newRealized','continuous','restored','initialRecovery','temporaryLossRestored','violationsOld','violationNew','maxViolationOld','sumViolationOld'])check(v[f]===z[f],'audit '+f);
 check(storageErrors(z,c.K).length===0,'independent encoded-state accounting');
 check(!z.eligible||z.budget===null||z.memory.localAfter<=z.budget,'memory budget');
 check(z.memory.externalAfter===z.cost.archiveBits,'archive cost');
 check(z.cost.archiveReadRecords===0||z.policy.startsWith('archive'),'archive rights');
 if(z.eligible&&(z.policy==='full'||z.policy==='region'||z.policy==='summary'||z.policy==='redundant'||z.policy==='adaptive'||z.policy==='archive')){
  const o=z.continuousContract?z.oracleContinuous:z.oracleTerminal;
  check(z.joint===(o.status==='YES')&&(o.status!=='YES'||(!z.continuousContract||z.continuous)),'complete strategy vs exact oracle')
 }
 }
 // Explicit neutral and negative controls independently checked.
 const ctl=id=>scenarios.find(c=>c.id===id);
 function o(id,j,cont,start){let c=ctl(id);return oracle(c,c.rounds.slice(0,j).map(x=>x.task),start||c.start,c.rounds[j],cont)}
 check(o('C-terminal-only',1,false).status==='YES'&&o('C-terminal-only',1,true).status==='NO','terminal != continuous');
 check(o('C-conflict',1,false).staticCount===0,'incompatible');
 check(o('C-stable',1,true).minWrites===0,'no adaptation');
 check(o('A-material',1,false,[3,1]).staticCount===0,'material obstruction');
 check(o('A-invalid-start',1,false).status==='INVALID_MATERIAL_START','invalid material start');
 // Pair-prefix non-interference: identical observable start, future divergent
 // task should leave first trace equal for every policy.
 let c=ctl('C-stable'),alter={...c,rounds:[c.rounds[0],round(task([1,0],7))]};
 for(const p of policies)check(JSON.stringify(runScenario(c,p)[0])===JSON.stringify(runScenario(alter,p)[0]),'future leak '+p);
 // Actual defect injections checked by the same independent evaluators.
 const row=out.find(x=>x.oracleTerminal.status==='YES'&&x.joint&&x.writes>0),cx=C.get(row.scenario),r=cx.rounds[row.round],past=cx.rounds.slice(0,row.round).map(x=>x.task);
 const mut=(name,caught)=>{stats.mutations.push({name,caught});check(caught,name)};
 const oracleMatches=(got,ref)=>JSON.stringify(omit(got,'witness','cost'))===JSON.stringify(ref);
 const corrupted={...row.oracleTerminal,staticCount:row.oracleTerminal.staticCount+1};
 mut('false feasibility',!oracleMatches(corrupted,independentOracle(cx,past,row.qBefore,r,false)));
 let cf=ctl('C-conflict'),refConflict=independentOracle(cf,[cf.rounds[0].task],cf.start,cf.rounds[1],false);
 let wrongIntersection={...refConflict,staticCount:refConflict.oldCount+refConflict.newCount};
 mut('intersection union instead of and',!oracleMatches(wrongIntersection,refConflict));
 mut('unaccounted q',storageErrors({...row,memory:{...row.memory,localAfter:row.memory.auxAfter}},cx.K).includes('bit accounting'));
 mut('oversized jump',!audit({...cx,K:7},past,[],{...r,H:6,cap:14},[[1,1],[7,7]]).validPath);
 let ct=ctl('C-terminal-only'),term=oracle(ct,[ct.rounds[0].task],ct.start,ct.rounds[1],false);
 let badContinuous={...term,status:'YES'};mut('terminal mislabeled continuous',!oracleMatches(badContinuous,independentOracle(ct,[ct.rounds[0].task],ct.start,ct.rounds[1],true)));
 let param=runScenario(c,'params')[0];mut('historical identity leaked into parameters',storageErrors({...param,retainedAfter:{...param.retainedAfter,historyId:7}},c.K).includes('unexpected parameters-only history'));
 let ar=out.find(x=>x.policy==='archive'&&x.cost.archiveReadRecords>0);mut('unrecorded archive read',storageErrors({...ar,cost:{...ar.cost,archiveReadRecords:0,archiveReadBits:0}},C.get(ar.scenario).K).includes('archive accounting'));
 let leak={...runScenario(alter,'params')[0],qAfter:[7,7]};mut('future leak',JSON.stringify(param)!==JSON.stringify(leak));
 // Precision mutation: a reported tolerance-boundary state becomes false under
 // a one-tick shift; independent integer arithmetic must detect it.
 const precis=ctl('C-tolerance').rounds[0].task;
 mut('precision altered by one tick',sat([4,4],precis)&&!sat([4,4],{...precis,hi:precis.hi-1}));
 try{validate({...c,rounds:[{...c.rounds[0],H:-1}]});mut('invalid generator horizon',false)}catch{mut('invalid generator horizon',true)}
 // Generator deterministic, no silently filtered cases.
 check(JSON.stringify(generate(101,12,'calibration','qualification'))===JSON.stringify(generate(101,12,'calibration','qualification')),'generator reproducibility');
 check(scenarios.length===41,'all prescribed scenarios kept');
 check(oracle({...c,K:20},[],c.start,c.rounds[0],false).status==='UNKNOWN','outside validated grid unknown');
 const totals={};for(const z of out){let k=[z.family,z.policy,z.continuousContract,z.budget===null?'uncapped':z.budget].join('/');let x=totals[k]||{rows:0,eligible:0,newSAT:0,newRealized:0,oldRealized:0,joint:0,continuousJoint:0,retainedPreviouslyAcquired:0,writes:0,reads:0,prepPredicates:0,peakLocalBits:0,peakWorkspaceLogicalEstimate:0};x.rows++;if(z.eligible){x.eligible++;x.newSAT+=Number(z.newSAT);x.newRealized+=Number(z.newRealized);x.oldRealized+=Number(z.oldRealized);x.joint+=Number(z.joint);x.continuousJoint+=Number(z.joint&&z.continuous);x.retainedPreviouslyAcquired+=Number(z.retainedPreviouslyAcquired)}x.writes+=z.writes;x.reads+=z.cost.archiveReadRecords;x.prepPredicates+=z.cost.prepPredicates;x.peakLocalBits=Math.max(x.peakLocalBits,z.memory.localAfter);x.peakWorkspaceLogicalEstimate=Math.max(x.peakWorkspaceLogicalEstimate,z.memory.workspaceLogicalEstimate);totals[k]=x}
 return {scenarios,out,report:{status:failures.length?'FAIL':'PASS',scenarios:scenarios.length,traces:out.length,...stats,failures:failures.slice(0,100),failureCount:failures.length,totals,elapsedMs:performance.now()-started,node:process.version,futureReservedSeeds:[61001,61002,61003,61004]}};
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href){
 const dir=process.argv[2]||'out';mkdirSync(dir,{recursive:true});let r=qualification();writeFileSync(dir+'/scenarios.json',JSON.stringify(r.scenarios,null,2)+'\n');writeFileSync(dir+'/traces.jsonl',r.out.map(x=>JSON.stringify(x)).join('\n')+'\n');writeFileSync(dir+'/qualification.json',JSON.stringify(r.report,null,2)+'\n');console.log(JSON.stringify({...r.report,totals:undefined}));if(r.report.status!=='PASS')process.exitCode=1;
}
