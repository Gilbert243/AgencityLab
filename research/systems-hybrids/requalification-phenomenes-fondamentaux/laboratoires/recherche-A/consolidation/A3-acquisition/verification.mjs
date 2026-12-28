// Counterqualification A3. Node >=18, no external dependencies.
// V8: verify(historicalSource, historicalJSON); Node: see launcher below.
function verify(historicalSource, expected){
 const logs=[];const hist=new Function("console",historicalSource+"\nreturn {policy,grad,loss,oracle,aggregate,opts,rows,calibration,holdout};")({log:v=>logs.push(v)});
 const actual=JSON.parse(logs[0]);let n=0,errors=[],mutations=[];
 function check(v,label){n++;if(!v)errors.push(label)}
 check(JSON.stringify(actual)===JSON.stringify(expected),"historical output exact");
 const modes=["gradient","threshold","anchor","projection","joint","localVoltage"];
 // Independent definition of task from two positive conductances and fixed f.
 const num=(q,k)=>BigInt(q[k]),den=(q,c)=>BigInt(q[0]+q[1]+c.f);
 function pass(c,q,k){const t=k?c.B:c.A,tol=k?c.tolB:c.tolA;
  let diff=num(q,k)*BigInt(t[1])-den(q,c)*BigInt(t[0]);if(diff<0n)diff=-diff;
  return diff*BigInt(tol[1])<=den(q,c)*BigInt(t[1])*BigInt(tol[0]);}
 const id=q=>q.join(",");const both=(c,q)=>pass(c,q,0)&&pass(c,q,1);
 const grid=c=>Array.from({length:c.K*c.K},(_,i)=>[1+Math.floor(i/c.K),1+i%c.K]);
 function legal(c,a,z){let dx=z[0]-a[0],dy=z[1]-a[1];
  return z.every(x=>Number.isInteger(x)&&x>=1&&x<=c.K)&&Math.abs(dx)+Math.abs(dy)===1&&!(c.fixed===0&&dx!==0)&&!(c.fixed===1&&dy!==0)&&!(c.upOnly&&(dx<0||dy<0));}
 function independent(c,H,continuity){
   const q=grid(c),reached=new Set([id(c.start)]);let best=both(c,c.start)?0:null;
   for(let t=0;t<H;t++){const copy=new Set(reached);
    for(const x of q)if(reached.has(id(x)))for(const y of q){if(!legal(c,x,y)||(continuity&&!pass(c,y,0)))continue;copy.add(id(y))}
    if(best===null&&q.some(y=>copy.has(id(y))&&both(c,y)))best=t+1;
    if(copy.size===reached.size)break;for(const k of copy)reached.add(k)
   }
   return {best,joint:best!==null,states:reached.size};
 }
 function audit(c,path,H){const z=path.at(-1),prior=path.map(q=>pass(c,q,0));
  return {valid:path.length>=1&&id(path[0])===id(c.start)&&path.length-1<=H&&path.slice(1).every((q,i)=>legal(c,path[i],q)),
    old:pass(c,z,0),new:pass(c,z,1),joint:both(c,z),continuous:prior.every(Boolean),restored:prior.some((p,i)=>!p&&prior.slice(i+1).some(Boolean)),writes:path.length-1,
    errA:Math.abs(z[0]/Number(den(z,c))-c.A[0]/c.A[1]),errB:Math.abs(z[1]/Number(den(z,c))-c.B[0]/c.B[1])};
 }
 // Exact policy correctness checked over all stored paths, not just aggregate.
 let traces=0,oracleCount=0,gradChecks=0,maxGradError=0,maxJointError=0,fdSteps=[1e-4,1e-5,1e-6];
 function ownLoss(c,q,k){const u=q[k]/(q[0]+q[1]+c.f),t=k?c.B:c.A;return (u-t[0]/t[1])**2/2;}
 function derivative(c,q,k,j){const S=q[0]+q[1]+c.f,r=q[k]/S-(k?c.B:c.A)[0]/(k?c.B:c.A)[1];
  return r*(((j===k)?S:0)-q[k])/(S*S);}
 function finite(c,q,j,h,f){let x=q.slice(),y=q.slice();x[j]+=h;y[j]-=h;return(f(x)-f(y))/(2*h)}
 for(const row of hist.rows){const c=row.config;
  check(pass(c,c.start,0),c.id+" acquired A");
  const staticCount=grid(c).filter(q=>both(c,q)).length;
  check(staticCount===row.oracle.O0,c.id+" static count");
  for(const continuity of [false,true]){
   const ref=independent(c,c.K*c.K,continuity),old=continuity?row.oracle.O1continuous:row.oracle.O1terminal;
   check(ref.best===old.minWrites&&ref.states===old.count,c.id+" independent O1 "+continuity);oracleCount++;
  }
  for(const result of row.results){const a=audit(c,result.states,100);
   check(a.valid&&a.old===result.Aterminal&&a.new===result.B&&a.joint===result.joint&&a.continuous===result.Acontinuous&&a.writes===result.writes,c.id+" audit "+result.mode);traces++;
   if(result.mode==="projection")check(a.continuous,c.id+" filtering");
   if(["gradient","threshold","anchor","localVoltage"].includes(result.mode))check(result.oldChecks===0,c.id+" no old query "+result.mode);
  }
  for(const q of grid(c))for(let j=0;j<2;j++) {
   const analytical=derivative(c,q,0,j)+derivative(c,q,1,j),coded=hist.grad(q,c.f,0,c.A)[j]+hist.grad(q,c.f,1,c.B)[j];
   check(Math.abs(analytical-coded)<1e-14,c.id+" joint analytic");gradChecks++;
   for(const h of fdSteps){for(let k=0;k<2;k++){const d=finite(c,q,j,h,x=>ownLoss(c,x,k)),delta=Math.abs(d-derivative(c,q,k,j));maxGradError=Math.max(maxGradError,delta);check(delta<2e-8,c.id+" independent FD");gradChecks++;}
    const dj=finite(c,q,j,h,x=>ownLoss(c,x,0)+ownLoss(c,x,1)),delta=Math.abs(dj-analytical);
    maxJointError=Math.max(maxJointError,delta);check(delta<2e-8,c.id+" independent joint FD");gradChecks++;}
  }
 }
 // Same per-case action horizon H, same model and bounds; distinguish permission classes.
 // Re-use original methods with frozen calibration; no re-fit on holdout/neutral.
 const allBudgets=[0,1,2,4,8,16,64], options=hist.opts;
 const holdout=hist.holdout.filter(c=>!pass(c,c.start,1));
 const neutral=[];let seed=0x9d73c4ab;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/4294967296);};
 for(let i=0;i<16;i++){const K=3+rnd(3),f=1+rnd(3),start=[1+rnd(K),1+rnd(K)],ind=[1+rnd(K),1+rnd(K)];
  neutral.push({id:"neutral-"+i,K,f,start,A:[start[0],start[0]+start[1]+f],B:[ind[1],ind[0]+ind[1]+f],tolA:[rnd(3),20],tolB:[rnd(2),20],fixed:i%4===0?0:-1,upOnly:i%6===1});}
 const budgets=[],raw=[];
 function summarize(group,name){for(const H of allBudgets){
   const ag={group:name,H,n:group.length,initialB:group.filter(c=>pass(c,c.start,1)).length,oracleTerminal:0,oracleContinuous:0,O0:0,methods:[]};
   for(const c of group){const terminal=independent(c,H,false),continuous=independent(c,H,true);const eligible=!pass(c,c.start,1);if(eligible&&terminal.joint)ag.oracleTerminal++;if(eligible&&continuous.joint)ag.oracleContinuous++;if(eligible&&grid(c).some(q=>both(c,q)))ag.O0++;
    for(const mode of [...modes,"idle"]){const result=mode==="idle"?{states:[c.start],oldChecks:0,newChecks:0,gradCalls:0,retainedStartCoordinates:0}:hist.policy(c,mode,{...options,limit:H}),a=audit(c,result.states,H);
     check(a.valid,c.id+" "+H+" "+mode+" cap");
     check(!a.joint||terminal.joint,c.id+" terminal oracle upper bound");
     check(!(a.joint&&a.continuous)||continuous.joint,c.id+" continuous oracle upper bound");
     raw.push({group:name,id:c.id,H,eligible,oracleTerminal:terminal.joint,oracleContinuous:continuous.joint,mode,permissions:mode==="anchor"?"B+historical-start":mode==="joint"||mode==="projection"?"A+B":"B only",...a,oldChecks:result.oldChecks,newChecks:result.newChecks,gradCalls:result.gradCalls,retainedStartCoordinates:result.retainedStartCoordinates,path:result.states});
    }
   }
   for(const mode of [...modes,"idle"]){const x=raw.filter(r=>r.group===name&&r.H===H&&r.mode===mode&&r.eligible);
    const rate=x.filter(r=>r.new).length;ag.methods.push({mode,n:x.length,acquiredB:rate,oldTerminal:x.filter(r=>r.old).length,oldContinuous:x.filter(r=>r.continuous).length,joint:x.filter(r=>r.joint).length,jointContinuous:x.filter(r=>r.joint&&r.continuous).length,restored:x.filter(r=>r.restored).length,missedTerminalWithOracle:x.filter(r=>r.oracleTerminal&&!r.joint).length,missedContinuousWithOracle:x.filter(r=>r.oracleContinuous&&!(r.joint&&r.continuous)).length,retentionAmongAcquired:{success:x.filter(r=>r.joint).length,total:rate},writes:x.reduce((s,r)=>s+r.writes,0),checksA:x.reduce((s,r)=>s+r.oldChecks,0),checksB:x.reduce((s,r)=>s+r.newChecks,0),gradients:x.reduce((s,r)=>s+r.gradCalls,0)});
   }budgets.push(ag)
 }}
 summarize(holdout,"holdout");summarize(neutral,"neutral");
 // Mathematical witness: all policies with same known graph, budget and no hidden information.
 const G={S:["S","P","U"],P:["P"],U:["U","V"],V:["V","G"],G:["G"]};
 function graphAudit(path,H){const old=path.map(x=>x!=="P"),last=path.at(-1),B=last==="P"||last==="G";
  return {valid:path[0]==="S"&&path.length-1<=H&&path.slice(1).every((y,i)=>G[path[i]].includes(y)),A:old.at(-1),B,joint:old.at(-1)&&B,continuous:old.every(Boolean)}}
 const witness=[];
 for(let H=0;H<=4;H++){let reached=new Set(["S"]);for(let j=0;j<H;j++)reached=new Set([...reached].flatMap(x=>G[x]));const oracle=reached.has("G");
  const paths={shortcut:H?["S","P"]:["S"],idle:["S"],safe:["S","U","V","G"].slice(0,H+1)};
  const r=Object.fromEntries(Object.entries(paths).map(([k,p])=>[k,graphAudit(p,H)]));
  check(oracle===(H>=3)&&r.safe.joint===oracle&&r.safe.continuous&&!r.idle.joint&&!r.shortcut.joint,"accessible two paths "+H);witness.push({H,oracle,paths,results:r});
 }
 // Mutation checks use counterexamples selected by risks before inspection of corpus outcomes.
 function mutation(label,caught){mutations.push({label,caught});check(caught,"mutation "+label)}
 const c=hist.rows[1].config,q=[3,1],h=1e-5;
 const right=derivative(c,q,0,0)+derivative(c,q,1,0);
 const wrongBase=(ownLoss(c,[q[0]+h,q[1]],0)+ownLoss(c,[q[0]+h,q[1]],1)-ownLoss(c,q,1))/h;
 mutation("Gemini: omit historical loss at base",Math.abs(wrongBase-right)>1e-4);
 const twice=derivative(c,q,0,0)+2*derivative(c,q,1,0);
 mutation("Gemini: duplicate B in joint objective",Math.abs(twice-right)>1e-5);
 const lost=audit(c,[[2,1],[3,1],[3,2]],2);
 mutation("terminal falsely reported as continuous",lost.joint&&!lost.continuous&&lost.restored);
 mutation("no acquisition falsely counted as success",pass(c,c.start,0)&&!pass(c,c.start,1));
 mutation("ignore fixed coordinate",!legal({...c,fixed:0},[2,1],[3,1]));
 mutation("ignore irreversibility",!legal({...c,upOnly:true},[3,1],[2,1]));
 mutation("jump not a permitted action",!legal(c,[2,1],[3,2]));
 mutation("ignore budget in trace",!audit(c,[[2,1],[3,1],[3,2]],1).valid);
 mutation("random incomplete sample falsely reports NO",![[1,1],[1,2]].some(x=>both(c,x))&&grid(c).some(x=>both(c,x)));
 // calibration record inspection: recompute selection only from calibration (never holdout).
 const tauRank=actual.summary.calibrationRank.threshold,lambdaRank=actual.summary.calibrationRank.anchor;
 function ranking(mode,vals,name){return vals.map(v=>{const rs=hist.calibration.filter(c=>!pass(c,c.start,1)).map(c=>hist.policy(c,mode,{[name]:v}));return {v,joint:rs.filter(r=>r.joint).length,B:rs.filter(r=>r.B).length,writes:rs.reduce((s,r)=>s+r.writes,0)}}).sort((x,y)=>y.joint-x.joint||y.B-x.B||x.writes-y.writes||x.v-y.v)}
 check(JSON.stringify(ranking("threshold",[.001,.004,.008,.016,.032],"tau"))===JSON.stringify(tauRank),"calibration only threshold");
 check(JSON.stringify(ranking("anchor",[.0005,.002,.006,.02,.08],"lambda"))===JSON.stringify(lambdaRank),"calibration only anchor");
 return {schema:"A3-consolidation-v1",historicalExact:JSON.stringify(actual)===JSON.stringify(expected),tests:n,errors,oracleCount,traces,gradChecks,maxGradError,maxJointError,fdSteps,mutations,witness,calibration:{options,tauRank,lambdaRank},neutral,budgets,raw};
}

async function nodeMain(){
 const {readFileSync,writeFileSync,mkdirSync}=await import("node:fs");
 const [sourcePath,rawPath,outDir]=process.argv.slice(2);
 if(!sourcePath||!rawPath)throw Error("usage: node verification.mjs historical.mjs historical.json [outDir]");
 const r=verify(readFileSync(sourcePath,"utf8"),JSON.parse(readFileSync(rawPath,"utf8")));
 if(outDir){mkdirSync(outDir,{recursive:true});const {raw,...summary}=r;writeFileSync(outDir+"/resultats.json",JSON.stringify(summary,null,2)+"\n");for(const group of ["holdout","neutral"])writeFileSync(outDir+"/traces-"+group+".jsonl",raw.filter(x=>x.group===group).map(x=>JSON.stringify(x)).join("\n")+"\n");console.log(JSON.stringify({tests:r.tests,errors:r.errors,rawCount:r.raw.length},null,2))}
 else console.log(JSON.stringify(r,null,2));if(r.errors.length)process.exitCode=1
}
if(typeof process!=="undefined")nodeMain().catch(e=>{console.error(e);process.exitCode=1});
