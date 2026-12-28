
// B3: abstract modular unit-capacity cable network. No physical measurements.
// Usage: node b3.mjs > b3-output.json
const S=0,A=1,B=2,T=3;
const ED=[[S,A],[A,T],[S,B],[B,T],[A,B]];
const ALL=(1<<ED.length)-1, E=(...ids)=>ids.reduce((m,j)=>m|(1<<j),0), P=(...ids)=>ids.reduce((m,j)=>m|(1<<j),0);
const endpoints=P(S,T), pop=n=>{let c=0;while(n){c+=n&1;n>>>=1;}return c;};
function valid(s) {
 if((s.p&endpoints)!==endpoints || s.free<0 || (s.lock&~s.e) || (s.repl&~s.p) || (s.e&~s.allowed))return false;
 return ED.every(([u,v],i)=>!(s.e&(1<<i))||((s.p&P(u,v))===P(u,v)));
}
const key=s=>[s.p,s.e,s.lock,s.free,s.stock,s.allowed,s.repl].join(',');
function state(p,e,free,stock=0,lock=0,allowed=ALL,repl=0){const s={p,e,free,stock,lock,allowed,repl};if(!valid(s))throw Error('invalid');return s;}
function transitions(s){
 const out=[];
 for(let i=0;i<ED.length;i++){
  const [u,v]=ED[i], bit=1<<i;
  if(s.e&bit){if(!(s.lock&bit))out.push({a:'disconnect:'+i,c:1,s:{...s,e:s.e^bit,free:s.free+1}});}
  else if(s.free>0&&(s.allowed&bit)&&((s.p&P(u,v))===P(u,v)))out.push({a:'connect:'+i,c:1,s:{...s,e:s.e|bit,free:s.free-1}});
 }
 for(const j of [A,B]){const bit=1<<j;if(!(s.p&bit)&&(s.stock&bit))out.push({a:'install:'+j,c:2,s:{...s,p:s.p|bit,stock:s.stock^bit,repl:s.repl|bit}});}
 for(const t of out){
  if(!valid(t.s)||pop(t.s.e)+t.s.free!==pop(s.e)+s.free||((t.s.lock&s.lock)!==s.lock)||t.s.allowed!==s.allowed)throw Error('transition invariant');
 }
 return out;
}
function disturb(s,{remove=[],sever=[],salvage=false,extra=0,allowed=null,stock=null,lock=null}={}){
 let p=s.p,e=s.e,free=s.free,repl=s.repl;
 for(const j of remove){if(j===S||j===T)throw Error('terminal loss outside class');p&=~(1<<j);repl&=~(1<<j);}
 for(let i=0;i<ED.length;i++){const [u,v]=ED[i];if(sever.includes(i)||((p&P(u,v))!==P(u,v))||(allowed!==null&&!(allowed&(1<<i))))e&=~(1<<i);}
 if(salvage)free+=pop(s.e^e);
 return state(p,e,free+extra,stock===null?s.stock:stock,(lock===null?s.lock:lock)&e,allowed===null?s.allowed:allowed,repl);
}
function connected(s,a,z){if(!(s.p&(1<<a))||!(s.p&(1<<z)))return false;let seen=1<<a;
 for(let k=0;k<4;k++)for(let i=0;i<ED.length;i++)if(s.e&(1<<i)){const [u,v]=ED[i];if(seen&(1<<u))seen|=1<<v;if(seen&(1<<v))seen|=1<<u;}return !!(seen&(1<<z));}
