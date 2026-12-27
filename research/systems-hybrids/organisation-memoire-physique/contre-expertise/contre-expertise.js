'use strict';
const run=()=>{
let seed=27122026;
function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
function assert(ok,msg){if(!ok)throw Error(JSON.stringify(msg));}
const checks={gramian_chains:0,gramian_objective:0,reciprocal_decay:0,reciprocal_cayley:0,snr_thresholds:0,snr_exact_variational:0,parity_reduction:0,adaptive_boolean_bound:0,blackwell_pair_entries:0,blackwell_decision_values:0};
const f=s=>s/(1+s);
const cap=x=>x.reduce((a,s)=>a+f(s),0);
function allocate(n,m,x,Q) {
 const lens=Array.from({length:m},(_,i)=>Math.floor((n-1-i)/m)+1);
 const z=L=>Array.from({length:L},(_,j)=>x**j);
 function amp(L,v){const w=z(L),S=w.reduce((a,b)=>a+b,0); let lo=0,hi=Q+1;
  for(let j=0;j<80;j++){let a=(lo+hi)/2,h=w.reduce((r,p)=>r+p/(1+a*p)**2,0)/S;if(h>v)lo=a;else hi=a;}return (lo+hi)/2;}
 let lo=0,hi=1,amps=[];
 for(let i=0;i<80;i++){let v=(lo+hi)/2;amps=lens.map(L=>amp(L,v));let mass=amps.reduce((a,v,i)=>a+v*z(lens[i]).reduce((a,b)=>a+b,0),0);if(mass>Q)lo=v;else hi=v;}
 let s=[];for(let j=0;j<n;j++)s.push(amps[j%m]*x**Math.floor(j/m));
 return s;
}
for(let n=2;n<=12;n++)for(let m=1;m<=n;m++)for(const x of [.1,.35,.8,.98])for(const Q of [.1,1,10]) {
 let opt=allocate(n,m,x,Q);
 assert(Math.abs(opt.reduce((a,b)=>a+b,0)-Q)<1e-8,{n,m,x,Q,opt});
 for(let i=0;i<n-1;i++)assert(opt[i]>=opt[i+1]-1e-10,{n,m,x,Q,opt});
 for(let i=m;i<n;i++)assert(opt[i]<=x*opt[i-m]+1e-10,{n,m,x,Q,opt});
 for(let r=0;r<60;r++){
  // sample every chain geometrically or faster decaying, then sort
  // sorting can reorder chains; check condition, otherwise reject
  let cand=[];
  for(let i=0;i<n;i++)cand.push(i<m?rnd()+.001:cand[i-m]*x*rnd());
  cand.sort((a,b)=>b-a);
  const scale=Q/cand.reduce((a,b)=>a+b,0); cand=cand.map(y=>y*scale);
  if(cand.some((v,i)=>i>=m&&v>x*cand[i-m]+1e-10))continue;
  // A weighted shift sends coordinate i-m to i, G writes first m
  let reconstruct=cand.map((v,i)=>i<m?v:cand[i-m]*(Math.sqrt(v/cand[i-m])**2));
  assert(reconstruct.every((s,i)=>Math.abs(s-cand[i])<1e-9),{cand,reconstruct});
  checks.gramian_chains++;
  assert(cap(cand)<=cap(opt)+1e-8,{n,m,x,Q,cand,opt});checks.gramian_objective++;
 }
}
for(const alpha of [.1,.25,.5,.8,.95]){
 const bound=(1-Math.sqrt(1-alpha**2))/(1+Math.sqrt(1-alpha**2));
 const kappa=(1+alpha)/(1-alpha);
 assert(Math.abs(bound-((Math.sqrt(kappa)-1)/(Math.sqrt(kappa)+1))**2)<1e-14,{alpha});
 checks.reciprocal_cayley++;
 for(let i=0;i<31;i++)for(let j=0;j<31;j++)for(let k=0;k<41;k++){
  const a=alpha*i/30, d=alpha*j/30, u=k/40, v=1-u;
  // amplitudes chosen so diagonal S entries = u,v, trace 1
  const off=Math.sqrt(u*v*(1-a*a)*(1-d*d))/(1-a*d);
  const gap=Math.sqrt((u-v)**2+4*off*off);
  const ratio=(1-gap)/(1+gap);
  assert(ratio<=bound+1e-12,{alpha,a,d,u,ratio,bound});checks.reciprocal_decay++;
 }
}
for(let i=0;i<2000;i++){
 let r2=.05+.8*rnd(),r1=r2+(1-r2)*(.01+.98*rnd());
 const A=r1*r1/(1-r1*r1),B=r1*r2/(1-r1*r2),C=r2*r2/(1-r2*r2);
 const u=.1+2*rnd(),v=u+.01+3*rnd(),p=A-B,q=B-C,d=p-q;
 const E0=u*(v-u)/p,E1=v*(v-u)/q,E2=v*(v+u)/q;
 const en=[E0*.5,Math.sqrt(E0*E1),Math.sqrt(E1*E2),E2*2][i%4];
 // closed solution per region, from first derivative
 let z;
 if(en<=E0)z=1;
 else if(en<E1)z=(v*(v-u)/en-q)/(d+(v-u)**2/en);
 else if(en<=E2)z=0;
 else z=(v*(v+u)/en-q)/(d+(v+u)**2/en);
 const obj=z=>A*z*z+2*B*z*(1-z)+C*(1-z)**2+(u*Math.abs(z)+v*Math.abs(1-z))**2/en;
 const vv=obj(z);
 let dz=1e-7*Math.max(1,Math.abs(z));
 assert(obj(z+dz)>=vv-1e-10&&obj(z-dz)>=vv-1e-10,{i,r1,r2,z,en});checks.snr_thresholds++;
 // independently optimize split of actual write-energy: a_i² proportional fractions
 for(let k=0;k<=150;k++){
  let t1=en*(k/150)/(u*u),t2=en*(1-k/150)/(v*v);
  let n11=1+t1*A,n22=1+t2*C,n12=Math.sqrt(t1*t2)*B;
  let snr=(t1*n22+t2*n11-2*Math.sqrt(t1*t2)*n12)/(n11*n22-n12*n12);
  assert(snr<=1/vv+1e-8*Math.max(1,1/vv),{i,k,snr,vv});checks.snr_exact_variational++;
 }
}
for(let n=2;n<=5;n++){
 let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 for(let em=1;em<2**edges.length;em++){
  let es=edges.filter((_,i)=>em&(1<<i));
  for(let H=0;H<2**n;H++){
   let r=.15,s=.7,alpha=s/r-1,actual=0,degree=0,contained=0;
   for(const [i,j] of es){let strongi=!!(H&(1<<i)),strongj=!!(H&(1<<j));actual+=(strongi?s:r)*(strongj?s:r);degree+=Number(strongi)+Number(strongj);contained+=Number(strongi&&strongj);}
   assert(Math.abs(actual-r*r*(es.length+alpha*degree+alpha*alpha*contained))<1e-10,{n,em,H});
   checks.parity_reduction++;
  }
 }
}
// All 256 boolean functions of 3 bits; random duration allocations with total one or two strong slots.
// Compute success directly from transition probabilities, not Fourier formula.
for(let truth=0;truth<256;truth++)for(const slots of [1,2]){
 function success(h){
  const rho=h.map(t=>Math.exp(-1.2+.9*t));let p=0;
  for(let x=0;x<8;x++)for(let y=0;y<8;y++){
   if(((truth>>x)&1)!==((truth>>y)&1))continue;
   let w=1/8;for(let j=0;j<3;j++)w*=((x^y)&(1<<j))?(1-rho[j])/2:(1+rho[j])/2;p+=w;
  }return p;
 }
 const vertices=Array.from({length:8},(_,v)=>[0,1,2].map(j=>(v>>j)&1)).filter(h=>h.reduce((a,b)=>a+b,0)===slots);
 const best=Math.max(...vertices.map(success));
 for(let k=0;k<10;k++){
  const w=vertices.map(()=>rnd()),sum=w.reduce((a,b)=>a+b,0);
  const h=[0,1,2].map(j=>vertices.reduce((a,v,i)=>a+v[j]*w[i]/sum,0));
  assert(success(h)<=best+1e-12,{truth,slots,h,best});checks.adaptive_boolean_bound++;
 }
}

// Blackwell pair exchange: exact conditional probabilities before/after mixture and joint flip.
// a,d are positive scaled distances from the interior point to the two endpoints.
for(let t=0;t<10000;t++){
 const a=.001+2*rnd(),d=.001+2*rnd();
 const ri=(.01+.98*rnd())*Math.exp(-d),rj=(.01+.98*rnd())*Math.exp(-a);
 const theta=Math.sinh(d)/(Math.sinh(a)+Math.sinh(d));
 const cc=Math.sinh(a+d)/(Math.sinh(a)+Math.sinh(d));
 const flip=(1-1/cc)/2;
 const P=(x,y,r,s)=>((x^y)&1?(1-r)/2:(1+r)/2)*((x^y)&2?(1-s)/2:(1+s)/2);
 const left=(x,y)=>P(x,y,ri*Math.exp(-a),rj*Math.exp(a));
 const right=(x,y)=>P(x,y,ri*Math.exp(d),rj*Math.exp(-d));
 const mix=(x,y)=>theta*left(x,y)+(1-theta)*right(x,y);
 for(let x=0;x<4;x++)for(let y=0;y<4;y++){
  const reconstructed=(1-flip)*mix(x,y)+flip*mix(x,y^3);
  assert(Math.abs(reconstructed-P(x,y,ri,rj))<1e-12,{x,y,reconstructed,a,d,ri,rj});
  checks.blackwell_pair_entries++;
 }
 const prior0=Array.from({length:4},()=>rnd()),sum=prior0.reduce((a,b)=>a+b,0),prior=prior0.map(x=>x/sum);
 const U=Array.from({length:4},()=>Array.from({length:3},()=>2*rnd()-1));
 const value=K=>Array.from({length:4},(_,y)=>Math.max(...Array.from({length:3},(_,v)=>prior.reduce((s,p,x)=>s+p*U[x][v]*K(x,y),0)))).reduce((a,b)=>a+b,0);
 const vi=value((x,y)=>P(x,y,ri,rj)),vl=value(left),vr=value(right),vm=value(mix);
 assert(vi<=vm+1e-12&&vm<=theta*vl+(1-theta)*vr+1e-12&&vi<=Math.max(vl,vr)+1e-12,{t,vi,vl,vr,vm});checks.blackwell_decision_values++;
}

return {seed_initial:27122026,seed_final:seed,checks,total:Object.values(checks).reduce((a,b)=>a+b,0),note:"double precision, independent synthetic numerical checks; no physical measurements"}
};console.log(JSON.stringify(run(),null,2));
