// Reuse the frozen, previously qualified B3 functions. Execute with Node:
// node observe.mjs ../source/B3-preservation-restauration/b3.mjs
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import vm from 'node:vm';
import zlib from 'node:zlib';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const src=process.argv[2] || path.join(here,'../source/B3-preservation-restauration/b3.mjs');
const source=fs.readFileSync(src,'utf8');
const line='console.log(JSON.stringify(qualify(), null, 2));';
if(!source.trimEnd().endsWith(line))throw Error('qualified input mismatch');
const context=vm.createContext({console});
vm.runInContext(source.trimEnd().slice(0,-line.length)+
   '\nglobalThis.instrument={S,A,B,T,ED,ALL,E,P,endpoints,pop,valid,key,state,transitions,disturb,connected,cutCapacity,capacityPathOracle,functions,targets,dp,exhaustive,unbounded,costs,same};',context);
const I=context.instrument;
const names=['service','portA','portB','redundant','role_configuration','serial_configuration','full_state'];
const fields=['p','e','lock','free','stock','allowed','repl'];
const pop=I.pop;
const failure=[];
const totals={exploratory:0,holdout:0,dfs_pairs:0,continuous_dfs_pairs:0,witnesses:0,conservation_checks:0,flow_checks:0};
const rows=[];
const baseStates=[];
for(let p=0;p<16;p++) if((p&I.endpoints)===I.endpoints)for(let e=0;e<=I.ALL;e++){
  const s={p,e,lock:0,free:0,stock:0,allowed:I.ALL,repl:0};
  if(I.valid(s))baseStates.push(s);
}
if(baseStates.length!==41)throw Error('base enumeration');
let rng=28122026>>>0;
function rand(){rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng;}
const pick=a=>a[(rand()>>>8)%a.length];
const yes=()=>Boolean(rand()>>>31);
const bits=m=>Array.from({length:5},(_,i)=>i).filter(i=>m&(1<<i));
const relayIds=s=>[I.A,I.B].filter(j=>s.p&(1<<j));
function asState(k){const z=k.split(',').map(Number);return Object.fromEntries(fields.map((f,i)=>[f,z[i]]));}
function bestJoint(r,requirements){
  let best=null,key=null;
  for(const [k,c] of Object.entries(r.stateCosts||{})){
    if(requirements.every(x=>I.functions(asState(k)).includes(x))&&(best===null||c<best)){
      best=c;key=k;
    }
  }
  return {cost:best,state:key};
}
function replay(start,initial,best,H,C,keep,id){
  for(const [label,record] of Object.entries(best)){
    let state={...start},c=0;
    if(!keep.every(k=>I.functions(state).includes(k)))failure.push(id+':invalid starting invariant');
    for(const action of record.seq){
      const step=I.transitions(state).find(x=>x.a===action);
      if(!step){failure.push(id+':no transition');break;}
      const prior=state;state=step.s;c+=step.c;
      if(pop(state.e)+state.free!==pop(prior.e)+prior.free||
         pop(state.p)+pop(state.stock)!==pop(prior.p)+pop(prior.stock)||
         (prior.lock&state.lock)!==prior.lock||prior.allowed!==state.allowed)
         failure.push(id+': resource balance');
      if(!keep.every(k=>I.functions(state).includes(k)))failure.push(id+':keep violation');
      totals.conservation_checks++;
    }
    if(c!==record.cost||record.seq.length!==record.steps||c>C||record.steps>H||
       !I.targets(state,initial).includes(label))failure.push(id+':bad witness '+label);
    totals.witnesses++;
  }
}
function cmpCosts(w,z){return names.every(n=>(w[n]?.cost??null)===(z[n]?.cost??null));}
function slim(result){return Object.fromEntries(names.map(n=>[n,result.best[n]??null]));}
function status(bounded,unbounded,n){
  return bounded.best[n]?'FEASIBLE':unbounded.best[n]?'OUTSIDE_CONTRACT':'UNREACHABLE_IN_MODEL';
}
function record(corpus,regime,initial,disturbance,H,C,idx,group=null){
  const after=I.disturb(initial,disturbance);
  const beforeF=I.functions(initial), afterF=I.functions(after);
  const before=I.dp(initial,initial,H,C), bounded=I.dp(after,initial,H,C);
  const all=I.unbounded(after,initial);
  const prefix=corpus+':'+idx;
  replay(after,initial,bounded.best,H,C,[],prefix);
  replay(after,initial,all.best,Infinity,Infinity,[],prefix+':unbounded');
  let dfs=null;
  if(corpus==='exploratory'?idx%37===0:idx%13===0){
    const oracle=I.exhaustive(after,initial,H,C);totals.dfs_pairs++;
    if(!I.same(bounded,oracle))failure.push(prefix+':DP vs DFS');
    dfs={states:oracle.states,visits:oracle.visits,generated:oracle.generated};
  }
  let cont=null;
  if(beforeF.includes('service')&&afterF.includes('service')){
    const keep=['service'], cc=I.dp(after,initial,H,C,keep), cu=I.unbounded(after,initial,keep);
    replay(after,initial,cc.best,H,C,keep,prefix+':continuous');
    replay(after,initial,cu.best,Infinity,Infinity,keep,prefix+':continuous-unbounded');
    if(dfs){
      const oracle=I.exhaustive(after,initial,H,C,keep);totals.continuous_dfs_pairs++;
      if(!I.same(cc,oracle))failure.push(prefix+':continuous DP vs DFS');
    }
    cont={bounded:slim(cc),unbounded:slim(cu),states:cc.states,visits:cc.visits,generated:cc.generated,joint:bestJoint(cc,beforeF)};
  }
  if(I.cutCapacity(after)!==I.capacityPathOracle(after)||
     I.connected(after,I.S,I.T)!==(I.cutCapacity(after)>0))failure.push(prefix+':capacity oracle');
  totals.flow_checks++;
  totals[corpus]++;
  const row={id:prefix,corpus,regime,group,initial,disturbance,after,horizon:H,budget:C,
    beforeF,afterF,initial_joint:bestJoint(before,beforeF),after_joint:bestJoint(bounded,beforeF),
    before:slim(before),bounded:slim(bounded),unbounded:slim(all),
    status:Object.fromEntries(names.map(n=>[n,status(bounded,all,n)])),
    before_states:before.states,after_states:bounded.states,
    computation:{dp_visits:bounded.visits,dp_generated:bounded.generated,dijkstra_visits:all.visits,dfs,continuous:cont?{visits:cont.visits,generated:cont.generated}:null},
    continuous:cont,continuous_start_missing:beforeF.includes('service')&&!afterF.includes('service'),
    event_balance:{installed_before:pop(initial.e),installed_after:pop(after.e),free_before:initial.free,free_after:after.free,
       material_removed:pop(initial.e&~after.e),external_extra:disturbance.extra??0,salvaged:disturbance.salvage?pop(initial.e&~after.e):0,
       roles_removed:pop(initial.p&~after.p)}};
  rows.push(row);
}
let ix=0;
for(const base of baseStates){
  for(const [regime,free,stock,lock] of [['frugal',0,0,0],['prepared',1,6,0],['locked',0,6,base.e]]){
    const initial={...base,free,stock,lock};
    record('exploratory',regime,initial,{},4,4,ix++,'intact');
    const events=[];
    for(const i of bits(initial.e))events.push(['sever'+i,{sever:[i]}]);
    for(const j of relayIds(initial))events.push(['remove'+j,{remove:[j]}]);
    for(let i=0;i<5;i++)events.push(['forbid'+i,{allowed:I.ALL^(1<<i)}]);
    for(const [name,event] of events){
      for(const salvage of [false,true])for(const extra of [0,1]){
        record('exploratory',regime,initial,{...event,salvage,extra},4,4,ix++,
          I.key(initial)+':'+name);
      }
    }
  }
}
for(let i=0;i<320;i++){
  const p=[9,11,13,15][i%4];
  const available=baseStates.filter(s=>s.p===p);
  const base=pick(available);
  const initial={...base,lock:base.e&(rand()>>>8),allowed:base.e|(rand()>>>16&31),
    free:2+(yes()?1:0),stock:rand()>>>12&6,repl:p&(rand()>>>8&6)};
  const present=relayIds(initial);
  const event={remove:present.length?[pick(present)]:[],sever:[rand()>>>16&31].map(x=>x%5),
    allowed:initial.allowed&~(1<<(rand()>>>16)%5),
    salvage:yes(),extra:yes()?1:0};
  // H and C fixed by seeded draw before any oracle is called.
  const H=5+(yes()?1:0), C=pick([3,5,7]);
  record('holdout','different-composed',initial,event,H,C,i);
}
if(failure.length)throw Error(JSON.stringify(failure.slice(0,20)));
const digest=crypto.createHash('sha256').update(source).digest('hex');
function countGroup(corpus){
  const rs=rows.filter(r=>r.corpus===corpus), summary={
    rows:rs.length,targets_by_status:Object.fromEntries(names.map(n=>[n,{FEASIBLE:0,OUTSIDE_CONTRACT:0,UNREACHABLE_IN_MODEL:0}])),
    service_initial:0, service_preserved_immediately:0, service_lost_initially:0,
    service_recovered_after_loss:0, service_recovered_role_config_no:0,
    service_recovered_serial_no:0, service_recovered_full_no:0,
    role_recovered_serial_no:0, serial_recovered_full_no:0,
    joint_original_impossible_all_separately_feasible:0,
    initial_nonempty_function_set:0,
    original_joint_feasible:0, original_joint_infeasible:0,
    empty_before_function_set:0,
    available_options_before:0, available_options_after:0, lost_options:0, opened_options:0,
    nonempty_lost_rows:0,nonempty_opened_rows:0,
    continuous_rows:0, continuous_start_absent:0,
    continuous_loses_target:0, continuous_cost_increases:0,
    service_recovery_cost_hist:{}, dp_visits:0,dp_generated:0,dijkstra_visits:0,dfs_visits:0,
    same_function_cost_diff_config:0
  };
  for(const r of rs){
    for(const n of names)summary.targets_by_status[n][r.status[n]]++;
    if(r.beforeF.includes('service')){
      summary.service_initial++;
      if(r.afterF.includes('service'))summary.service_preserved_immediately++;
      else{
        summary.service_lost_initially++;
        if(r.bounded.service){
          summary.service_recovered_after_loss++;
          if(!r.bounded.role_configuration)summary.service_recovered_role_config_no++;
          if(!r.bounded.serial_configuration)summary.service_recovered_serial_no++;
          if(!r.bounded.full_state)summary.service_recovered_full_no++;
          const k=r.bounded.service.cost;
          summary.service_recovery_cost_hist[k]=(summary.service_recovery_cost_hist[k]||0)+1;
        }
      }
    }
    if(r.bounded.role_configuration&&!r.bounded.serial_configuration)summary.role_recovered_serial_no++;
    if(r.bounded.serial_configuration&&!r.bounded.full_state)summary.serial_recovered_full_no++;
    if(r.beforeF.length){
      summary.initial_nonempty_function_set++;
      if(r.after_joint.cost!==null)summary.original_joint_feasible++;
      else{
        summary.original_joint_infeasible++;
        if(r.beforeF.every(n=>r.bounded[n]))summary.joint_original_impossible_all_separately_feasible++;
      }
    }else summary.empty_before_function_set++;
    const fs=['service','portA','portB','redundant'];
    let lost=0,opened=0;
    for(const n of fs){
      if(r.before[n])summary.available_options_before++;
      if(r.bounded[n])summary.available_options_after++;
      if(r.before[n]&&!r.bounded[n])lost++;
      if(!r.before[n]&&r.bounded[n])opened++;
    }
    summary.lost_options+=lost;summary.opened_options+=opened;
    if(lost)summary.nonempty_lost_rows++;
    if(opened)summary.nonempty_opened_rows++;
    if(r.continuous_start_missing)summary.continuous_start_absent++;
    if(r.continuous){
      summary.continuous_rows++;
      if(names.some(n=>r.bounded[n]&&!r.continuous.bounded[n]))summary.continuous_loses_target++;
      if(names.some(n=>r.bounded[n]&&r.continuous.bounded[n]&&r.bounded[n].cost<r.continuous.bounded[n].cost))summary.continuous_cost_increases++;
    }
    if(r.bounded.service&&r.bounded.role_configuration&&r.bounded.service.cost<r.bounded.role_configuration.cost)summary.same_function_cost_diff_config++;
    summary.dp_visits+=r.computation.dp_visits;
    summary.dp_generated+=r.computation.dp_generated;
    summary.dijkstra_visits+=r.computation.dijkstra_visits;
    summary.dfs_visits+=r.computation.dfs?.visits??0;
  }
  return summary;
}
const groups=new Map();
for(const r of rows.filter(r=>r.corpus==='exploratory'&&r.group!=='intact')){
  if(!groups.has(r.group))groups.set(r.group,[]);
  groups.get(r.group).push(r);
}
const comparison={salvage_pairs:0,extra_pairs:0,salvage_improves_service:0,extra_improves_service:0,salvage_enables_service:0,extra_enables_service:0,salvage_worsens_service:0,extra_worsens_service:0,full_state_salvage_improves:0,full_state_extra_worsens:0,salvage_removed_material_hist:{}};
function pair(way,a,z){
  const n=way==='salvage'?'salvage':'extra';
  comparison[n+'_pairs']++;
  const aa=a.bounded.service?.cost??Infinity,zz=z.bounded.service?.cost??Infinity;
  if(zz<aa)comparison[n+'_improves_service']++;
  if(aa===Infinity&&zz!==Infinity)comparison[n+'_enables_service']++;
  if(zz>aa)comparison[n+'_worsens_service']++;
  const ff=a.bounded.full_state?.cost??Infinity,gg=z.bounded.full_state?.cost??Infinity;
  if(n==='salvage'&&gg<ff)comparison.full_state_salvage_improves++;
  if(n==='salvage'){const k=a.event_balance.material_removed; comparison.salvage_removed_material_hist[k]=(comparison.salvage_removed_material_hist[k]||0)+1;}
  if(n==='extra'&&gg>ff)comparison.full_state_extra_worsens++;
}
for(const [id,rs] of groups){
  if(rs.length!==4)throw Error('incomplete group '+id);
  for(const extra of [0,1]){
    pair('salvage',rs.find(r=>!r.disturbance.salvage&&r.disturbance.extra===extra),rs.find(r=>r.disturbance.salvage&&r.disturbance.extra===extra));
  }
  for(const salvage of [false,true]){
    pair('extra',rs.find(r=>r.disturbance.salvage===salvage&&r.disturbance.extra===0),rs.find(r=>r.disturbance.salvage===salvage&&r.disturbance.extra===1));
  }
}
const isServiceRecovery=r=>r.beforeF.includes('service')&&!r.afterF.includes('service')&&r.bounded.service;
const criteria={
  intact:r=>r.group==='intact'&&r.bounded.full_state?.cost===0,
  recovered_function_without_role:r=>isServiceRecovery(r)&&!r.unbounded.role_configuration,
  role_without_serial:r=>r.bounded.role_configuration&&!r.unbounded.serial_configuration,
  serial_without_full:r=>r.bounded.serial_configuration&&!r.unbounded.full_state,
  outside_horizon_budget:r=>r.beforeF.includes('service')&&r.status.service==='OUTSIDE_CONTRACT',
  unreachable_service:r=>r.beforeF.includes('service')&&r.status.service==='UNREACHABLE_IN_MODEL',
  continuous_stricter:r=>r.continuous&&names.some(n=>r.bounded[n]&&!r.continuous.bounded[n]),
  continuity_expensive:r=>r.continuous&&names.some(n=>r.bounded[n]&&r.continuous.bounded[n]&&r.bounded[n].cost<r.continuous.bounded[n].cost),
  opened_functions:r=>['service','portA','portB','redundant'].some(n=>!r.before[n]&&r.bounded[n]),
  joint_vs_separate:r=>r.beforeF.length&&r.beforeF.every(n=>r.bounded[n])&&r.after_joint.cost===null
};
const witnesses=Object.fromEntries(Object.entries(criteria).map(([k,f])=>[k,
  {exploratory:rows.find(r=>r.corpus==='exploratory'&&f(r))?.id??null,holdout:rows.find(r=>r.corpus==='holdout'&&f(r))?.id??null}]));
const out={schema:'B3-observations-v1',source_sha256:digest,node:process.version,totals,failure,
  exploratory:countGroup('exploratory'),holdout:countGroup('holdout'),comparisons:comparison,witnesses};
fs.writeFileSync(path.join(here,'resultats.json'),JSON.stringify(out,null,2)+'\n');
const raw=rows.map(r=>JSON.stringify(r)).join('\n')+'\n';
fs.writeFileSync(path.join(here,'observations-B3.jsonl.gz'),zlib.gzipSync(raw,{level:9,mtime:0}));
console.log(JSON.stringify({totals,summary:out,raw_sha256:crypto.createHash('sha256').update(raw).digest('hex')},null,2));
