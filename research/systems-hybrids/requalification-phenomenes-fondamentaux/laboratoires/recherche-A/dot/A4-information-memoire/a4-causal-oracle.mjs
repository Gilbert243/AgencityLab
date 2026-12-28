// A4: Exact finite causal policy instrument. Node ESM; no dependencies.
// All costs are abstract units. World=(history identity h, material p, state q).
// Run: node a4-causal-oracle.mjs > a4-results.json
function rng(seed) {let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;};}
function worlds(model) {
 return Array.from({length:model.H*model.P},(_,id)=>({id,h:Math.floor(id/model.P),p:id%model.P,q:model.initial?.[Math.floor(id/model.P)]?.[id%model.P]??0}));
}
function config(over={}) {return {steps:3,abstractBudget:3,historyReads:0,materialReads:0,historyBits:0,sensorBits:1,visibleQ:false,visibleInitial:false,continuous:true,...over};}
function admissible(model,world) {return model.old[world.h][world.q];}
function terminal(model,world) {return admissible(model,world)&&model.goal[world.p][world.q];}
function actionList(model,settings) {
 const actions=model.moveCost.map((cost,index)=>({key:'move:'+index,kind:'move',index,cost}));
 if(settings.historyReads>0)actions.push({key:'history',kind:'history',cost:model.historyCost});
 if(settings.materialReads>0)actions.push({key:'material',kind:'material',cost:model.sensorCost});
 return actions;
}
function advance(model,settings,world,action) {
 if(action.kind==='history')return {world,obs:'h:'+world.h};
 if(action.kind==='material')return {world,obs:'p:'+(world.p%(2**settings.sensorBits))};
 const q=model.trans[world.p][world.q][action.index];
 if(q<0)return null;const next={...world,q};
 if(settings.continuous&&!admissible(model,next))return null;
 return {world:next,obs:settings.visibleQ?'q:'+q:'move'};
}
function partition(list,key) {
 const map=new Map(); for(const item of list){const k=key(item);if(!map.has(k))map.set(k,[]);map.get(k).push(item);}
 return [...map.values()];
}
function causalPolicy(model,settings,initial) {
 const actions=actionList(model,settings),memo=new Map();let visits=0,edges=0;
 function solve(belief,steps,abstractBudget,historyReads,materialReads) {
   const key=[belief.map(w=>w.id+':'+w.q).join(','),steps,abstractBudget,historyReads,materialReads].join('|');
   if(memo.has(key))return memo.get(key);
   visits++;
   if(belief.every(w=>terminal(model,w))){const stop={action:'STOP'};memo.set(key,stop);return stop;}
   if(steps===0){memo.set(key,null);return null;}
   for(const action of actions){
     if(action.cost>abstractBudget||(action.kind==='history'&&historyReads===0)||(action.kind==='material'&&materialReads===0))continue;
     const next=belief.map(w=>advance(model,settings,w,action));edges++;
     if(next.some(t=>!t))continue;
     const children={};let ok=true;
     for(const group of partition(next,t=>t.obs)){
       const child=solve(group.map(t=>t.world),steps-1,abstractBudget-action.cost,historyReads-Number(action.kind==='history'),materialReads-Number(action.kind==='material'));
       if(child===null){ok=false;break;}
       children[group[0].obs]=child;
     }
     if(ok){const node={action:action.key,children};memo.set(key,node);return node;}
   }
   memo.set(key,null);return null;
 }
 const policy=solve(initial,settings.steps,settings.abstractBudget,settings.historyReads,settings.materialReads);
 return {ok:policy!==null,policy,visits,edges};
}
// Independent brute oracle: enumerate complete successful execution traces for each
// world, then find one trace/world with common action choices until observations diverge.
// No belief transition, recursion memo or causalPolicy call.
function traceOracle(model,settings,initial) {
 let traceCount=0,comparisons=0;
 function oneWorld(start) {
   const rows=[], choices=model.moveCost.map((cost,index)=>({key:'move:'+index,cost,code:index}));
   if(settings.historyReads>0)choices.push({key:'history',cost:model.historyCost,code:-2});
   if(settings.materialReads>0)choices.push({key:'material',cost:model.sensorCost,code:-3});
   function walk(q,steps,abstractBudget,hr,mr,trace) {
     if(model.old[start.h][q]&&model.goal[start.p][q])rows.push([...trace,{action:'STOP',obs:null}]);
     if(steps<1)return;
     for(const action of choices) {
       if(action.cost>abstractBudget||(action.code===-2&&hr<1)||(action.code===-3&&mr<1))continue;
       let nq=q,obs;
       if(action.code===-2)obs='h:'+start.h;
       else if(action.code===-3)obs='p:'+(start.p%(2**settings.sensorBits));
       else {nq=model.trans[start.p][q][action.code];if(nq<0||(settings.continuous&&!model.old[start.h][nq]))continue;obs=settings.visibleQ?'q:'+nq:'move';}
       walk(nq,steps-1,abstractBudget-action.cost,hr-Number(action.code===-2),mr-Number(action.code===-3),[...trace,{action:action.key,obs}]);
     }
   }
   walk(start.q,settings.steps,settings.abstractBudget,settings.historyReads,settings.materialReads,[]);
   traceCount+=rows.length;return rows;
 }
 function compatible(first,second) {
   comparisons++;
   for(let j=0;j<Math.min(first.length,second.length);j++){
     if(first[j].action!==second[j].action)return false;
     if(first[j].obs!==second[j].obs)return true;
   }
   return first.length===second.length;
 }
 const options=initial.map(oneWorld).sort((first,second)=>first.length-second.length);
 function choose(index,chosen) {
   if(index===options.length)return true;
   for(const candidate of options[index]){
     if(chosen.every(row=>compatible(row,candidate))&&choose(index+1,[...chosen,candidate]))return true;
   }
   return false;
 }
 return {ok:choose(0,[]),traceCount,comparisons};
}
// Execute policy on each concrete world and independently verify costs and safety.
function verifyPolicy(model,settings,initial,node) {
 if(!node)return null; const costs=[];
 for(const original of initial) {
   let w={...original},steps=settings.steps,abstractBudget=settings.abstractBudget,hr=settings.historyReads,mr=settings.materialReads,current=node,moves=0,tempLoss=false;
   while(current.action!=='STOP') {
     const action=actionList(model,settings).find(a=>a.key===current.action);
     if(!action||steps<1||abstractBudget<action.cost)return null;
     if(action.kind==='history'&&--hr<0)return null;
     if(action.kind==='material'&&--mr<0)return null;
     const next=advance(model,settings,w,action);
     if(!next||!current.children[next.obs])return null;
     w=next.world;current=current.children[next.obs];steps--;abstractBudget-=action.cost;moves+=Number(action.kind==='move');tempLoss||=!model.old[w.h][w.q];
   }
   if(!terminal(model,w))return null;
   costs.push({id:original.id,moves,steps:settings.steps-steps,abstractCost:settings.abstractBudget-abstractBudget,historyReads:settings.historyReads-hr,materialReads:settings.materialReads-mr,temporaryLoss:tempLoss,restored:tempLoss});
 }
 return costs;
}
// Diagnostic representation of the constructed policy (not minimal memory).
function policySize(node) {
 const unique=new Set();let treeNodes=0,treeEdges=0;
 function visit(current){treeNodes++;unique.add(current);for(const child of Object.values(current.children||{})){treeEdges++;visit(child);}}
 visit(node);
 return {treeNodes,treeEdges,uniqueDagNodes:unique.size,policyJsonBytes:JSON.stringify(node).length};
}
function assess(model,settings,checkBrute=true) {
 const all=worlds(model),out={O0:true,O1:true,O1Terminal:true,O1Continuous:true,O2:true,O2History:true,O3:true,static:[],groups:[],chanceChecks:0,chanceVisits:0,visits:0,edges:0,bruteGroups:0,traceCount:0,comparisons:0,verifiedWorlds:0};
 if(all.some(w=>!admissible(model,w)))throw new Error('initial old capacity absent');
 for(const world of all){
   const feasible=model.old[world.h].some((safe,q)=>safe&&model.goal[world.p][q]);
   out.static.push(feasible);out.O0&&=feasible;
 }
 const observeInitial=w=>settings.visibleInitial?':q'+w.q:'';
 const singletons=all.map(w=>[w]);
 const types=[['O1',singletons,settings],['O1Other',singletons,{...settings,continuous:!settings.continuous}],['O2History',partition(all,w=>w.h+observeInitial(w)),settings],['O3',partition(all,w=>w.h%(2**settings.historyBits)+observeInitial(w)),settings]];
 out.O1Other=true;
 for(const [name,groups,contract] of types) {
   const row={oracle:name,continuous:contract.continuous,worlds:[],ok:[],costs:[],uniformChance:[],policySizes:[]};
   for(const group of groups){
     const result=causalPolicy(model,contract,group);row.worlds.push(group.map(w=>w.id));row.ok.push(result.ok);out[name]&&=result.ok;
     out.visits+=result.visits;out.edges+=result.edges;
     if(name==='O3'){const chance=chanceOracle(model,contract,group);row.uniformChance.push(chance);out.chanceChecks++;out.chanceVisits+=chance.visits;if((chance.numerator===chance.denominator)!==result.ok)throw new Error('chance/robust mismatch');}
     if(result.ok){const verified=verifyPolicy(model,contract,group,result.policy);if(!verified)throw new Error('policy replay failed');row.costs.push(verified);row.policySizes.push(policySize(result.policy));out.verifiedWorlds+=group.length;}else {row.costs.push(null);row.policySizes.push(null);}
     if(checkBrute){const other=traceOracle(model,contract,group);out.bruteGroups++;out.traceCount+=other.traceCount;out.comparisons+=other.comparisons;if(other.ok!==result.ok)throw new Error('oracle divergence');}
   }
   out.groups.push(row);
 }
 out.O1Continuous=settings.continuous?out.O1:out.O1Other;out.O1Terminal=settings.continuous?out.O1Other:out.O1;
 out.O2=out.O1; // All relevant world information, deterministic model: full-information policy iff path.
 delete out.O1Other;
 if((out.O3&&!out.O2History)||(out.O2History&&!out.O2)||(out.O1Continuous&&!out.O1Terminal)||(out.O1Terminal&&!out.O0))throw new Error('non-nested oracles');
 return out;
}
function generate(seed,H,P,Q,A) {
 const random=rng(seed),old=Array.from({length:H},()=>Array.from({length:Q},(_,q)=>q===0||random(10)<7));
 const goal=Array.from({length:P},()=>Array.from({length:Q},(_,q)=>q!==0&&random(10)<4));
 for(let p=0;p<P;p++)if(!goal[p].includes(true))goal[p][1+random(Q-1)]=true;
 // Each move can fail (-1) or arrive in any material state. Support p is hidden.
 const trans=Array.from({length:P},()=>Array.from({length:Q},()=>Array.from({length:A},()=>{const x=random(Q+2);return x<Q?x:-1;})));
 const moveCost=Array.from({length:A},()=>1+random(2));
 return {H,P,Q,A,old,goal,trans,moveCost,historyCost:1+random(2),sensorCost:1+random(2)};
}
function analyticModels() {
 // Physical path barrier, old task identity gap, material observation gap, free observed move.
 return [
   {name:'physical-barrier',model:{H:1,P:1,Q:3,A:1,old:[[true,false,true]],goal:[[false,false,true]],trans:[[[1],[2],[-1]]],moveCost:[1],historyCost:1,sensorCost:1},
     trials:[{settings:config({steps:2,abstractBudget:2}),expected:[true,false,false,false]},{settings:config({steps:2,abstractBudget:2,continuous:false}),expected:[true,true,true,true]}]},
   {name:'history-gap',model:{H:2,P:1,Q:3,A:2,old:[[true,true,false],[true,false,true]],goal:[[false,true,true]],trans:[[[1,2],[-1,-1],[-1,-1]]],moveCost:[1,1],historyCost:1,sensorCost:1},
     trials:[{settings:config({steps:2,abstractBudget:2}),expected:[true,true,true,false]},{settings:config({steps:2,abstractBudget:2,historyBits:1}),expected:[true,true,true,true]},{settings:config({steps:2,abstractBudget:2,historyReads:1}),expected:[true,true,true,true]},{settings:config({steps:2,abstractBudget:1,historyReads:1}),expected:[true,true,true,false]}]},
   {name:'material-gap',model:{H:1,P:2,Q:3,A:2,old:[[true,true,false]],goal:[[false,true,false],[false,true,false]],trans:[[[1,2],[-1,-1],[-1,-1]],[[2,1],[-1,-1],[-1,-1]]],moveCost:[1,1],historyCost:1,sensorCost:1},
     trials:[{settings:config({steps:2,abstractBudget:2}),expected:[true,true,false,false]},{settings:config({steps:2,abstractBudget:2,materialReads:1}),expected:[true,true,true,true]},{settings:config({steps:2,abstractBudget:2,materialReads:1,sensorBits:0}),expected:[true,true,false,false]},{settings:config({steps:2,abstractBudget:1,materialReads:1}),expected:[true,true,false,false]}]},
   {name:'visible-motion',model:{H:1,P:2,Q:5,A:3,old:[[true,true,true,true,false]],goal:[[false,false,false,true,false],[false,false,false,true,false]],trans:[[[1,-1,-1],[-1,3,4],[-1,3,4],[-1,-1,-1],[-1,-1,-1]],[[2,-1,-1],[-1,4,3],[-1,4,3],[-1,-1,-1],[-1,-1,-1]]],moveCost:[1,1,1],historyCost:1,sensorCost:1},
     trials:[{settings:config({steps:2,abstractBudget:2,visibleQ:false}),expected:[true,true,false,false]},{settings:config({steps:2,abstractBudget:2,visibleQ:true}),expected:[true,true,true,true]}]}
 ];
}
// Diagnostic chance criterion: uniform prior on the explicit finite worlds, invalid or
// unsafe attempted moves count as failures. This is NOT the robust safety contract.
function chanceOracle(model,settings,initial) {
 const actions=actionList(model,settings),memo=new Map();let visits=0;
 function optimize(candidates,steps,budget,hr,mr){
  const key=[candidates.map(w=>w.id+':'+w.q).join(','),steps,budget,hr,mr].join('|');
  if(memo.has(key))return memo.get(key);visits++;
  let best=candidates.filter(w=>terminal(model,w)).length;
  if(steps>0&&best<candidates.length)for(const action of actions){
   if(action.cost>budget||(action.kind==='history'&&hr===0)||(action.kind==='material'&&mr===0))continue;
   // Invalid branches are explicit failures, never reweighted away.
   const next=candidates.map(w=>advance(model,settings,w,action)).filter(t=>t!==null);
   let successes=0;
   for(const group of partition(next,t=>t.obs))successes+=optimize(group.map(t=>t.world),steps-1,budget-action.cost,hr-Number(action.kind==='history'),mr-Number(action.kind==='material'));
   best=Math.max(best,successes);if(best===candidates.length)break;
  }
  memo.set(key,best);return best;
 }
 return {numerator:optimize(initial,settings.steps,settings.abstractBudget,settings.historyReads,settings.materialReads),denominator:initial.length,visits};
}
function boundedOracle(model,settings,initial,maxVisits) {
 const actions=actionList(model,settings),memo=new Map();let visits=0;
 function search(belief,steps,abstractBudget,hr,mr){
  const key=[belief.map(w=>w.id+':'+w.q).join(','),steps,abstractBudget,hr,mr].join('|');
  if(memo.has(key))return memo.get(key);
  if(visits>=maxVisits)return 'UNKNOWN';
  visits++;
  if(belief.every(w=>terminal(model,w))){memo.set(key,'YES');return 'YES';}
  if(steps===0){memo.set(key,'NO');return 'NO';}
  let unknown=false;
  for(const action of actions){
   if(action.cost>abstractBudget||(action.kind==='history'&&hr===0)||(action.kind==='material'&&mr===0))continue;
   const next=belief.map(w=>advance(model,settings,w,action));if(next.some(t=>!t))continue;
   let failed=false,partial=false;
   for(const group of partition(next,t=>t.obs)){
    const status=search(group.map(t=>t.world),steps-1,abstractBudget-action.cost,hr-Number(action.kind==='history'),mr-Number(action.kind==='material'));
    if(status==='NO'){failed=true;break;}
    if(status==='UNKNOWN')partial=true;
   }
   if(!failed&&!partial){memo.set(key,'YES');return 'YES';}
   if(!failed&&partial)unknown=true;
  }
  if(unknown)return 'UNKNOWN';
  memo.set(key,'NO');return 'NO';
 }
 return {status:search(initial,settings.steps,settings.abstractBudget,settings.historyReads,settings.materialReads),visits};
}
function pattern(row){return [row.O0,row.O1,row.O2History,row.O3].map(Number).join('');}
function tagModel() {
 // Two physically different initial states expose an old-task tag without evoking a bit
 // count from physical dimensions. Both initial states are safe for both histories.
 return {H:2,P:1,Q:4,A:2,old:[[true,true,true,false],[true,true,false,true]],goal:[[false,false,true,true]],initial:[[0],[1]],
 trans:[[[2,3],[2,3],[-1,-1],[-1,-1]]],moveCost:[1,1],historyCost:1,sensorCost:1};
}
function jointModel() {
 // The full-information case requires selecting one of four h,p-specific terminal states.
 return {H:2,P:2,Q:5,A:4,old:[[true,true,true,false,false],[true,false,false,true,true]],goal:[[false,true,false,true,false],[false,false,true,false,true]],
 trans:Array.from({length:2},()=>[[1,2,3,4],[-1,-1,-1,-1],[-1,-1,-1,-1],[-1,-1,-1,-1],[-1,-1,-1,-1]]),moveCost:[1,1,1,1],historyCost:1,sensorCost:2};
}
function main() {
 const output={contract:'Finite deterministic worlds; strong causal reachability under explicit observation and resource budgets',analytic:[],factorial:[],generated:[],heldout:[],computeCutoffs:{trials:0,rows:[],statuses:{YES:0,NO:0,UNKNOWN:0},divergence:0},totals:{trials:0,chanceChecks:0,chanceVisits:0,bruteGroups:0,traceCount:0,comparisons:0,visits:0,edges:0,verifiedWorlds:0,divergence:0}};
 function record(target,entry,model,settings,expected){
   const result=assess(model,settings,true);
   if(expected&&expected.map(Number).join('')!==pattern(result))throw new Error('analytic mismatch '+entry.name+' '+pattern(result));
   target.push({...entry,settings,pattern:pattern(result),result});
   // An explicit work limit is a computation status, not physical nonreachability.
   if(target===output.analytic||target===output.factorial){
    const groups=partition(worlds(model),w=>String(w.h%(2**settings.historyBits))+(settings.visibleInitial?':q'+w.q:''));
    for(let i=0;i<groups.length;i++)for(const cap of [0,1,4,16]){
     const partial=boundedOracle(model,settings,groups[i],cap);
     const exact=result.groups.find(row=>row.oracle==='O3').ok[i];
     if((partial.status==='YES'&&!exact)||(partial.status==='NO'&&exact))throw new Error('cutoff divergence');
     output.computeCutoffs.trials++;output.computeCutoffs.statuses[partial.status]++;
     output.computeCutoffs.rows.push({name:entry.name,index:entry.index,group:i,cap,expected:exact,...partial});
     if(partial.visits>cap)throw new Error('visit cap exceeded');
    }
   }
   output.totals.trials++;
   for(const key of ['chanceChecks','chanceVisits','bruteGroups','traceCount','comparisons','visits','edges','verifiedWorlds'])output.totals[key]+=result[key];
   return result;
 }
 for(const {name,model,trials} of analyticModels())for(let i=0;i<trials.length;i++)record(output.analytic,{name,index:i,model},model,trials[i].settings,trials[i].expected);
 const tag=tagModel();
 record(output.analytic,{name:'initial-physical-tag',index:0,model:tag},tag,config({steps:1,abstractBudget:1,visibleInitial:false}),[true,true,true,false]);
 record(output.analytic,{name:'initial-physical-tag',index:1,model:tag},tag,config({steps:1,abstractBudget:1,visibleInitial:true}),[true,true,true,true]);
 const joint=jointModel();let factorialIndex=0;
 for(let steps=1;steps<=3;steps++)for(let abstractBudget=1;abstractBudget<=4;abstractBudget++)for(let historyBits=0;historyBits<=1;historyBits++)
 for(let historyReads=0;historyReads<=1;historyReads++)for(let materialReads=0;materialReads<=1;materialReads++)for(let sensorBits=0;sensorBits<=1;sensorBits++){
   const settings=config({steps,abstractBudget,historyBits,historyReads,materialReads,sensorBits});
   const needHistory=historyBits===0,needMaterial=true;
   const needHRead=needHistory?1:0,needMRead=needMaterial?1:0;
   const analyticExpected=(!needHistory||historyReads>=1)&&materialReads>=1&&sensorBits>=1&&steps>=1+needHRead+needMRead&&abstractBudget>=1+needHRead+2*needMRead;
   const result=record(output.factorial,{name:'joint-hidden-history-and-material',index:factorialIndex++},joint,settings);
   if(result.O3!==analyticExpected)throw new Error('joint resource closed-form disagreement');
 }
 output.factorialModel=joint;
 // Distinct generator seeds, fixed finite size; no hyperparameter tuning on either split.
 for(const [name,start,count] of [['generated',1001,64],['heldout',90001,32]])for(let z=0;z<count;z++){
   const seed=start+z*997,H=z%3===0?4:2,P=z%4===0?3:2,Q=4+z%3,A=2+z%2;
   const model=generate(seed,H,P,Q,A),maxBits=Math.ceil(Math.log2(H)),base=config({steps:2+z%3,abstractBudget:3+z%4,visibleQ:z%2===0,continuous:z%5!==0,materialReads:z%3===0?0:1,sensorBits:z%4===0?1:2});
   const variants=[{...base,historyBits:0,historyReads:0},{...base,historyBits:1,historyReads:0},{...base,historyBits:maxBits,historyReads:0},{...base,historyBits:0,historyReads:1}];
   const results=variants.map((settings,index)=>record(output[name],{seed,H,P,Q,A,index},model,settings));
   if(results[0].O3&&!results[1].O3||results[1].O3&&!results[2].O3||results[0].O3&&!results[3].O3)throw new Error('information monotonicity');
   if(results[2].O3!==results[2].O2History)throw new Error('full bit mismatch');
 }
 const tally=rows=>rows.reduce((counts,row)=>(counts[row.pattern]=(counts[row.pattern]||0)+1,counts),{});
 const sizes=[...output.analytic,...output.factorial,...output.generated,...output.heldout].flatMap(row=>row.result.groups.filter(group=>group.oracle==='O3').flatMap(group=>group.policySizes)).filter(x=>x!==null);
 output.policyRepresentation={successfulO3Groups:sizes.length,totalTreeNodes:sizes.reduce((sum,x)=>sum+x.treeNodes,0),totalTreeEdges:sizes.reduce((sum,x)=>sum+x.treeEdges,0),totalUniqueDagNodes:sizes.reduce((sum,x)=>sum+x.uniqueDagNodes,0),totalPolicyJsonBytes:sizes.reduce((sum,x)=>sum+x.policyJsonBytes,0),maxPolicyJsonBytes:Math.max(...sizes.map(x=>x.policyJsonBytes))};
 output.summary={analytic:tally(output.analytic),factorial:tally(output.factorial),generated:tally(output.generated),heldout:tally(output.heldout)};
 return output;
}
const result=main();
console.log(JSON.stringify(result,null,2));
