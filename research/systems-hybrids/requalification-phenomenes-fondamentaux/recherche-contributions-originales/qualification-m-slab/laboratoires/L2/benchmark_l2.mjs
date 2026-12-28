// Measured wall-time for policy path+state updates only, excludes oracle and audit.
// Synthetic finite grids; not end-to-end production time, not energy.
import {writeFileSync} from 'node:fs';
import {generate,policies,runScenario} from './l2.mjs';
let result={node:process.version,replicates:3,mode:'terminal, no local cap, archive access as declared',units:'milliseconds policy loop, external archive simulated in RAM; no I/O latency',results:[]};
for(const family of ['calibration','allocation']){
 const scenarios=generate(family==='calibration'?101:202,12,family,'qualification');
 for(const p of policies){
  for(const c of scenarios)runScenario(c,p); // warm-up not recorded
  let samples=[];
  for(let i=0;i<result.replicates;i++){let timing=[];for(const c of scenarios)runScenario(c,p,false,null,timing);samples.push(timing.reduce((n,v)=>n+v,0))}
  result.results.push({family,policy:p,samples,median:samples.slice().sort((x,y)=>x-y)[1],rounds:60});
 }
}
writeFileSync(process.argv[2]||'out/timing.json',JSON.stringify(result,null,2)+'\n');
console.log('Measured timer summaries',result.results.length);
