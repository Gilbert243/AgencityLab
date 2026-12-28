// A2 independent exact oracle and grouped-action extension.
// Reproduction: node verifier.mjs ../../dot/A2-accessibilite/raw.json > qualification.json
// Pure run(raw) also works in hosted V8.
const tuple=(x)=>JSON.stringify(x);
const sk=(s)=>tuple([s.q,s.r,s.e,s.l]);
function* grid(lo,hi,i=0,p=[]){
 if(i===lo.length){yield p.slice();return;}
 for(let z=lo[i];z<=hi[i];z++){p.push(z);yield* grid(lo,hi,i+1,p);p.pop();}
}
function val(q,t){
 if(t.type==="set")return t.values.some(v=>v.length===q.length&&v.every((z,i)=>z===q[i]));
 const dot=(v)=>q.reduce((sum,z,i)=>sum+BigInt(z)*BigInt(v[i]),0n);
 if(t.type==="linear"){const z=dot(t.c);return BigInt(t.min)<=z&&z<=BigInt(t.max);}
 if(t.type==="voltage"){const n=dot(t.excitation),d=q.reduce((sum,z)=>sum+BigInt(z),0n);
  if(d<=0n)throw Error("nonpositive denominator");
  return n*BigInt(t.lo[1])>=d*BigInt(t.lo[0])&&n*BigInt(t.hi[1])<=d*BigInt(t.hi[0]);
 }
 throw Error("unsupported predicate");
}
const holds=(q,tt)=>tt.every(t=>val(q,t));
const old=(c,s)=>holds(s.q,c.old);
const full=(c,s)=>old(c,s)&&holds(s.q,c.new);
function validate(c){
 const n=c.lo.length,ints=x=>Array.isArray(x)&&x.every(Number.isSafeInteger);
 if(!(n>=1&&n<=4)||![c.lo,c.hi,c.start.q,c.start.r,c.start.l,c.cost,c.policy].every(x=>x.length===n))throw Error("invalid dimensions");
 if(![c.lo,c.hi,c.start.q,c.start.r,c.start.l,c.cost].every(ints)||!Number.isSafeInteger(c.start.e)||c.start.e<0||!Number.isSafeInteger(c.horizon)||c.horizon<0||c.horizon>20||c.lo.some((x,i)=>x>c.hi[i]||x<c.start.q[i]-100||c.hi[i]>c.start.q[i]+100)||c.start.q.some((x,i)=>x<c.lo[i]||x>c.hi[i])||c.start.r.some(x=>x<0)||c.start.l.some(x=>x!==0&&x!==1)||c.cost.some(x=>x<0)||c.policy.some(x=>!["free","fixed","up","down","latch"].includes(x)))throw Error("invalid bounds/resources");
 if([...c.lo,...c.hi,...c.start.r,...c.cost,c.start.e].some(x=>Math.abs(x)>1000000))throw Error("exact transition arithmetic range");
 if(c.lo.reduce((m,x,i)=>m*(c.hi[i]-x+1),1)>10000)throw Error("miniature grid too big");
 for(const k of ["maxMacro","maxParallel"])if(c[k]!==undefined&&(!Number.isSafeInteger(c[k])||c[k]<1||c[k]>n))throw Error("bad action cap");
 for(const t of [...c.old,...c.new]){
  if(t.type==="linear"){if(t.c.length!==n||!ints([...t.c,t.min,t.max])||t.min>t.max)throw Error("bad linear");}
  else if(t.type==="voltage"){if(c.lo.some(x=>x<1)||t.excitation.length!==n||t.excitation.some(x=>x!==0&&x!==1)||t.lo.length!==2||t.hi.length!==2||!ints([...t.lo,...t.hi])||t.lo[1]<=0||t.hi[1]<=0||BigInt(t.lo[0])*BigInt(t.hi[1])>BigInt(t.hi[0])*BigInt(t.lo[1]))throw Error("bad ratio");}
  else if(t.type==="set"){if(!Array.isArray(t.values)||!t.values.every(p=>p.length===n&&ints(p)&&p.every((x,i)=>x>=c.lo[i]&&x<=c.hi[i])))throw Error("bad set");}
  else throw Error("bad predicate");
 }
}
function pointscan(c){validate(c);const nominal=[],fixed=[];
 for(const p of grid(c.lo,c.hi))if(holds(p,[...c.old,...c.new])){
  nominal.push(tuple(p));if(p.every((z,i)=>c.policy[i]!=="fixed"||z===c.start.q[i]))fixed.push(tuple(p));
 }
 return {nominal,fixed};
}
function moves(c,kind){
 const n=c.lo.length,ans=[];
 for(const d of grid(Array(n).fill(-1),Array(n).fill(1))){
  const I=d.flatMap((x,i)=>x===0?[]:[i]);if(I.length===0||I.length>(c.maxMacro??n))continue;
  if(I.length===1){ans.push([d]);continue;}
  if(kind==="simultaneous"&&I.length<=(c.maxParallel??n))ans.push([d]);
  if(kind==="coordinated"){
   // ordered macro, all permutations matter; every microstep is a local write
   function perm(prefix,rest){
    if(!rest.length){ans.push(prefix.map(i=>d.map((z,j)=>i===j?z:0)));return;}
    for(const i of rest)perm([...prefix,i],rest.filter(j=>j!==i));
   }perm([],I);
  }
 }
 return ans;
}
// independent transition: compute aggregate demand then update from a copied vector.
function transition(c,s,d,mut="none"){
 const I=d.flatMap((v,i)=>v===0?[]:[i]),fee=I.reduce((z,i)=>z+c.cost[i],0);
 const totalFee=mut==="macro-cost"&&I.length>1?Math.min(...I.map(i=>c.cost[i])):fee;
 if(mut!=="ignore-budget"&&s.e<totalFee)return null;
 for(const i of I){
  const pol=c.policy[i];
  if((pol==="fixed"&&mut!=="ignore-fixed")||(s.l[i]&&mut!=="ignore-latch")||
    (s.r[i]<=0&&mut!=="ignore-quota"))return null;
  if(mut!=="ignore-direction"&&(pol==="up"&&d[i]<0||pol==="down"&&d[i]>0))return null;
  const z=s.q[i]+d[i];if(z<c.lo[i]||z>c.hi[i])return null;
 }
 return {q:s.q.map((x,i)=>x+d[i]),r:s.r.map((x,i)=>x-(d[i]===0?0:1)),e:s.e-totalFee,l:s.l.map((x,i)=>x||(d[i]!==0&&c.policy[i]==="latch"?1:0))};
}
function oracle(c,{kind="local",contract="terminal",mut="none",maxPaths=200000}={}){
 // No shortest-state pruning: enumerate all admissible action strings up to H (tiny models).
 validate(c);if(!Number.isSafeInteger(maxPaths)||maxPaths<=0||!["local","simultaneous","coordinated"].includes(kind)||!["terminal","vertex","ramp"].includes(contract))throw Error("bad oracle options");
 const start=c.start,seen=new Set(),targetPoints=new Set(),possible=[],restored=[];
 if(!old(c,start))return {status:"INVALID_START"};
 const ms=moves(c,kind);
 let visits=0,cut=false,unknownPath=false,lostReachable=false,minRounds=null,minWrites=null;
 const physicalUnknown=c.old.some(t=>t.type==="set")&&contract==="ramp";
 function visit(s,rounds,writes,lost,path){
  if(cut)return;
  if(++visits>maxPaths){cut=true;return;}
  seen.add(sk(s));
  if(full(c,s)){
   if(!physicalUnknown||writes===0){targetPoints.add(tuple(s.q));possible.push({rounds,writes,path});minRounds=minRounds===null?rounds:Math.min(minRounds,rounds);minWrites=minWrites===null?writes:Math.min(minWrites,writes);if(lost)restored.push(path);}
   else unknownPath=true;
  }
  if(rounds>=(mut==="ignore-horizon"?c.horizon+1:c.horizon))return;
  for(const macro of ms){
   let v=s,loss=lost,dw=0,ok=true;const steps=[];
   for(const d of macro){
    const z=transition(c,v,d,mut);
    if(!z){ok=false;break;}
    dw+=d.filter(x=>x!==0).length;steps.push({delta:d,state:z,old:old(c,z)});
    if(!old(c,z)){loss=true;if(contract!=="terminal"&&mut!=="only-endpoints"){ok=false;break;}}
    v=z;
   }
   if(!ok)continue;
   if(contract!=="terminal"&&!old(c,v))continue;
   if(loss)lostReachable=true;
   visit(v,rounds+1,writes+dw,loss,[...path,{steps}]);
  }
 }
 visit(start,0,0,false,[{start}]);
 // A witness certifies YES despite cutoff, but minima/absence not certified.
 const status=possible.length?"YES":cut||unknownPath?"UNKNOWN":"NO";
 possible.sort((x,y)=>x.rounds-y.rounds||x.writes-y.writes);
 return {status,complete:!cut,physicalUnknown,visits,states:seen.size,targetConfigurations:targetPoints.size,minRounds:cut?null:minRounds,minWrites:cut?null:minWrites,
  restorationExists:restored.length?true:cut||unknownPath?null:false,lossReachable:lostReachable?true:cut?null:false,example:possible[0]??null};
}
const lin=(c,x,y=x)=>({type:"linear",c,min:x,max:y});
const ratio=(v,x,y=x)=>({type:"voltage",excitation:v,lo:x,hi:y});
function cfg(id,opts={}){return {id,lo:[0,0],hi:[2,2],start:{q:[0,0],r:[2,2],e:4,l:[0,0]},policy:["free","free"],cost:[1,1],horizon:4,old:[lin([1,-1],0)],new:[lin([1,1],4)],...opts};}
function cases(){
 const series=cfg("series-exact",{lo:[1,1,1],hi:[3,3,3],start:{q:[1,1,2],r:[2,2,2],e:2,l:[0,0,0]},cost:[1,1,1],policy:["free","free","free"],horizon:2,old:[ratio([1,0,0],[1,4])],new:[ratio([1,1,0],[3,4])]});
 return [
 cfg("equal-axis"),cfg("equal-budget-1",{start:{q:[0,0],r:[2,2],e:1,l:[0,0]},new:[lin([1,1],2)]}),
 cfg("equal-one-round",{horizon:1,new:[lin([1,1],2)]}),cfg("parallel-cap",{maxParallel:1,horizon:1,new:[lin([1,1],2)]}),cfg("already",{new:[lin([1,1],0)],horizon:0}),
 cfg("fixed",{policy:["free","fixed"]}),
 cfg("latch",{policy:["latch","free"]}),
 cfg("quota",{start:{q:[0,0],r:[1,2],e:4,l:[0,0]}}),
 cfg("direction",{policy:["down","free"]}),
 cfg("short-horizon",{horizon:3}),
 cfg("incompatible",{old:[lin([1,0],0)],new:[lin([1,0],1)]}),
 cfg("invalid-old-start",{old:[lin([1,0],1)]}),
 cfg("set-state-only",{lo:[0,0],hi:[1,1],start:{q:[0,0],r:[1,1],e:2,l:[0,0]},horizon:1,old:[{type:"set",values:[[0,0],[1,1]]}],new:[lin([1,1],2)]}),
 cfg("cursor-lock-open",{lo:[0,0],hi:[4,4],horizon:6,start:{q:[2,0],r:[4,4],e:6,l:[0,0]},old:[lin([1,0],2,4)],new:[lin([0,1],2,4)]}),
 cfg("cursor-lock-closed",{lo:[0,0],hi:[4,4],horizon:6,start:{q:[2,0],r:[4,4],e:6,l:[0,0]},policy:["free","fixed"],old:[lin([1,0],2,4)],new:[lin([0,1],2,4)]}),
 series,{...series,id:"series-fixed",policy:["free","fixed","free"]},
 {...series,id:"series-tolerant",old:[ratio([1,0,0],[1,5],[1,3])]}];
}
function run(raw){
 let comparisons=0;
 const history=raw.rows.map(row=>{
  const c=row.configuration,stat=pointscan(c),t=oracle(c),k=oracle(c,{contract:"vertex"});
  function eq(p,q){return tuple(p.slice().sort())===tuple(q.slice().sort());}
  const checks=[eq(stat.nominal,row.staticResult.witnesses.map(tuple)),eq(stat.fixed,row.staticResult.fixedSupportWitnesses.map(tuple)),
    t.complete,t.status===(row.terminal.feasible?"YES":"NO"),t.minRounds===row.terminal.minSteps,t.states===row.terminal.uniqueStates,
    k.complete,k.status===(row.continuous.feasible?"YES":"NO"),k.minRounds===row.continuous.minSteps,k.states===row.continuous.uniqueStates,
    t.lossReachable===row.terminal.lossReachable];
  comparisons+=checks.length;if(!checks.every(Boolean))throw Error("historical discrepancy "+row.id+" "+checks);
  return {id:row.id,checks:checks.length,visitsTerminal:t.visits,visitsVertex:k.visits};
 });
 const fixtures=cases(),rows=fixtures.map(c=>{
  const out={};
  for(const kind of ["local","simultaneous","coordinated"])for(const contract of ["terminal","vertex","ramp"]){
   out[kind+"_"+contract]=oracle(c,{kind,contract});
  }
  return {configuration:c,oldAcquired:old(c,c.start),newAlreadySatisfied:holds(c.start.q,c.new),static:pointscan(c),results:out};
 });
 const lookup=(id)=>rows.find(x=>x.configuration.id===id);
 const pick=(id,kind,ct)=>lookup(id).results[kind+"_"+ct];
 const assertions=[];
 function check(label,condition){assertions.push({label,pass:!!condition});if(!condition)throw Error("failed: "+label);}
 const p=(id,k,ct,status,dist=undefined)=>{const z=pick(id,k,ct);check(id+"/"+k+"/"+ct,z.status===status&&(dist===undefined||z.minRounds===dist));};
 p("equal-axis","local","terminal","YES",4);p("equal-axis","local","ramp","NO");p("equal-axis","simultaneous","ramp","YES",2);
 p("equal-axis","coordinated","terminal","YES",2);p("equal-axis","coordinated","ramp","NO");
 check("simultaneous no free writes",pick("equal-axis","simultaneous","ramp").minWrites===4);
 check("terminal loss restoration witness",pick("equal-axis","local","terminal").restorationExists);
 p("equal-budget-1","simultaneous","ramp","NO");p("equal-one-round","local","terminal","NO");p("equal-one-round","simultaneous","ramp","YES",1);p("parallel-cap","simultaneous","ramp","NO");
 p("already","local","ramp","YES",0);check("don't mistake no acquisition for success",lookup("already").configuration.new.every(t=>val(lookup("already").configuration.start.q,t)));
 for(const id of ["fixed","latch","quota","direction","short-horizon","incompatible"])p(id,"local","terminal","NO");
 p("invalid-old-start","local","terminal","INVALID_START");
 p("set-state-only","simultaneous","vertex","YES",1);p("set-state-only","simultaneous","ramp","UNKNOWN");
 p("cursor-lock-open","local","ramp","YES",2);p("cursor-lock-closed","local","ramp","NO");
 check("cursor-lock-open all nine jointly feasible configurations reachable",pick("cursor-lock-open","local","ramp").complete&&pick("cursor-lock-open","local","ramp").targetConfigurations===9);
 check("cursor-lock-closed nominal 9 fixed 0",lookup("cursor-lock-closed").static.nominal.length===9&&lookup("cursor-lock-closed").static.fixed.length===0&&pick("cursor-lock-closed","local","ramp").targetConfigurations===0);
 p("series-exact","local","terminal","YES",2);p("series-exact","local","ramp","NO");p("series-exact","simultaneous","ramp","YES",1);
 p("series-exact","coordinated","ramp","NO");p("series-fixed","simultaneous","terminal","NO");p("series-tolerant","local","ramp","YES",2);
 check("series unique nominal target",tuple(lookup("series-exact").static.nominal)===tuple(["[1,2,1]"]));
 let rejected=false;try{oracle({...fixtures[0],horizon:-1});}catch{rejected=true;}check("malformed horizon rejected",rejected);
 check("cutoff UNKNOWN, no false no",oracle(fixtures[0],{maxPaths:1}).status==="UNKNOWN");
 const early=oracle({...lookup("already").configuration,horizon:1},{maxPaths:1});check("cutoff YES but not certified minimum",early.status==="YES"&&!early.complete&&early.minRounds===null);
 const mutationSpecs=[
 ["ignore-budget","equal-budget-1","simultaneous","ramp"],["macro-cost","equal-budget-1","simultaneous","ramp"],
 ["ignore-fixed","fixed","local","terminal"],["ignore-latch","latch","local","terminal"],["ignore-quota","quota","local","terminal"],
 ["ignore-direction","direction","local","terminal"],["ignore-horizon","short-horizon","local","terminal"],
 ["only-endpoints","equal-axis","coordinated","ramp"]];
 const mutations=mutationSpecs.map(([mut,id,kind,contract])=>{
  const base=pick(id,kind,contract),wrong=oracle(lookup(id).configuration,{mut,kind,contract});
  const killed=base.status!==wrong.status||base.minRounds!==wrong.minRounds;
  check("mutation "+mut,killed);return {mut,id,kind,contract,expected:base.status,mutated:wrong.status,killed};
 });
 const discretization=[];for(const scale of [1,2,4])for(const tol of [0,1]){const c=cfg("mesh-"+scale+"-"+tol,{hi:[scale,scale],start:{q:[0,0],r:[scale,scale],e:2*scale,l:[0,0]},policy:["up","up"],horizon:2*scale,old:[lin([1,-1],-Math.floor(scale*tol/4),Math.floor(scale*tol/4))],new:[lin([1,1],2*scale)]});const local=oracle(c,{contract:"ramp"}),simultaneous=oracle(c,{kind:"simultaneous",contract:"ramp"});check("grid sensitivity control "+c.id,local.status===(tol===1&&scale===4?"YES":"NO")&&simultaneous.status==="YES"&&simultaneous.minWrites===2*scale);discretization.push({scale,physicalTolerance:tol/4,configuration:c,local,simultaneous});}
 return {schema:"A2-consolidation-v1",discretization,historyCases:history.length,historyChecks:comparisons,history,
  supplementaryCases:rows.length,supplementaryOracleCalls:rows.length*9,assertionCount:assertions.length,assertions,mutations,rows};
}
if(typeof process!=="undefined")import("node:fs").then(fs=>{
 const raw=JSON.parse(fs.readFileSync(process.argv[2]??"../../dot/A2-accessibilite/raw.json","utf8"));
 console.log(JSON.stringify(run(raw),null,2));
});
