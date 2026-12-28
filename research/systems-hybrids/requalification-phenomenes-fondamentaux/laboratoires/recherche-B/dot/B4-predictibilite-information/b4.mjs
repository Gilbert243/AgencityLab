
// B4: a reconfigurable harness with two orientation sockets, hidden permutation and output health.
// Abstract Boolean continuity, one/two keys and integer effort/clock. Not a physical experiment.
// Usage: node b4.mjs > b4-output.json
const DEMANDS=[1,2,3]; // bitmasks X,Y,both; before decision base service is separate
const INITIAL=[0,1,2,3]; // no orientation (wait), orient0, orient1, both
const RECOURSE=['stop','switch','add0','add1'];
const pop=x=>((x&1)?1:0)+((x&2)?1:0);
function outputs(mask,w){return ((w.perm?((mask&1)<<1)|((mask&2)>>1):mask)&w.health);}
function initialActions(c){return INITIAL.filter(a=>(a||c.wait)&&pop(a)<=c.keys&&pop(a)<=c.H&&pop(a)<=c.C);}
function recourse(mask,c,r){const init=pop(mask);let next=mask,keys=init,effort=init,steps=init;
 if(r==='switch'){if(!c.reversible||init!==1)return null;next=mask^3;effort++;steps++;}
 else if(r==='add0'||r==='add1'){const bit=r==='add0'?1:2;if(mask&bit)return null;next=mask|bit;keys++;effort++;steps++;}
 if(keys>c.keys||effort>c.C||steps>c.H)return null;
 return {next,keys,effort,steps};}
function ok(w,d,a,r,c){const s=recourse(a,c,r);return !!s&&((outputs(s.next,w)&d)===d);}
function observation(w,kind,width){if(kind==='none')return 'base';
 if(kind==='continuity')return 'q'+Math.floor((w.perm?3:1)/width); // normalized ideal values 1/4 and 3/4, width in quarters
 if(kind==='health')return 'health'+w.health;
 if(kind==='global')return w.perm+'/'+w.health;
 throw Error('unknown observation');}
function obsCost(kind,width){return kind==='none'?0:kind==='continuity'?(width>2?1:2):kind==='health'?2:3;}
function worlds(healths){return healths.flatMap(health=>[0,1].map(perm=>({perm,health,id:perm+'/'+health})));}
function cells(c,kind,width){const m=new Map();for(const w of c.worlds)for(const d of c.demands){
 const key=observation(w,kind,width)+(c.known?' demand='+d:'');
 if(!m.has(key))m.set(key,[]);m.get(key).push({w,d});}return m;}
function postcells(sc,a){const m=new Map();for(const t of sc){const key=outputs(a,t.w)+' demand='+t.d;if(!m.has(key))m.set(key,[]);m.get(key).push(t);}return m;}
function offline(c){const rows=[];let checks=0;for(const w of c.worlds)for(const d of c.demands){let best=null;for(const a of initialActions(c))for(const r of RECOURSE){checks++;if(ok(w,d,a,r,c)){const q=recourse(a,c,r);if(!best||q.effort<best.effort)best={a,r,...q};}}rows.push({w:w.id,d,best});}return {uniform:rows.every(t=>t.best!==null),checks,rows};}
function robust(c,kind,width,limit=Infinity){
 const cost=obsCost(kind,width),configurationCost=c.worlds.length*c.demands.length;let checks=0;
 if(cost>c.O)return {status:'OBSERVATION_INADMISSIBLE',cost,configurationCost,checks,certificate:null};
 const checksLeft=()=>checks<limit, check=(w,d,a,r)=>{if(!checksLeft())throw Error('WORK_LIMIT');checks++;return ok(w,d,a,r,c);};
 const policy={};
 try {for(const [obs,sc] of cells(c,kind,width)){
  let chosen=null;
  for(const a of initialActions(c)){
   const p={};let success=true;
   for(const [after,ws] of postcells(sc,a)){
    let good=null;
    for(const r of RECOURSE){if(ws.every(t=>check(t.w,t.d,a,r))){good=r;break;}}
    if(good===null){success=false;break;}p[after]=good;
   }
   if(success){chosen={initial:a,recourse:p};break;}
  }
  if(!chosen)return {status:'NO_GUARANTEE',cost,configurationCost,checks,certificate:null,counterCell:obs};
  policy[obs]=chosen;
 } }catch(e){if(e.message==='WORK_LIMIT')return {status:'UNKNOWN',cost,configurationCost,checks,certificate:null};throw e;}
 return {status:'GUARANTEED',cost,configurationCost,checks,certificate:policy};
}
// Independent enumerative policy oracle: complete all recourse mappings first, then check scenarios.
// No use of the robust solver's per-cell feasibility intersection.
function exactPolicy(c,kind,width){
 const cost=obsCost(kind,width);if(cost>c.O)return {status:'OBSERVATION_INADMISSIBLE',checks:0};
 let checks=0,policyCandidates=0;
 for(const [obs,sc] of cells(c,kind,width)){
  let found=false;
  for(const a of initialActions(c)){
   const labels=[...new Set(sc.map(t=>outputs(a,t.w)+' demand='+t.d))];
   const assignment={};function enumerate(i){
    if(i===labels.length){policyCandidates++;let pass=true;for(const t of sc){checks++;if(!ok(t.w,t.d,a,assignment[outputs(a,t.w)+' demand='+t.d],c))pass=false;}return pass;}
    for(const r of RECOURSE){assignment[labels[i]]=r;if(enumerate(i+1))return true;}return false;
   }
   if(enumerate(0)){found=true;break;}
  }
  if(!found)return {status:'NO_GUARANTEE',checks,policyCandidates,counterCell:obs};
 }return {status:'GUARANTEED',checks,policyCandidates};
}
function checkCertificate(c,kind,width,res){if(res.status!=='GUARANTEED')return null;let maxEffort=0,maxKeys=0,maxSteps=0,fail=0;
 for(const [obs,sc] of cells(c,kind,width))for(const t of sc){const p=res.certificate[obs];const a=p.initial,r=p.recourse[outputs(a,t.w)+' demand='+t.d];if(!ok(t.w,t.d,a,r,c))fail++;else{const q=recourse(a,c,r);maxEffort=Math.max(maxEffort,q.effort);maxKeys=Math.max(maxKeys,q.keys);maxSteps=Math.max(maxSteps,q.steps);}}
 return {maxEffort,maxKeys,maxSteps,fail};}
