// Preregistered 096547e. New corpus, existing L2 instrument, no provider.
import fs from 'node:fs';import path from 'node:path';import {createHash} from 'node:crypto';import {pathToFileURL} from 'node:url';
const file=process.argv[2],out=process.argv[3];const bytes=fs.readFileSync(file);if(createHash('sha256').update(bytes).digest('hex')!=='95bedb8a09ad5c66501bce086eb86c9fc39dc39b76000be73313138ecfd6a565')throw Error('engine');const {generate,runScenario,policies,independentOracle}=await import(pathToFileURL(file));
const all=[...generate(61001,16,'calibration','exploration'),...generate(61002,16,'allocation','exploration'),...generate(61003,8,'calibration','confirmation'),...generate(61004,8,'allocation','confirmation')];
const a=[{a:[1,0],lo:2,hi:6},{a:[0,1],lo:2,hi:6},{a:[1,1],lo:6,hi:9}],r=[{a:[1,0],lo:2,hi:6},{a:[1,0],lo:3,hi:5},{a:[1,0],lo:4,hi:4},{a:[1,0],lo:2,hi:6},{a:[0,1],lo:3,hi:5},{a:[1,1],lo:7,hi:9}];
for(const family of ['allocation','calibration'])for(const [i,seq] of [[0,[...a,...a]],[1,[...a,...a].reverse()],[2,r],[3,r.slice().reverse()]])all.push({id:`structured-${family}-${i}`,family,regime:'order_redundancy',split:'structured',K:8,start:[3,3],rounds:seq.map(task=>({task,cap:family==='allocation'?12:16,H:8}))});
fs.writeFileSync(path.join(out,'L2-scenarios.json'),JSON.stringify(all)+'\n');const fd=fs.openSync(path.join(out,'L2-traces.jsonl'),'w');const summary={};const metrics={checks:0,rows:0};
function add(c,k,n=1){c[k]=(c[k]||0)+n}
for(const [i,c] of all.entries())for(const policy of policies)for(const continuous of [false,true])for(const budget of [null,64,128,256]){
 const rows=runScenario(c,policy,continuous,budget);const k=[c.split,c.family,policy,continuous,budget??'unbounded'].join('|');const z=summary[k]??={};
 for(const row of rows){metrics.rows++;fs.writeSync(fd,JSON.stringify(row)+'\n');add(z,'rows');add(z,'eligible',Number(row.eligible));add(z,'overflow',Number(row.status==='OVERFLOW'));add(z,'ineligible',Number(row.status==='INELIGIBLE'));if(!row.eligible)continue;
  for(const q of ['oldRealized','newRealized','joint','continuous','restored','retainedPreviouslyAcquired'])add(z,q,Number(row[q]===true));add(z,'writes',row.writes);add(z,'sumOldViolation',row.sumViolationOld);add(z,'localBitsSum',row.memory.localAfter);z.maxLocal=Math.max(z.maxLocal||0,row.memory.localAfter);z.maxExternal=Math.max(z.maxExternal||0,row.memory.externalAfter);z.maxWorkspace=Math.max(z.maxWorkspace||0,row.memory.workspaceLogicalEstimate);add(z,'archiveBitsRead',row.cost.archiveReadBits);add(z,'archiveBitsWrite',row.cost.archiveWriteBits);add(z,'predicates',row.cost.predicates+row.cost.prepPredicates);add(z,'maskOps',row.cost.maskOps+row.cost.prepMaskOps);
  // O1 status schema verified below in independent check; store exact status counts rather than assume boolean.
  const oracle=continuous?row.oracleContinuous:row.oracleTerminal;add(z,'oracle:'+oracle.status);if(oracle.status==='YES'&&!row.joint)add(z,'oracle_yes_but_policy_not_joint');
  if(i%8===0&&[0,4].includes(row.round)&&['params','region','full'].includes(policy)&&!continuous&&budget===null){const hist=c.rounds.slice(0,row.round).map(v=>v.task),round=c.rounds[row.round];for(const mode of [false,true]){const o=mode?row.oracleContinuous:row.oracleTerminal,alt=independentOracle(c,hist,row.qBefore,round,mode);if(JSON.stringify(o)!==JSON.stringify(alt)){
    // Different implementations may attach different work/witness fields; compare declared outcome and minimum writes.
    if(o.status!==alt.status||o.minWrites!==alt.minWrites)throw Error('independent oracle mismatch '+c.id+' '+JSON.stringify([o,alt]));}
    metrics.checks++;}}
 }
}
fs.closeSync(fd);fs.writeFileSync(path.join(out,'L2-summary.json'),JSON.stringify({metrics,summary})+'\n');console.log(JSON.stringify(metrics,null,2));
