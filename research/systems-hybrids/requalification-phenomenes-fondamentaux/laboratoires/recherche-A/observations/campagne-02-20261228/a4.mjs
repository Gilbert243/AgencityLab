// Extension of immutable A4 seeds: make observation an explicit priced action.
// Node >=20. Inputs original campaign directory and output directory. All costs abstract.
import fs from 'node:fs';import path from 'node:path';import {createHash} from 'node:crypto';
const root=process.argv[2],out=process.argv[3];const bytes=fs.readFileSync(path.join(root,'sources/dot/A4-information-memoire/a4-causal-oracle.mjs'));
if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!=='9c88a56ffb7db116310111d7b336a34f33fe9e77')throw Error('source');
const orig=new Function(bytes.toString().split('function main()')[0]+'return {generate,worlds,config,partition,causalPolicy,traceOracle};')();
const src=JSON.parse(fs.readFileSync(path.join(root,'resultats','A4-strat.json'),'utf8'));
// Independent Bellman recursion on world-index/state pairs; separate diagnostics, zero/paid simultaneous q-feedback or optional later q snapshot.
function solve(m,c,checkBrute=false){
 const start=Array.from({length:m.H*m.P},(_,i)=>[i,0]);const h=i=>Math.floor(i/m.P),p=i=>i%m.P;
 const terminal=([i,q])=>m.old[h(i)][q]&&m.goal[p(i)][q];
 const initial=new Map();for(const w of start){const k=h(w[0])%(2**c.bits);if(!initial.has(k))initial.set(k,[]);initial.get(k).push(w);}
 let states=0,attempts=0;const memo=new Map();
 const candidates=[];for(let i=0;i<m.A;i++){
   candidates.push({kind:'move',i,cost:m.moveCost[i],dt:1,report:false});
   if(c.feedback!==null)candidates.push({kind:'move',i,cost:m.moveCost[i]+c.feedback,dt:1,report:true});
 }
 if(c.material)candidates.push({kind:'material',cost:m.sensorCost,dt:1});
 if(c.snapshot!==null)candidates.push({kind:'snapshot',cost:c.snapshot,dt:1});
 function step(w,a){ const [i,q]=w;if(a.kind==='material')return {w,obs:p(i)};if(a.kind==='snapshot')return {w,obs:q};const v=m.trans[p(i)][q][a.i];if(v<0||!m.old[h(i)][v])return null;return {w:[i,v],obs:a.report?v:0}; }
 function visit(bs,H,E,reads){
   const k=JSON.stringify([bs,H,E,reads]);if(memo.has(k))return memo.get(k);states++;
   let ret=bs.every(terminal);
   if(!ret&&H>0)for(const a of candidates){if(E<a.cost||H<a.dt||a.kind==='material'&&!reads)continue;attempts++;const rs=bs.map(w=>step(w,a));if(rs.some(x=>!x))continue;
    const groups=new Map();for(const z of rs){if(!groups.has(z.obs))groups.set(z.obs,[]);groups.get(z.obs).push(z.w)};
    if([...groups.values()].every(g=>visit(g,H-a.dt,E-a.cost,reads-Number(a.kind==='material')))){ret=true;break;}}
   memo.set(k,ret);return ret;
 }
 const ok=[...initial.values()].every(g=>visit(g,c.H,c.E,Number(c.material)));
 // Independent per-world trace enumeration + compatibility only for predeclared small check subset.
 if(checkBrute){
  function trace(w,H,E,reads){let results=[];if(terminal(w))results.push([['STOP',0]]);if(!H)return results;
   for(let j=0;j<candidates.length;j++){const a=candidates[j];if(E<a.cost||H<a.dt||a.kind==='material'&&!reads)continue;const z=step(w,a);if(!z)continue;for(const t of trace(z.w,H-a.dt,E-a.cost,reads-Number(a.kind==='material')))results.push([[j,z.obs],...t]);}return results;
  }
  const compatible=(a,b)=>{for(let n=0;n<Math.min(a.length,b.length);n++){if(a[n][0]!==b[n][0])return false;if(a[n][1]!==b[n][1])return true;}return a.length===b.length};
  const assign=(options,chosen=[],i=0)=>i===options.length||options[i].some(t=>chosen.every(u=>compatible(u,t))&&assign(options,[...chosen,t],i+1));
  const check=[...initial.values()].every(g=>assign(g.map(w=>trace(w,c.H,c.E,Number(c.material))).sort((a,b)=>a.length-b.length)));if(check!==ok)throw Error('trace mismatch');
 }
 return {ok,states,attempts};
}
const cases=[],summary={};const bump=(k,v)=>summary[k]=(summary[k]||0)+v;
for(const row of src){const m=orig.generate(row.modelSeed,2,2,4,3),k=row.split;const old={base:[0,false,null],history:[1,false,null],material:[0,true,null],both:[1,true,null],feedback:[0,false,0]};
 for(const [name,[bits,material,feedback]] of Object.entries(old)){let v=solve(m,{H:3,E:6,bits,material,feedback,snapshot:null});if(v.ok!==row.q[name].ok)throw Error('old mismatch '+row.modelSeed+' '+name);bump('baseline_crosschecks',1)}
 for(const H of [2,3,4,5])for(const E of [4,6,8]){
   const opts={none:[false,null,null],material:[true,null,null],feedback0:[false,0,null],feedback1:[false,1,null],feedback2:[false,2,null],snapshot1:[false,null,1],material_feedback1:[true,1,null]};const q={};
   const verify=row.j%80===0&&H===3&&E===4;
   for(const [name,[material,feedback,snapshot]] of Object.entries(opts)){q[name]=solve(m,{H,E,bits:0,material,feedback,snapshot},verify);if(verify)bump('independent_trace_crosschecks',1);bump('new_queries',1);bump('new_belief_states',q[name].states);}
   for(const [a,b] of [['none','feedback2'],['feedback2','feedback1'],['feedback1','feedback0'],['none','material'],['feedback1','material_feedback1'],['material','material_feedback1'],['none','snapshot1']])if(q[a].ok&&!q[b].ok)throw Error('dominance');
   for(const [name,v] of Object.entries(q))if(v.ok)bump(`${k}|${H}|${E}|${name}`,1);
   if(q.feedback1.ok&&!q.material.ok)bump(`${k}|${H}|${E}|feedback1_only`,1);
   if(q.material.ok&&!q.feedback1.ok)bump(`${k}|${H}|${E}|material_only`,1);
   cases.push({split:k,seed:row.modelSeed,H,E,q});
 }
}
fs.writeFileSync(path.join(out,'A4-prix-information.json'),JSON.stringify({summary,cases})+'\n');console.log(JSON.stringify(Object.fromEntries(Object.entries(summary).filter(([k])=>!k.includes('|')||k.includes('|3|6|'))),null,2));
