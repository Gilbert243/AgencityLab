// Independent verification: exact terminal Bayes evaluation under native BSC.
// Node.js or any V8 JavaScript runtime. No dependencies.
function uniformBoolean(){
// Reproduction indépendante: comparaison Bayes terminal, décodeur optimal, bruit binaire indépendant.
// n=3, toutes fonctions booléennes, h_i entier en unités de Δ, k=1 ou 2, T=6 Δ.
const n=3,N=1<<n,T=6;
function bayes(mask, h, slow, fast) {
 const rho=h.map(v=>Math.exp(-2*fast*T+2*(fast-slow)*v));
 let score=0;
 for(let y=0;y<N;y++){
  let a=0;
  for(let x=0;x<N;x++){
   let p=1/N;
   for(let i=0;i<n;i++)p*=(((x^y)>>i)&1)?(1-rho[i])/2:(1+rho[i])/2;
   a+=(((mask>>x)&1)?1:-1)*p;
  }
  score+=Math.abs(a);
 }
 return (1+score)/2;
}
let tests=0,mismatch=0,maxGap=0,byK={};
for(const [slow,fast] of [[.02,.11],[.03,.4],[.1,.11],[0,.2]])for(let k=1;k<=2;k++){
 const schedules=[];
 for(let i=0;i<=T;i++)for(let j=0;j<=T;j++){
  let l=k*T-i-j;if(l>=0&&l<=T)schedules.push([i,j,l]);
 }
 const vertices=schedules.filter(h=>h.every(x=>x===0||x===T));
 let count=0;
 for(let m=0;m<1<<N;m++){
  const opt=Math.max(...vertices.map(h=>bayes(m,h,slow,fast)));
  for(const h of schedules){
   const delta=bayes(m,h,slow,fast)-opt;tests++;count++;
   maxGap=Math.max(maxGap,delta);if(delta>1e-12)mismatch++;
  }
 }
 byK[[slow,fast,k].join(",")]={count,schedules:schedules.length,vertices:vertices.length};
}
const s=.8,r=.2,twoDeadline={static1:(2+s+r*r)/4,static2:(2+r+s*s)/4,adaptive:(2+s+r*s)/4};
return {tests,mismatch,maxGap,byK,twoDeadline};
}
function arbitraryPrior(){
// Bayes sous prior arbitraire (non uniforme, éventuellement corrélé), sans observation avant l'échéance.
const T=6,n=3,N=1<<n;let seed=20261227;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;}
function bayes(mask,h,slow,fast,pX){let rho=h.map(v=>Math.exp(-2*fast*T+2*(fast-slow)*v));let score=0;for(let y=0;y<N;y++){let a=0;for(let x=0;x<N;x++){let p=pX[x];for(let i=0;i<n;i++)p*=(((x^y)>>i)&1)?(1-rho[i])/2:(1+rho[i])/2;a+=(((mask>>x)&1)?1:-1)*p;}score+=Math.abs(a);}return(1+score)/2;}
let tests=0,mismatch=0,maxGap=0;
for(let i=0;i<100;i++){let weights=Array.from({length:N},()=>rand()<.2?0:rand()**3);let sum=weights.reduce((a,c)=>a+c,0);if(sum===0){weights[0]=1;sum=1;}let p=weights.map(x=>x/sum);let slow=rand()*.1,fast=slow+rand()*.6,k=1+i%2,mask=Math.floor(rand()*256);const sched=[];for(let j=0;j<=T;j++)for(let l=0;l<=T;l++){let m=k*T-j-l;if(m>=0&&m<=T)sched.push([j,l,m]);}let opt=Math.max(...sched.filter(h=>h.every(x=>x===0||x===T)).map(h=>bayes(mask,h,slow,fast,p)));for(const h of sched){let gap=bayes(mask,h,slow,fast,p)-opt;maxGap=Math.max(maxGap,gap);tests++;if(gap>1e-12)mismatch++;}}
return {tests,mismatch,maxGap,seed_end:seed};
}
function finiteDecision(){
// Reproduction indépendante de la convexité par échange : actions finies, utilité quelconque, prior arbitraire.
const n=3,N=1<<n,T=5;
let seed=17631;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;};
function value(p,u,h,slow,fast){const rho=h.map(d=>Math.exp(-2*fast*T+2*(fast-slow)*d));let ans=0;for(let y=0;y<N;y++){const v=u.map(()=>0);for(let x=0;x<N;x++){let prob=p[x];for(let i=0;i<n;i++)prob*=(((x^y)>>i)&1)?(1-rho[i])/2:(1+rho[i])/2;for(let a=0;a<u.length;a++)v[a]+=prob*u[a][x];}ans+=Math.max(...v);}return ans;}
let tests=0,mismatch=0,maxGap=0;
for(let j=0;j<300;j++){let p=Array.from({length:N},()=>rand()**2);const sum=p.reduce((a,b)=>a+b,0);p=p.map(x=>x/sum);const u=Array.from({length:2+j%5},()=>Array.from({length:N},()=>2*rand()-1));const slow=.1*rand(),fast=slow+.6*rand(),k=1+j%2;const sched=[];for(let d=0;d<=T;d++)for(let e=0;e<=T;e++){let f=k*T-d-e;if(f>=0&&f<=T)sched.push([d,e,f]);}const opt=Math.max(...sched.filter(h=>h.every(d=>d===0||d===T)).map(h=>value(p,u,h,slow,fast)));for(const h of sched){let gap=value(p,u,h,slow,fast)-opt;tests++;maxGap=Math.max(maxGap,gap);if(gap>1e-12)mismatch++;}}
return {tests,mismatch,maxGap,seed_end:seed};
}
const results={uniformBoolean:uniformBoolean(),arbitraryPrior:arbitraryPrior(),finiteDecision:finiteDecision()};
console.log(JSON.stringify(results,null,2));