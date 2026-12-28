// A2: finite-state exact reachability instrument. Node >= 20, no dependencies.
// Run: node a2.mjs > raw.json. The same pure run() was executed in hosted JavaScript.
const prod = (a) => a.reduce((p,x)=>p*x,1);
const range = (u,v) => Array.from({length:v-u+1},(_,i)=>u+i);
function vectors(lo,hi) {if(prod(hi.map((v,i)=>v-lo[i]+1))>100000)throw Error("vector grid too large for miniature instrument");let out=[[]];for(let i=0;i<lo.length;i++)out=out.flatMap(a=>range(lo[i],hi[i]).map(x=>[...a,x]));return out}
const equal = (x,y)=>x.length===y.length&&x.every((v,i)=>v===y[i]);
const key = s => JSON.stringify([s.q,s.r,s.e,s.l]);
const qkey = q=>q.join(",");
function cap(q,t){
  // affine inequality c·q in [min,max]; voltage ratio exact rational
  if(t.type==="linear"){const u=q.reduce((s,v,i)=>s+v*t.c[i],0);return t.min<=u&&u<=t.max}
  if(t.type==="voltage"){const U=q.reduce((s,v,i)=>s+v*t.excitation[i],0),D=q.reduce((s,v)=>s+v,0);if(D<=0)throw Error("nonpositive total conductance");return t.lo[1]*U>=t.lo[0]*D && t.hi[1]*U<=t.hi[0]*D}
  if(t.type==="set")return t.values.some(v=>equal(v,q));
  throw Error("bad capacity")
}
const sat=(q,tt)=>tt.every(t=>cap(q,t));
function validate(c) {
  const n=c.lo.length;
  if(!n||![c.hi,c.start.q,c.start.r,c.start.l,c.cost,c.policy].every(x=>x.length===n))throw Error("length");
  if(!Number.isSafeInteger(c.horizon)||c.horizon<0||!Number.isSafeInteger(c.start.e)||c.start.e<0)throw Error("horizon or budget");
  for(let i=0;i<n;i++){
   if(![c.lo[i],c.hi[i],c.start.q[i],c.start.r[i],c.cost[i]].every(Number.isSafeInteger)||c.lo[i]>c.hi[i]||c.start.q[i]<c.lo[i]||c.start.q[i]>c.hi[i]||c.start.r[i]<0||c.cost[i]<0)throw Error("bounds");
   if(!["free","up","down","fixed","latch"].includes(c.policy[i]))throw Error("policy");
  }
  if(!sat(c.start.q,c.old))throw Error("start violates old capacity; distinct experiment needed");
  // Input bounds prevent unsafe integer comparisons. Intended miniature model only.
  if(c.lo.some(x=>Math.abs(x)>10000)||c.hi.some(x=>Math.abs(x)>10000)||n>8||c.start.l.some(x=>![0,1].includes(x))||c.start.e>10000||c.start.r.some(x=>x>10000)||c.cost.some(x=>x>10000))throw Error("range");
  for(const t of [...c.old,...c.new]) {
   if(t.type==="linear"){
     if(t.c.length!==n||![...t.c,t.min,t.max].every(Number.isSafeInteger)||t.c.some(x=>Math.abs(x)>10000)||t.min>t.max)throw Error("invalid linear");
   } else if(t.type==="voltage"){
     if(t.excitation.length!==n||t.excitation.some(x=>x!==0&&x!==1)||c.lo.some(x=>x<1)||![...t.lo,...t.hi].every(Number.isSafeInteger)||t.lo[1]<1||t.hi[1]<1||Math.max(...t.lo.map(Math.abs),...t.hi.map(Math.abs))>10000||t.lo[0]*t.hi[1]>t.hi[0]*t.lo[1])throw Error("invalid voltage");
   } else if(t.type==="set"){
      if(t.values.some(q=>q.length!==n||q.some((x,i)=>!Number.isSafeInteger(x)||x<c.lo[i]||x>c.hi[i])))throw Error("invalid set");
   } else throw Error("task");
  }
}
function O0(c) {
  validate(c);
  const qs=vectors(c.lo,c.hi);
  const witnesses=qs.filter(q=>sat(q,[...c.old,...c.new]));return {examined:qs.length,witnesses,fixedSupportWitnesses:witnesses.filter(q=>q.every((v,i)=>c.policy[i]!=="fixed"||v===c.start.q[i]))};
}
function moves(c,s) {
  const out=[];
  for(let i=0;i<s.q.length;i++){
   if(c.policy[i]==="fixed"||s.l[i]||s.r[i]===0||s.e<c.cost[i])continue;
   for(const d of [-1,1]){
    if(c.policy[i]==="up"&&d<0||c.policy[i]==="down"&&d>0)continue;
    if(s.q[i]+d<c.lo[i]||s.q[i]+d>c.hi[i])continue;
    const v={q:[...s.q],r:[...s.r],e:s.e-c.cost[i],l:[...s.l]};
    v.q[i]+=d;v.r[i]--;if(c.policy[i]==="latch")v.l[i]=1;
    out.push({s:v,i,d});
   }
  }
  return out;
}
function search(c,continuous) {
 validate(c);
 const start=c.start,seen=new Map([[key(start),{s:start,depth:0,parent:null,action:null}]]),queue=[key(start)];
 let examined=0,goal=null,firstLost=null,edgeCount=0,head=0;
 while(head<queue.length){
   const k=queue[head++],u=seen.get(k);examined++;
   if(sat(u.s.q,[...c.old,...c.new])&&goal===null)goal=k;
   if(!sat(u.s.q,c.old)&&firstLost===null)firstLost=k;
   if(u.depth===c.horizon)continue;
   for(const z of moves(c,u.s)){
      edgeCount++;if(continuous&&!sat(z.s.q,c.old))continue;
      const w=key(z.s);if(!seen.has(w)){seen.set(w,{s:z.s,depth:u.depth+1,parent:k,action:{i:z.i,d:z.d,cost:c.cost[z.i]}});queue.push(w)}
   }
 }
 const trail=[];let k=goal;
 while(k!==null){const v=seen.get(k);trail.unshift({state:v.s,action:v.action,step:v.depth,old:sat(v.s.q,c.old),new:sat(v.s.q,c.new)});k=v.parent}
 return {feasible:goal!==null,minSteps:goal===null?null:seen.get(goal).depth,uniqueStates:seen.size,examined,transitionsConsidered:edgeCount,lossReachable:firstLost!==null,firstLossState:firstLost===null?null:seen.get(firstLost).s,restoredOnTrail:trail.some((z,i)=>!z.old&&trail.slice(i+1).some(w=>w.old)),trail,reachable:[...seen.keys()].sort()};
}
// Independent checker: does not call moves() or search(). Enumerates coordinate candidates,
// then tests the algebraic transition relation and all coupled state updates explicitly.
function legal(c,u,v){
 const changes=u.q.map((x,i)=>v.q[i]-x);
 const I=changes.findIndex(x=>x!==0);
 if(I<0||changes.filter(x=>x!==0).length!==1||Math.abs(changes[I])!==1)return false;
 if(c.policy[I]==="fixed"||u.l[I]!==0||u.r[I]<1||u.e<c.cost[I])return false;
 if(c.policy[I]==="up"&&changes[I]<0||c.policy[I]==="down"&&changes[I]>0)return false;
 if(v.q.some((x,i)=>x<c.lo[i]||x>c.hi[i]))return false;
 if(v.e!==u.e-c.cost[I])return false;
 return v.r.every((x,i)=>x===u.r[i]-(i===I?1:0))&&v.l.every((x,i)=>x===(i===I&&c.policy[I]==="latch"?1:u.l[i]));
}
function exhaustive(c,continuous){
 validate(c);const qs=vectors(c.lo,c.hi),rs=vectors(c.start.r.map(()=>0),c.start.r);
 const ls=vectors(c.start.l,c.start.l.map((x,i)=>c.policy[i]==="latch"?1:x));
 // Independent cartesian product of potential next augmented states; resources and lock masks discrete.
 const size=prod(c.hi.map((v,i)=>v-c.lo[i]+1))*prod(c.start.r.map(v=>v+1))*ls.length*(c.start.e+1);if(size>100000)throw Error("independent oracle universe too large");
 const all=[];for(const q of qs)for(const r of rs)for(const l of ls)for(let e=0;e<=c.start.e;e++)all.push({q,r,e,l});
 const visited=new Map([[key(c.start),0]]),layers=[[c.start]];let comparisons=0;
 for(let h=0;h<c.horizon;h++){
  const next=[];for(const u of layers[h])for(const v of all){
   comparisons++;if(!legal(c,u,v)||continuous&&!sat(v.q,c.old))continue;
   const k=key(v);if(!visited.has(k)){visited.set(k,h+1);next.push(v)}
  }layers.push(next);if(next.length===0)break
 }
 const gs=layers.flat().filter(s=>sat(s.q,[...c.old,...c.new]));
 return {feasible:gs.length>0,minSteps:gs.length?Math.min(...gs.map(s=>visited.get(key(s)))):null,uniqueStates:visited.size,comparisons,universe:all.length,reachable:[...visited.keys()].sort()};
}
function linear(c,min,max=min){return {type:"linear",c,min,max}}
function set(values){return {type:"set",values}}
function volt(excitation,lo,hi=lo){return {type:"voltage",excitation,lo,hi}}
function cfg(id,opts={}) {
 return {id,lo:[0,0],hi:[2,2],start:{q:[0,0],r:[2,2],e:4,l:[0,0]},cost:[1,1],policy:["free","free"],horizon:4,old:[linear([1,-1],0)],new:[linear([1,1],4)],...opts}
}
function fixtures(){
 return [
  cfg("continuous-path",{old:[linear([1,0],0,2)],new:[linear([1,1],4)]}),
  cfg("temporary-loss"),
  cfg("budget-impossible",{start:{q:[0,0],r:[2,2],e:3,l:[0,0]}}),
  cfg("fixed-impossible",{policy:["free","fixed"]}),
  cfg("saturation-impossible",{start:{q:[0,0],r:[1,2],e:4,l:[0,0]}}),
  cfg("latch-impossible",{policy:["latch","free"]}),
  cfg("direction-impossible",{policy:["down","free"]}),
  cfg("horizon-impossible",{horizon:3}),
  cfg("static-incompatible",{old:[linear([1,0],0)],new:[linear([1,0],1)]}),
  cfg("already-acquired",{new:[linear([1,1],0)]}),
  cfg("star-temporary-loss",{lo:[1,1,1],hi:[2,2,2],start:{q:[1,1,1],r:[1,1,1],e:3,l:[0,0,0]},policy:["free","free","free"],cost:[1,1,1],old:[volt([1,0,0],[1,3])],new:[linear([1,1,1],6)],horizon:3}),
  cfg("star-continuous",{lo:[1,1,1],hi:[2,2,2],start:{q:[1,1,1],r:[1,1,1],e:3,l:[0,0,0]},policy:["free","free","free"],cost:[1,1,1],old:[volt([1,0,0],[1,4],[1,2])],new:[linear([1,1,1],6)],horizon:3}),
  cfg("star-fixed",{lo:[1,1,1],hi:[2,2,2],start:{q:[1,1,1],r:[1,1,1],e:3,l:[0,0,0]},policy:["fixed","free","free"],cost:[1,1,1],old:[volt([1,0,0],[1,3])],new:[linear([1,1,1],6)],horizon:3})
 ]
}
// Fixed seed and independent variation: no outcome-based rejection/filter.
function generated(seed,N=40){
 let s=seed>>>0;const next=n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n};const rows=[];
 for(let i=0;i<N;i++){
  const q=[next(3),next(3)];const r=[next(3),next(3)];const pol=["free","up","down","fixed","latch"];
  const c=[next(5)-2,next(5)-2],z=q[0]*c[0]+q[1]*c[1],w=next(3);
  const c2=[next(5)-2,next(5)-2],target=next(9)-4,w2=next(3);
  rows.push(cfg(`generated-${i}`,{start:{q,r,e:next(5),l:[0,0]},cost:[next(3),next(3)],policy:[pol[next(5)],pol[next(5)]],horizon:next(5),old:[linear(c,z-w,z+w)],new:[linear(c2,target-w2,target+w2)]}));
 }return rows
}
function verifyTrail(c,result,continuous){
 if(!result.feasible)return result.trail.length===0;
 if(result.trail.length!==result.minSteps+1||key(result.trail[0].state)!==key(c.start))return false;
 return result.trail.every((z,i)=>i===0||legal(c,result.trail[i-1].state,z.state))&&(!continuous||result.trail.every(z=>sat(z.state.q,c.old)))&&sat(result.trail.at(-1).state.q,[...c.old,...c.new])
}
function run(){
 const cases=[...fixtures(),...generated(20261228,40),...generated(29012027,20).map((c,i)=>({...c,id:"holdout-"+i}))],rows=[];
 let tests=0,failures=[],comparisons=0,transitions=0,allStates=0;
 const assert=(v,id)=>{tests++;if(!v)failures.push(id)};
 const count={staticIncompatible:0,materialUnreachable:0,temporaryLossRequired:0,continuousFeasible:0};
 for(const c of cases){
  const staticResult=O0(c),end=search(c,false),cont=search(c,true),e2=exhaustive(c,false),c2=exhaustive(c,true);
  const agrees=(x,y)=>x.feasible===y.feasible&&x.minSteps===y.minSteps&&equal(x.reachable,y.reachable);
  assert(agrees(end,e2),c.id+" terminal oracle");assert(agrees(cont,c2),c.id+" continuous oracle");
  assert(!cont.feasible||end.feasible,c.id+" continuous subset");assert(!end.feasible||staticResult.witnesses.length>0,c.id+" dynamic subset");assert(!end.feasible||staticResult.fixedSupportWitnesses.length>0,c.id+" fixed support subset");
  assert(verifyTrail(c,end,false),c.id+" terminal path");assert(verifyTrail(c,cont,true),c.id+" continuous path");
  for(const q of vectors(c.lo,c.hi))for(const t of [...c.old,...c.new])if(t.type==="voltage"){
    // Kirchhoff identity with exact numerator U / denominator D, and uniform scaling check.
    const U=q.reduce((z,x,i)=>z+x*t.excitation[i],0),D=q.reduce((z,x)=>z+x,0);
    const roots=range(0,D).filter(p=>q.reduce((z,x,i)=>z+x*(t.excitation[i]*D-p),0)===0);assert(roots.length===1&&roots[0]===U,c.id+" KCL candidate enumeration");
    const ok=roots.some(p=>p/D>=t.lo[0]/t.lo[1]-1e-12&&p/D<=t.hi[0]/t.hi[1]+1e-12);assert(cap(q,t)===ok,c.id+" independent numerical check");
    assert(cap(q,t)===cap(q.map(v=>2*v),t),c.id+" global scale");
  }
  const cls=!staticResult.witnesses.length?"staticIncompatible":!end.feasible?"materialUnreachable":!cont.feasible?"temporaryLossRequired":"continuousFeasible";
  count[cls]++;comparisons+=e2.comparisons+c2.comparisons;transitions+=end.transitionsConsidered+cont.transitionsConsidered;allStates+=end.uniqueStates+cont.uniqueStates;
  rows.push({id:c.id,configuration:c,classification:cls,staticResult,
  terminal:Object.fromEntries(Object.entries(end).filter(([k])=>k!=="reachable")),continuous:Object.fromEntries(Object.entries(cont).filter(([k])=>k!=="reachable")),
  independent:{terminalComparisons:e2.comparisons,continuousComparisons:c2.comparisons,universe:e2.universe,allReachableStatesIdentical:agrees(end,e2)&&agrees(cont,c2)}});
 }
 const expect=["continuousFeasible","temporaryLossRequired","materialUnreachable","materialUnreachable","materialUnreachable","materialUnreachable","materialUnreachable","materialUnreachable","staticIncompatible","continuousFeasible","temporaryLossRequired","continuousFeasible","materialUnreachable"];expect.forEach((v,i)=>assert(rows[i].classification===v,rows[i].id+" analytical"));
 // Sensitivity: relaxing only an upper bound on horizon/budget cannot remove a discovered trajectory.
 for(const c of cases){const x=search(c,false),y=search({...c,horizon:c.horizon+1,start:{...c.start,e:c.start.e+1}},false);assert(!x.feasible||y.feasible,c.id+" horizon/budget monotonic")}
 return {schema:"A2-exact-v1",engine:"integer finite states, no physical measurements",seeds:[20261228,29012027],cases:rows.length,tests,failures,count,independentComparisons:comparisons,transitionsConsidered:transitions,statesVisitedAcrossSearches:allStates,rows}
}
if(typeof process!=="undefined"){const result=run();console.log(JSON.stringify(result,null,2));if(result.failures.length)process.exitCode=1;}
