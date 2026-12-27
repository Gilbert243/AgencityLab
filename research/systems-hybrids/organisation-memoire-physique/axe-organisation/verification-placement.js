'use strict';
// Démonstrations de contrat uniquement, sans mesures physiques.
// Entiers exacts IEEE-754 : toutes les quantités vérifiées restent sous 2^53.
function pop(x){let n=0;while(x){n+=x&1;x>>>=1;}return n;}
function check(ok,msg){if(!ok)throw Error(msg);}
const result={booleanFunctions:0,terminalCases:0,terminalComparisons:0,staticDominanceChecks:0,bayesComparisons:0,bayesDominanceChecks:0,bayesStrictVsNative:0,multiHorizonCases:0,multiFunctionCases:0,multiFunctionChecks:0,decisionCases:0,decisionChecks:0,mixingKernelChecks:0,graphCount:0,graphChecks:0,degreeFailureCases:0,quadraticChecks:0,hardnessChecks:0,example:{}};
const pairs=[[3,1,4],[4,1,5],[2,1,3],[3,2,4]];
// Exact expectation numerators for uniform X, noise with correlations R_i/D.
// denominator 2^(2n)*D^n for both direct and Fourier numerators.
function direct(f,R,D,n){let num=0,M=1<<n;for(let x=0;x<M;x++)for(let e=0;e<M;e++){let w=1;for(let i=0;i<n;i++)w*=D+(((e>>i)&1)?-R[i]:R[i]);num+=f[x]*f[x^e]*w;}return num;}
function bayesDirect(f,R,D,n){let score=0,M=1<<n;for(let y=0;y<M;y++){let z=0;for(let x=0;x<M;x++){let w=1,e=x^y;for(let i=0;i<n;i++)w*=D+(((e>>i)&1)?-R[i]:R[i]);z+=f[x]*w;}score+=Math.abs(z);}return score;}
function bayesSpectral(F,R,D,n){let score=0,M=1<<n;for(let y=0;y<M;y++){let z=0;for(let S=0;S<M;S++){let t=F[S]*(pop(S&y)%2?-1:1);for(let i=0;i<n;i++)t*=((S>>i)&1)?R[i]:D;z+=t;}score+=Math.abs(z);}return score;}
function spectrum(f,n){const M=1<<n;return Array.from({length:M},(_,S)=>f.reduce((v,fx,x)=>v+fx*(pop(x&S)%2?-1:1),0));}
function spectral(F,R,D,n){let z=0;for(let S=0;S<(1<<n);S++){let t=F[S]*F[S];for(let i=0;i<n;i++)t*=((S>>i)&1)?R[i]:D;z+=t;}return z;}
for(let n=2;n<=3;n++){
 const M=1<<n;
 for(let fi=0;fi<(1<<M);fi++){
  result.booleanFunctions++;
  let f=Array.from({length:M},(_,x)=>(fi>>x)&1?1:-1),F=spectrum(f,n);
  for(let k=1;k<n;k++){
   let masks=Array.from({length:M},(_,i)=>i).filter(i=>pop(i)===k);
   for(let [s,r,d] of pairs)for(let T=1;T<=3;T++){
    result.terminalCases++;
    const D=d**T;
    let R=(h)=>h.map(t=>s**t*r**(T-t));
    let scores=masks.map(H=>direct(f,R(Array.from({length:n},(_,i)=>((H>>i)&1)*T)),D,n));
    let staticMax=Math.max(...scores),max=-Infinity;
    let staticBayes=Math.max(...masks.map(H=>bayesDirect(f,R(Array.from({length:n},(_,i)=>((H>>i)&1)*T)),D,n))),bayesMax=-Infinity;
    for(let id=0;id<masks.length**T;id++){let q=id,h=Array(n).fill(0);for(let t=0;t<T;t++){let H=masks[q%masks.length];q=Math.floor(q/masks.length);for(let i=0;i<n;i++)h[i]+=(H>>i)&1;}
      const corr=R(h),u=direct(f,corr,D,n),v=spectral(F,corr,D,n);
      check(Number.isSafeInteger(u)&&Number.isSafeInteger(v)&&u===v,'direct/spectral mismatch');
      check(u<=staticMax,'static dominance counterexample');result.terminalComparisons++;result.staticDominanceChecks++;
      max=Math.max(max,u);
      const bu=bayesDirect(f,corr,D,n),bv=bayesSpectral(F,corr,D,n);
      check(Number.isSafeInteger(bu)&&Number.isSafeInteger(bv)&&bu===bv,'bayes exact mismatch');
      check(bu>=u&&bu<=staticBayes,'bayes native/rounding mismatch');
      if(bu>u)result.bayesStrictVsNative++;
      result.bayesComparisons++;result.bayesDominanceChecks++;bayesMax=Math.max(bayesMax,bu);
    }
    check(max===staticMax&&bayesMax===staticBayes,'max equality');
   }
  }
 }
}
// Every simple graph on 2–5 vertices, all nonempty placements k≤n.
// Direct pair score numerator vs graph identity; if two largest-degree choices tie,
// degree heuristic failure reported only when EVEN best degree-max placement is worse.
for(let n=2;n<=5;n++){
 const all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);
 for(let g=1;g<(1<<all.length);g++){
  result.graphCount++;
  const edges=all.filter((_,i)=>(g>>i)&1),m=edges.length;
  let deg=Array(n).fill(0);for(const [i,j] of edges){deg[i]++;deg[j]++;}
  for(let k=1;k<=n;k++){
   const Hs=Array.from({length:1<<n},(_,H)=>H).filter(H=>pop(H)===k);
   const stats=Hs.map(H=>({H,D:deg.reduce((v,a,i)=>v+a*((H>>i)&1),0),E:edges.filter(([i,j])=>((H>>i)&1)&&((H>>j)&1)).length}));
   const maxD=Math.max(...stats.map(z=>z.D)),maxE=Math.max(...stats.map(z=>z.E));
   for(let [s,r,d] of [...pairs,[2*m+2,1,2*m+3]]){
    const delta=s-r;
    let best=-1,bestD=-1;
    for(const {H,D,E} of stats){
     let directSum=edges.reduce((z,[i,j])=>z+(((H>>i)&1)?s:r)*(((H>>j)&1)?s:r),0);
     const predicted=m*r*r+delta*r*D+delta*delta*E;
     check(directSum===predicted,'graph mismatch');result.graphChecks++;
     best=Math.max(best,directSum);if(D===maxD)bestD=Math.max(bestD,directSum);
    }
    if(bestD<best)result.degreeFailureCases++;
    if(delta/r>2*m){for(const {H,D,E} of stats)if(m*r*r+delta*r*D+delta*delta*E===best){check(E===maxE,'hardness reduction failed');result.hardnessChecks++;}}
   }
  }
 }
}
// complete bipartite formula for maximum over x (number strong in first side).
for(let a=1;a<=8;a++)for(let c=a+1;c<=10;c++)for(let k=1;k<=a;k++)for(let [s,r,d] of pairs){
 const delta=s-r;let best=-Infinity;
 for(let x=0;x<=k;x++)best=Math.max(best,r*(k*a+x*(c-a))+delta*x*(k-x));
 const x0=Math.max(0,Math.min(k,k/2+(c-a)*r/(2*delta)));
 let candidate=Math.max(...[Math.floor(x0),Math.ceil(x0)].map(x=>r*(k*a+x*(c-a))+delta*x*(k-x)));
 check(best===candidate,'bipartite optimum');result.quadraticChecks++;
}
// Two slots, two successive demanded bits. Weights 1–5, rates rational:
for(let [s,r,d] of pairs)for(let w1=1;w1<=5;w1++)for(let w2=1;w2<=5;w2++){
 const stat1=w1*s*d+w2*r*r, stat2=w1*r*d+w2*s*s;
 const sw12=w1*s*d+w2*r*s, sw21=w1*r*d+w2*r*s;
 check(sw12>stat1&&sw12>sw21,'positive gain');
 check(Math.sign(sw12-stat2)===Math.sign(w1*d-w2*s),'weighted threshold');
 check(Math.max(stat1,stat2,sw12,sw21)===(w1*d>=w2*s?sw12:stat2),'schedule optimum');
 result.multiHorizonCases++;
}
// General result: piecewise-static layouts suffice between query epochs.
// 4 micro-slots, queries after slots 2 and 4. Exhaustive n=2 and 16 selected
// functions for n=3; compare unrestricted four assignments vs two repeated.
for(let n=2;n<=3;n++){
 const M=1<<n, ids=n===2?Array.from({length:1<<M},(_,x)=>x):[0,1,2,3,5,7,15,24,51,60,85,90,102,128,150,255];
 for(let k=1;k<n;k++)for(let [s,r,d] of [[3,1,4],[3,2,4]]){
  let masks=Array.from({length:M},(_,i)=>i).filter(H=>pop(H)===k);
  let cache=new Map();
  function score(fid,h,t){let key=[fid,t,h.join('')].join(':');if(cache.has(key))return cache.get(key);let f=Array.from({length:M},(_,x)=>((fid>>x)&1)?1:-1);const R=h.map(u=>s**u*r**(t-u)),D=d**t,v=bayesDirect(f,R,D,n);cache.set(key,v);return v;}
  let schedules=[];
  for(let id=0;id<masks.length**4;id++){let z=id,Hs=[],h=Array(n).fill(0),h2;
   for(let j=0;j<4;j++){let H=masks[z%masks.length];z=Math.floor(z/masks.length);Hs.push(H);for(let i=0;i<n;i++)h[i]+=(H>>i)&1;if(j===1)h2=h.slice();}
   schedules.push({h2,h4:h,restricted:Hs[0]===Hs[1]&&Hs[2]===Hs[3]});
  }
  for(let f1 of ids)for(let f2 of ids){result.multiFunctionCases++;let optimum=-Infinity,optimumRestricted=-Infinity;
   for(let cal of schedules){const scoreTotal=score(f1,cal.h2,2)*d**(2*n)+score(f2,cal.h4,4);check(Number.isSafeInteger(scoreTotal),'score too large');optimum=Math.max(optimum,scoreTotal);if(cal.restricted)optimumRestricted=Math.max(optimumRestricted,scoreTotal);result.multiFunctionChecks++;}
   check(optimum===optimumRestricted,'piecewise static discrepancy');
  }
 }
}
// Arbitrary prior and finite actions, utility may be signed. Exact integer comparisons.
let seed=20261227;
const rand=(m)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;};
function decisionScore(prior,utils,R,D,n){let score=0,M=1<<n;for(let y=0;y<M;y++){let best=-Infinity;for(let u of utils){let v=0;for(let x=0;x<M;x++){let w=1,e=x^y;for(let i=0;i<n;i++)w*=D+(((e>>i)&1)?-R[i]:R[i]);v+=prior[x]*u[x]*w;}best=Math.max(best,v);}score+=best;}return score;}
for(let n=2;n<=3;n++)for(let k=1;k<n;k++)for(let trial=0;trial<60;trial++){
 const M=1<<n,prior=Array.from({length:M},()=>rand(6));if(!prior.some(x=>x))prior[0]=1;
 const U=[0,1].map(()=>[0,1,2].map(()=>Array.from({length:M},()=>rand(9)-4)));
 const [s,r,d]=pairs[trial%pairs.length], masks=Array.from({length:M},(_,i)=>i).filter(i=>pop(i)===k);
 let S=[new Map(),new Map()];
 function value(which,h,t){let key=h.join(',');if(S[which].has(key))return S[which].get(key);let R=h.map(u=>s**u*r**(t-u)),v=decisionScore(prior,U[which],R,d**t,n);S[which].set(key,v);return v;}
 let opt=-Infinity,restricted=-Infinity,terminal=-Infinity,staticTerm=-Infinity;
 for(let id=0;id<masks.length**4;id++){
  let z=id,Hs=[],h=Array(n).fill(0),h2;
  for(let j=0;j<4;j++){let H=masks[z%masks.length];z=Math.floor(z/masks.length);Hs.push(H);for(let i=0;i<n;i++)h[i]+=(H>>i)&1;if(j===1)h2=h.slice();}
  let last=value(1,h,4),total=value(0,h2,2)*d**(2*n)+last;
  check(Number.isSafeInteger(total)&&Number.isSafeInteger(last),'decision integer precision');
  opt=Math.max(opt,total);terminal=Math.max(terminal,last);
  if(Hs[0]===Hs[1]&&Hs[2]===Hs[3])restricted=Math.max(restricted,total);
  if(Hs.every(H=>H===Hs[0]))staticTerm=Math.max(staticTerm,last);result.decisionChecks++;
 }
 check(opt===restricted&&terminal===staticTerm,'general utility reduction failed');result.decisionCases++;
}
// Randomized Blackwell endpoint experiment with common flip; test its entire pair transition kernel.
// A=e^a≥1, C=e^c≥1. Base correlations chosen positive small enough that all endpoints valid.
for(let A of [1,1.1,1.5,2,3,5])for(let C of [1,1.2,1.6,2,4,7]){if(A===1&&C===1)continue;
 const shA=(A-1/A)/2,shC=(C-1/C)/2,theta=shC/(shA+shC);
 const cf=theta*(A+1/A)/2+(1-theta)*(C+1/C)/2;
 check(cf>=1-1e-12,'mix factor');
 for(let rho of [.01,.09,.15,.18])for(let sigma of [.03,.07,.11,.19]){
  if(rho*C>1||sigma*A>1)continue;
  for(let x0 of [-1,1])for(let x1 of [-1,1])for(let y0 of [-1,1])for(let y1 of [-1,1]){
   const K=(u,v,rho,sigma)=>(1+x0*u*rho)*(1+x1*v*sigma)/4;
   const mixed=(u,v)=>theta*K(u,v,rho/A,sigma*A)+(1-theta)*K(u,v,rho*C,sigma/C);
   const flip=(1-1/cf)/2,actual=(1-flip)*mixed(y0,y1)+flip*mixed(-y0,-y1);
   check(Math.abs(actual-K(y0,y1,rho,sigma))<1e-12,'garbling mismatch');result.mixingKernelChecks++;
  }
 }
}
const mean=(a,c)=>.5+(a+c)/4;
const K23=(T)=>{let s=.8**T,r=.5**T;return {T,s,r,allHubs:.5+s*r/2,mixed:.5+(s*s+3*s*r+2*r*r)/12};};
result.example={K23sameRates:[K23(1),K23(2)],s:.8,r:.2,static1:mean(.8,.2**2),static2:mean(.2,.8**2),switch12:mean(.8,.8*.2),K23:{short:{s:.9,r:.6,allHubs:.5+.9*.6/2,mixed:.5+(.9**2+3*.9*.6+2*.6**2)/12},long:{s:.8,r:.1,allHubs:.5+.8*.1/2,mixed:.5+(.8**2+3*.8*.1+2*.1**2)/12}}};
console.log(JSON.stringify(result,null,2));
