// Synthetic one-way benchmark: 8-node ohmic networks (dimensionless).
// Node 18+: node benchmark-sequentiel.mjs
// Three voltage-clamped inputs, five free nodes, two observed outputs.
// Exact Kirchhoff solve; differentiated quadratic loss, ideal EP limit.
// A/B labels from a shared feasible configuration; no empirical claim.
let seed=31415926;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
const N=8, F=5, outputs=[1,3], eta=2, epochs=800, tol=0.015;
function solve(M,v){
 let a=M.map((r,i)=>[...r,v[i]]);
 for(let i=0;i<F;i++){
  let p=i;for(let j=i+1;j<F;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j;
  [a[i],a[p]]=[a[p],a[i]];let d=a[i][i];if(Math.abs(d)<1e-12)throw Error('singular');
  for(let j=i;j<=F;j++)a[i][j]/=d;
  for(let k=0;k<F;k++)if(k!==i){let t=a[k][i];for(let j=i;j<=F;j++)a[k][j]-=t*a[i][j];}
 }
 return a.map(r=>r[F]);
}
function response(edges,g,v,target){
 let M=Array.from({length:F},()=>Array(F).fill(0)), rhs=Array(F).fill(0);
 edges.forEach(([i,j],e)=>{const w=g[e];for(const [a,c] of [[i,j],[j,i]])if(a>=3){
   M[a-3][a-3]+=w;
   if(c>=3)M[a-3][c-3]-=w;else rhs[a-3]+=w*v[c];
 }});
 let u=solve(M,rhs), pred=outputs.map(i=>u[i]);
 if(!target)return pred;
 let e=pred.map((p,i)=>p-target[i]), adj=Array(F).fill(0); outputs.forEach((i,j)=>adj[i]=e[j]);
 let q=solve(M,adj), V=[...v,...u], Q=[0,0,0,...q];
 let grad=edges.map(([i,j])=>-(V[i]-V[j])*(Q[i]-Q[j]));
 return {rmse:Math.sqrt(e.reduce((a,x)=>a+x*x,0)/2),grad};
}
function train(edges,start,task,method,param,old){
 let g=[...start], writes=0,sweeps=0,exposuresA=0,steps=0,maxOld=0;
 for(let k=0;k<epochs;k++){
   let z=response(edges,g,task.v,task.y);sweeps++;
   if(z.rmse<=tol/4 && method!=='joint')break;
   let gr=[...z.grad]; if(method==='joint'){
     let a=response(edges,g,old.v,old.y);sweeps++;exposuresA++;
     if(z.rmse<=tol/4 && a.rmse<=tol/4)break;
     gr=gr.map((x,i)=>(x+a.grad[i])/2);
   }
   if(method==='anchor')gr=gr.map((x,i)=>x+param*(g[i]-start[i]));
   if(method==='threshold')gr=gr.map(x=>Math.abs(x)>param?x:0);
   let newg=g.map((x,i)=>Math.max(.02,Math.min(5,x-eta*gr[i])));
   let moved=newg.reduce((s,x,i)=>s+(Math.abs(x-g[i])>1e-12),0);
   if(!moved)break;writes+=moved;g=newg;steps++;
 }
 return {g,writes,sweeps,exposuresA,steps};
}
const methods=[["none",0],["free",0],...([0.0002,0.0005,0.001,0.002,0.005].map(p=>["threshold",p])),...([0.0005,0.002,0.01,0.03].map(p=>["anchor",p])),["joint",0]];
let rows=[], gradientChecks=0, maxGradientError=0;
for(let id=0;id<300;id++){
 let edges=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(j===i+1||(i===0&&j===N-1)||rnd()<.28)edges.push([i,j]);
 let witness=edges.map(()=>.5+2*rnd()); let A={v:[1,0,.2+.6*rnd()]},B={v:[0,1,.2+.6*rnd()]};
 A.y=response(edges,witness,A.v);B.y=response(edges,witness,B.v);const start=edges.map(()=>1);
 if(id<12){let actual=response(edges,start,A.v,A.y).grad; for(let i=0;i<start.length;i++){let h=1e-5,p=[...start],m=[...start];p[i]+=h;m[i]-=h;let q=(response(edges,p,A.v,A.y).rmse**2-response(edges,m,A.v,A.y).rmse**2)/(2*h);maxGradientError=Math.max(maxGradientError,Math.abs(q-actual[i]));gradientChecks++;}}
 const a=train(edges,start,A,'free',0,null), initial=response(edges,a.g,A.v,A.y).rmse;
 // Test only after common A training; keep every trial and A failures.
 for(const [method,param] of methods){
   const b0=response(edges,a.g,B.v,B.y).rmse;
   const b=method==="none"?{g:a.g,writes:0,sweeps:0,exposuresA:0,steps:0}:train(edges,a.g,B,method,param,A), ae=response(edges,b.g,A.v,A.y).rmse, be=response(edges,b.g,B.v,B.y).rmse;
   rows.push({id,split:id<100?'calibration':'test',edges:edges.length,method,param,initial,b0,ae,be,writes:b.writes,sweeps:b.sweeps,exposuresA:b.exposuresA,steps:b.steps});
 }
}
function agg(rows){const n=rows.length, acquired=rows.filter(r=>r.initial<=tol), B=acquired.filter(r=>r.be<=tol), both=B.filter(r=>r.ae<=tol);return {n,A:acquired.length,B:B.length,joint:both.length,retentionCond:B.length?both.length/B.length:null,meanJointRMSE:rows.reduce((s,r)=>s+(r.ae+r.be)/2,0)/n,meanWrites:rows.reduce((s,r)=>s+r.writes,0)/n,meanSweeps:rows.reduce((s,r)=>s+r.sweeps,0)/n,meanAexposures:rows.reduce((s,r)=>s+r.exposuresA,0)/n};}
const summaries=methods.map(([method,param])=>({method,param,cal:agg(rows.filter(r=>r.split==='calibration'&&r.method===method&&r.param===param)),test:agg(rows.filter(r=>r.split==='test'&&r.method===method&&r.param===param))}));
const chosen={};for(const name of ['threshold','anchor'])chosen[name]=summaries.filter(x=>x.method===name).sort((a,c)=>c.cal.joint-a.cal.joint||a.cal.meanJointRMSE-c.cal.meanJointRMSE||a.cal.meanWrites-c.cal.meanWrites)[0].param;
if(maxGradientError>1e-7)throw Error("gradient check failed");
const need=summaries.map(({method,param})=>({method,param,cal:agg(rows.filter(r=>r.split==="calibration"&&r.method===method&&r.param===param&&r.b0>tol)),test:agg(rows.filter(r=>r.split==="test"&&r.method===method&&r.param===param&&r.b0>tol))}));
for(const name of ["threshold","anchor"])chosen[name]=need.filter(x=>x.method===name).sort((a,c)=>c.cal.joint-a.cal.joint||a.cal.meanJointRMSE-c.cal.meanJointRMSE||a.cal.meanWrites-c.cal.meanWrites)[0].param;
console.log(JSON.stringify({seed:31415926,epochs,eta,tol,gradientChecks,maxGradientError,chosen,summaries,need,rows},null,2));