// Certified prediction before irreversible commitment for one fixed candidate action.
// Each possible-demand set is evaluated for each hidden world (complete-state recourse existence).
// Uniform guarantee of an implementable policy is deliberately computed by the separate robust game.
function predict(c,kind,width,a){
 if(!initialActions(c).includes(a))return {status:'ACTION_INADMISSIBLE',rows:[]};
 const groups=new Map();for(const w of c.worlds){const o=observation(w,kind,width);if(!groups.has(o))groups.set(o,[]);groups.get(o).push(w);}
 let claims=0,abstentions=0,falseCertificates=0,naiveFalse=0,naiveClaims=0;const rows=[];
 for(const [o,ws] of groups){
  const actual=ws.map(w=>{
   const before=DEMANDS.filter(d=>initialActions(c).some(z=>RECOURSE.some(r=>ok(w,d,z,r,c))));
   const after=DEMANDS.filter(d=>RECOURSE.some(r=>ok(w,d,a,r,c)));
   const costs=Object.fromEntries(DEMANDS.map(d=>[d,Math.min(...RECOURSE.filter(r=>ok(w,d,a,r,c)).map(r=>recourse(a,c,r).effort))]).filter(([,v])=>Number.isFinite(v)));
   return {w:w.id,before,after,costs,preserved:before.filter(d=>after.includes(d)),lost:before.filter(d=>!after.includes(d)),opened:after.filter(d=>!before.includes(d)),currentOpened:outputs(a,w)};
  });
  for(const d of DEMANDS){
   const yes=actual.filter(t=>t.after.includes(d)).length;
   const certified=yes===0?'NO':yes===actual.length?'YES':'UNKNOWN';
   if(certified==='UNKNOWN')abstentions++;else {claims++;if(actual.some(t=>t.after.includes(d)!==(certified==='YES')))falseCertificates++;}
   const naive=actual[0].after.includes(d);naiveClaims++;if(actual.some(t=>t.after.includes(d)!==naive))naiveFalse++;
   rows.push({observation:o,d,certified,naive,support:actual.map(t=>t.w),actual});
  }
 }return {status:'OK',claims,abstentions,falseCertificates,naiveClaims,naiveFalse,rows};
}
function qualify(){
 const base={worlds:worlds([3]),demands:[1,2],known:false,keys:1,H:1,C:1,O:3,reversible:false,wait:false};
 const cases=[
  ['known_hidden_no_obs',{...base,demands:[1],known:true},'none',4,'NO_GUARANTEE',true],
  ['known_hidden_coarse',{...base,demands:[1],known:true},'continuity',4,'NO_GUARANTEE',true],
  ['known_hidden_local_exact',{...base,demands:[1],known:true},'continuity',2,'GUARANTEED',true],
  ['known_hidden_global',{...base,demands:[1],known:true},'global',2,'GUARANTEED',true],
  ['local_exact_budget_denied',{...base,demands:[1],known:true,O:1},'continuity',2,'OBSERVATION_INADMISSIBLE',true],
  ['unknown_future_global',{...base},'global',2,'NO_GUARANTEE',true],
  ['unknown_future_two_keys',{...base,keys:2,H:2,C:2},'none',4,'GUARANTEED',true],
  ['unknown_future_reversible',{...base,H:2,C:2,reversible:true},'none',4,'GUARANTEED',true],
  ['unknown_future_wait_control',{...base,wait:true},'continuity',2,'GUARANTEED',true],
  ['damaged_port_offline_impossible',{...base,worlds:worlds([1,2,3]),demands:[1],known:true},'global',2,'NO_GUARANTEE',false],
  ['all_ports_healthy_both_demand_one_key',{...base,demands:[3],known:true},'global',2,'NO_GUARANTEE',false],
  ['both_ports_two_keys',{...base,demands:[3],known:true,keys:2,H:2,C:2},'none',4,'GUARANTEED',true],
  ['unknown_future_budget_limited',{...base,keys:2,H:2,C:1},'global',2,'NO_GUARANTEE',true]
 ];
 const fail=[],raw=[],generatedRows=[];let pairs=0,robustChecks=0,enumerationChecks=0,offlineChecks=0,policies=0,validations=0,predClaims=0,predAbstentions=0,naiveFalse=0,naiveClaims=0,unknownControls=0;
 function run(id,c,kind,width,expect,expectedOffline,keepRaw){
  const fast=robust(c,kind,width),slow=exactPolicy(c,kind,width),off=offline(c);pairs++;robustChecks+=fast.checks;enumerationChecks+=slow.checks;offlineChecks+=off.checks;policies+=slow.policyCandidates||0;
  if(fast.status!==slow.status||expect&&fast.status!==expect||expectedOffline!==undefined&&off.uniform!==expectedOffline)fail.push(id+' status mismatch '+fast.status+'/'+slow.status+'/'+off.uniform);
  if(fast.status==='GUARANTEED'){const v=checkCertificate(c,kind,width,fast);validations++;if(v.fail||!off.uniform)fail.push(id+' certificate');}
  let p=null;if(fast.status!=='OBSERVATION_INADMISSIBLE'&&initialActions(c).includes(1)){p=predict(c,kind,width,1);predClaims+=p.claims;predAbstentions+=p.abstentions;naiveFalse+=p.naiveFalse;naiveClaims+=p.naiveClaims;if(p.falseCertificates)fail.push(id+' prediction false certificate');}
  if(fast.status!=='OBSERVATION_INADMISSIBLE'&&fast.checks>0){const lim=robust(c,kind,width,0);unknownControls++;if(lim.status!=='UNKNOWN')fail.push(id+' work-limit');if(fast.checks>1){const mid=robust(c,kind,width,Math.floor(fast.checks/2));unknownControls++;if(mid.status!=='UNKNOWN')fail.push(id+' partial work-limit');}}
  if(keepRaw)raw.push({id,contract:c,observation:kind,width,fast,exact:slow,offline:off,certificateCosts:checkCertificate(c,kind,width,fast),predictionForOrientation0:p});else generatedRows.push({id,contract:c,observation:kind,width,fast:fast.status,exact:slow.status,offline:off.uniform,checks:[fast.checks,slow.checks,off.checks],certCosts:checkCertificate(c,kind,width,fast),prediction:p&&{claims:p.claims,abstentions:p.abstentions,naiveFalse:p.naiveFalse}});
 }
 for(const [id,c,k,w,e,o] of cases)run(id,c,k,w,e,o,true);
 // Independent generated variations, no calibration. Bounded 2nd-stage policy enumeration.
 let generated=0;
 for(const healths of [[3],[1,2],[0,3]])for(const known of [false,true])for(const keys of [1,2])for(const reversible of [false,true])for(const H of [1,2])for(const O of [0,3])for(const kind of ['none','continuity','global']){
  const c={...base,worlds:worlds(healths),known,keys,H,C:H,O,reversible,wait:false};
  const width=kind==='continuity'?(known?2:4):2;
  run('generated:'+generated,c,kind,width,undefined,undefined,false);generated++;
 }
 // Exact comparison of observation cells and costs, no guessed physical units.
 return {schema:'B4-v1',units:{keys:'integer consumables',effort:'synthetic action work',steps:'action count',observation:'synthetic measurement cost',configurationCost:'world-demand pairs constructed, not elapsed time'},raw,generatedRows,checks:{named:cases.length,generated,oracle_pairs:pairs,robustChecks,enumerationChecks,offlineChecks,policyCandidates:policies,certificatesPreciselyReplayed:validations,predClaims,predAbstentions,naiveFalse,naiveClaims,unknownControls,fail},notes:'All uncertainty is finite model uncertainty; no probability or physical calibration. Full-world accessibility predictions are not causal guarantees.'};
}

console.log(JSON.stringify(qualify(), null, 2));