function cutCapacity(s){let best=ED.length;for(let m=0;m<16;m++)if((m&1)&&!(m&(1<<T))){let c=0;for(let i=0;i<ED.length;i++)if(s.e&(1<<i)){const [u,v]=ED[i];if(Boolean(m&(1<<u))!==Boolean(m&(1<<v)))c++;}best=Math.min(best,c);}return best;}
function paths(s,from=S,to=T){const out=[];function walk(u,seen,used){if(u===to){out.push(used);return;}ED.forEach(([a,z],i)=>{if(!(s.e&(1<<i)))return;const v=a===u?z:z===u?a:-1;if(v>=0&&!(seen&(1<<v)))walk(v,seen|(1<<v),used|(1<<i));});}walk(from,1<<from,0);return out;}
function capacityPathOracle(s){let best=0,ps=paths(s);function dfs(i,used,n){best=Math.max(best,n);for(let j=i;j<ps.length;j++)if(!(used&ps[j]))dfs(j+1,used|ps[j],n+1);}dfs(0,0,0);return best;}
function functions(s){return [connected(s,S,T)&&'service',connected(s,S,A)&&'portA',connected(s,S,B)&&'portB',cutCapacity(s)>=2&&'redundant'].filter(Boolean);}
function targets(s,initial){return [...functions(s),...(s.p===initial.p&&s.e===initial.e?['role_configuration']:[]),...(s.p===initial.p&&s.e===initial.e&&s.repl===initial.repl?['serial_configuration']:[]),...(key(s)===key(initial)?['full_state']:[])];}
function update(best,s,c,seq,initial){for(const t of targets(s,initial))if(!(t in best)||c<best[t].cost)best[t]={cost:c,steps:seq.length,seq};}
function dp(s,initial,H,C,keep=[]){
 let frontier=new Map([[key(s),{s,c:0,seq:[]}]]),best={},seen=new Set(),stateCosts={};let visits=0,generated=0;
 if(!keep.every(k=>functions(s).includes(k)))return {best,states:0,visits,generated};
 for(let h=0;h<=H;h++){const nxt=new Map();for(const r of frontier.values()){
  visits++;seen.add(key(r.s));stateCosts[key(r.s)]=Math.min(stateCosts[key(r.s)]??Infinity,r.c);update(best,r.s,r.c,r.seq,initial);
  if(h===H)continue;
  for(const t of transitions(r.s)){generated++;const c=r.c+t.c;if(c>C||!keep.every(k=>functions(t.s).includes(k)))continue;const id=key(t.s);if(!nxt.has(id)||nxt.get(id).c>c)nxt.set(id,{s:t.s,c,seq:[...r.seq,t.a]});}
 }frontier=nxt;}return {best,states:seen.size,visits,generated,stateCosts};
}
function exhaustive(s,initial,H,C,keep=[]){
 const best={},states=new Set(),stateCosts={};let visits=0,generated=0;
 if(!keep.every(k=>functions(s).includes(k)))return {best,states:0,visits,generated};
 function visit(st,c,seq){visits++;states.add(key(st));stateCosts[key(st)]=Math.min(stateCosts[key(st)]??Infinity,c);update(best,st,c,seq,initial);if(seq.length===H)return;
  for(const t of transitions(st)){generated++;if(c+t.c<=C&&keep.every(k=>functions(t.s).includes(k)))visit(t.s,c+t.c,[...seq,t.a]);}}
 visit(s,0,[]);return {best,states:states.size,visits,generated,stateCosts};
}
function unbounded(s,initial,keep=[]){
 let q=[{s,c:0,seq:[]}],dist=new Map([[key(s),0]]),best={},visits=0;
 if(!keep.every(k=>functions(s).includes(k)))return {best,states:0,visits};
 while(q.length){q.sort((x,y)=>x.c-y.c);const r=q.shift();if(dist.get(key(r.s))!==r.c)continue;visits++;update(best,r.s,r.c,r.seq,initial);
  for(const t of transitions(r.s)){if(!keep.every(k=>functions(t.s).includes(k)))continue;const id=key(t.s),c=r.c+t.c;if(!dist.has(id)||dist.get(id)>c){dist.set(id,c);q.push({s:t.s,c,seq:[...r.seq,t.a]});}}
 }return {best,states:dist.size,visits};
}
const costs=x=>Object.fromEntries(Object.entries(x.best).sort(([a],[z])=>a.localeCompare(z)).map(([k,v])=>[k,v.cost]));
const profile=x=>JSON.stringify(Object.entries(x.stateCosts||{}).sort(([a],[z])=>a.localeCompare(z)));
const same=(a,z)=>JSON.stringify(costs(a))===JSON.stringify(costs(z))&&a.states===z.states&&profile(a)===profile(z);
function qualify(){
 const init=state(P(S,A,T),E(0,1),0,P(B));
 const red=state(P(S,A,B,T),E(0,1,2,3),0,0);
 const locked=state(P(S,A,B,T),E(0,4),0,0,E(0,4));
 const cases=[
 ['intact',init,init,4,4,[],0,0],
 ['sever_salvaged',init,disturb(init,{sever:[0],salvage:true}),4,4,[],1,1],
 ['loss_A_alternate_B',init,disturb(init,{remove:[A],salvage:true}),5,5,[],4,null],
 ['loss_A_budget3',init,disturb(init,{remove:[A],salvage:true}),5,3,[],null,null],
 ['loss_A_spare_A',init,disturb(init,{remove:[A],salvage:true,stock:P(A)}),5,5,[],4,4],
 ['components_present_cables_lost',init,disturb(init,{sever:[0,1]}),5,5,[],null,null],
 ['supplementary_cable',init,disturb(init,{sever:[0],extra:1}),4,4,[],1,1],
 ['locked_relations',init,locked,5,5,[],null,null],
 ['same_components_good_relations',init,state(P(S,A,B,T),E(0,1),0,0,E(0,1)),5,5,[],0,null],
 ['same_components_unlock_control',init,{...locked,lock:0},5,5,[],2,null],
 ['topology_restriction',init,disturb(init,{sever:[1],salvage:true,allowed:E(0,2,4)}),5,5,[],null,null],
 ['redundancy_loss',red,disturb(red,{sever:[0]}),4,4,[],0,null],
 ['redundancy_repaired',red,disturb(red,{sever:[0],extra:1}),4,4,['service'],0,1]
 ];
 const outputs=[],generatedRows=[];let checks=0,generatedChecks=0,flowChecks=0,totalDP=0,totalDFS=0;const fail=[];
 function check(id,ini,st,H,C,keep,expectF,expectConfig){
  const d=dp(st,ini,H,C,keep),f=exhaustive(st,ini,H,C,keep),u=unbounded(st,ini,keep);checks++;totalDP+=d.visits;totalDFS+=f.visits;
  if(!same(d,f))fail.push(id+': oracle mismatch');
  if(expectF!==undefined&&(d.best.service?.cost??null)!==expectF)fail.push(id+': analytical service');
  if(expectConfig!==undefined&&(d.best.role_configuration?.cost??null)!==expectConfig)fail.push(id+': analytical config');
  if(d.best.service&&(!u.best.service||u.best.service.cost>d.best.service.cost))fail.push(id+': unbounded oracle inconsistency');
  return {id,initial:ini,after:st,horizon:H,budget:C,keep,functions_before:functions(ini),functions_after:functions(st),accessible_before:costs(dp(ini,ini,H,C,keep)),bounded:d,exhaustive:{states:f.states,visits:f.visits,generated:f.generated},unbounded:u,restoration_status:d.best.service?'FEASIBLE':u.best.service?'OUTSIDE_HORIZON_OR_BUDGET':'UNREACHABLE_IN_FINITE_MODEL'};
 }
 for(const c of cases)outputs.push(check(...c));
 // deterministic generated controls over all admissible role-presence patterns and edge subsets.
 for(let p=0;p<16;p++)if((p&endpoints)===endpoints)for(let e=0;e<=ALL;e++){
  const base={p,e,lock:0,free:1,stock:P(A,B),allowed:ALL,repl:0};if(!valid(base))continue;
  flowChecks++;const cut=cutCapacity(base),route=capacityPathOracle(base);if(cut!==route||(connected(base,S,T)!==(cut>0)))fail.push('flow '+key(base));
  for(const lock of [0,e])for(const free of [0,1]){const st={...base,lock,free};const q=check('generated:'+key(st),init,st,3,3,[],undefined,undefined);generatedRows.push({state:st,dpCosts:costs(q.bounded),states:q.bounded.states,dpVisits:q.bounded.visits,enumVisits:q.exhaustive.visits,status:q.restoration_status});generatedChecks++;}
 }
 // all reversible connect/disconnect transitions with free stock preserve resource vector and can be inverted in one step.
 let inverses=0,installations=0;
 for(let p=0;p<16;p++)if((p&endpoints)===endpoints)for(let e=0;e<=ALL;e++){
  const st={p,e,lock:0,free:1,stock:P(A,B),allowed:ALL,repl:0};if(!valid(st))continue;
  for(const t of transitions(st)){
   if(t.a.startsWith('install:')){installations++;if(pop(t.s.p)+pop(t.s.stock)!==pop(st.p)+pop(st.stock))fail.push('stock conservation');}
   else {inverses++;if(!transitions(t.s).some(r=>key(r.s)===key(st)))fail.push('reverse');}
  }
 }
 return {schema:'B3-v1',units:{cost:'synthetic action effort: connect/disconnect=1, install=2',steps:'count',resources:'cables and spare role-types, not joules'},raw:outputs,generatedRows,checks:{named:cases.length,generated:generatedChecks,oracle_pairs:checks,flowChecks,inverses,installations,totalDP,totalDFS,fail},notes:'Grid finite, serial proxy repl bit, no physical validation; complete model unreachable distinct from contract horizon/budget.'};
}

console.log(JSON.stringify(qualify(), null, 2));
