// Node.js >=18; no dependencies. Exact-grid tests and seeded OU Monte Carlo.
// dimensionless state in thermal units; no physical measurements.
'use strict';
const Qs=[0.001,0.01,0.1,0.5,1,2,10,100],Hs=[1,2,3,5,10,25,100];
function C(q,x,H){return q*(-Math.expm1(H*Math.log(x)))/(q+1-x)}
function slope(q,x,H){return 1-H*(q+1)*x**(H-1)+(H-1)*x**H}
function optimum(q,H){if(H===1)return 0;let l=0,r=1;for(let k=0;k<80;k++){let m=(l+r)/2;if(slope(q,m,H)>0)l=m;else r=m;}return (l+r)/2}
function delayed(q,x,j){return q*(1-x)*x**j/(q+1-x)}
function lagOpt(q,j){if(j===0)return 0;let l=0,r=1;for(let k=0;k<80;k++){let x=(l+r)/2;if(j*(1-x)*(q+1-x)>q*x)l=x;else r=x;}return (l+r)/2}
function capOpt(q,u,H){return Math.min(optimum(q,H),Math.max(0,1-q/u))}
let checks=0, maxGap=0, cases=[];
for(const q of Qs)for(const H of Hs){
 const x=optimum(q,H),best=C(q,x,H);let scan=-1;
 for(let k=0;k<10000;k++){let y=k/10000;scan=Math.max(scan,C(q,y,H));checks++}
 if(scan>best+1e-12)throw Error('horizon optimum');
 maxGap=Math.max(maxGap,best-scan);
 for(const multiple of [1,1.01,2,10,100]){
  const u=q*multiple,y=capOpt(q,u,H),val=C(q,y,H);
  for(let k=0;k<=1000;k++){
   const t=k/1000*(1-q/u);
   if(C(q,t,H)>val+1e-12)throw Error('fixed energy cap');checks++;
  }
  // independent search over variable input work, with upper bounds q,u
  for(let k=0;k<1000;k++){
    const t=k/1000,w=Math.min(q,u*(1-t));
    const z= C(w,t,H);
    if(z>val+1e-12)throw Error('flexible energy cap');checks++;
  }
 }
 if([0.01,1,10].includes(q)&&[1,5,25,100].includes(H))cases.push({q,H,x,C:best,relaxationInSamplePeriods:x===0?0:-2/Math.log(x)});
}
for(const q of Qs)for(const j of [0,1,2,5,25,100]){
 const x=lagOpt(q,j),val=delayed(q,x,j);
 for(let k=0;k<10000;k++){if(delayed(q,k/10000,j)>val+1e-12)throw Error('lag optimum');checks++}
}
let seed=2472026;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+0.5)/4294967296};
function normal(){return Math.sqrt(-2*Math.log(rng()))*Math.cos(2*Math.PI*rng())}
const repetitions=[];
for(const [q,H] of [[0.1,5],[1,5],[1,25],[10,5]]){
 const x=optimum(q,H),a=Math.sqrt(x),expected=C(q,x,H);
 const sims=[];
 for(let rep=0;rep<5;rep++){
  const N=120000,burn=3000;let z=0,history=Array(H).fill(0),sumz=0,sumzz=0,sy=Array(H).fill(0),syy=Array(H).fill(0),szy=Array(H).fill(0);
  for(let t=0;t<N+burn;t++){
   let inp=normal();z=a*z+Math.sqrt(q)*inp+Math.sqrt(1-x)*normal();
   history.pop();history.unshift(inp);
   if(t<burn)continue;sumz+=z;sumzz+=z*z;
   for(let j=0;j<H;j++){let y=history[j];sy[j]+=y;syy[j]+=y*y;szy[j]+=z*y}
  }
  let vz=sumzz-sumz*sumz/N,emp=0;
  for(let j=0;j<H;j++){let vy=syy[j]-sy[j]*sy[j]/N,cov=szy[j]-sumz*sy[j]/N;emp+=cov*cov/(vz*vy)}
  sims.push(emp);
 }
 repetitions.push({q,H,x,expected,sims,mean:sims.reduce((s,v)=>s+v,0)/sims.length,min:Math.min(...sims),max:Math.max(...sims)});
}
let jensenChecks=0;
for(let i=0;i<10000;i++){let n=1+Math.floor(rng()*16);let energies=Array.from({length:n},()=>10**(6*rng()-3));let u=energies.reduce((s,v)=>s+v,0),mc=energies.reduce((s,v)=>s+v/(1+v),0);if(mc>n*u/(n+u)+1e-12)throw Error('energy bound');jensenChecks++}
const output={seedInitial:2472026,gridChecks:checks,maxGridDiscretizationGap:maxGap,jensenChecks,cases,repetitions,noncommuting:[1e-2,1e-4,1e-6].map(q=>({q,x:1-q*q,Cinfinite:q/(q+q*q),C5:C(q,1-q*q,5)}))};
console.log(JSON.stringify(output,null,2));
