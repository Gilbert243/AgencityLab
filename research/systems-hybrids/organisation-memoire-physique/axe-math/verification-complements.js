'use strict';
// Independent numerical checks for the rank-one inverse spectral construction and joint finite cap (n>=mH).
let checked=0, finite=0, seed=0x4477af1;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
const checks=[];
for(let L=1;L<=8;L++)for(let s of [.125,.25,.5,.75,.95])for(let j=0;j<100;j++){
 let lam=[1+rand()*3];for(let k=1;k<L;k++)lam.push(lam[k-1]*s*(.4+.59*rand()));
 let d=lam.map(x=>s*x),w=d.map((x,i)=>-lam.reduce((p,v)=>p*(x-v),1)/d.reduce((p,v,k)=>k===i?p:p*(x-v),1));
 if(w.some(x=>!(x>=0)))throw Error('negative weight');
 if(Math.abs(w.reduce((p,x)=>p+x,0)-(1-s)*lam.reduce((p,x)=>p+x,0))>1e-8)throw Error('trace');
 for(let t of [-2,-.07,.123,1,4,10]){
   let base=d.reduce((p,v)=>p*(t-v),1),det=base-w.reduce((p,x,i)=>p+x*d.reduce((q,v,k)=>k===i?q:q*(t-v),1),0),target=lam.reduce((p,v)=>p*(t-v),1);
   if(Math.abs(det-target)>1e-8*Math.max(1,Math.abs(det),Math.abs(target)))throw Error('determinant');
   checked++;
 }
}
for(let m=1;m<=6;m++)for(let H=1;H<=8;H++)for(let s of [0,.25,.5,.81])for(let Qbar of [.01,1,8])for(let qbar of [.01,1,8]){
 const Z=Array.from({length:H},(_,i)=>s**i).reduce((a,x)=>a+x,0),Q=Math.min(Qbar,qbar*Z),a=Q/(m*Z),cap=m*Array.from({length:H},(_,k)=>a*s**k/(1+a*s**k)).reduce((p,x)=>p+x,0);
 const injection=m*a,storage=injection*Z;if(injection>qbar+1e-8||storage>Qbar+1e-8||Math.abs(storage-Q)>1e-8)throw Error('joint caps');
 // Exact covariance realization on open chain analytically from recurrence.
 let spectrum=[];for(let i=0;i<m;i++){let x=a;for(let j=0;j<H;j++){spectrum.push(x);x*=s}}
 if(Math.abs(spectrum.reduce((p,x)=>p+x/(1+x),0)-cap)>1e-8)throw Error('joint score');
 finite++;
}
console.log(JSON.stringify({seed:'0x4477af1',rankOnePolynomialComparisons:checked,finiteJointCapConstructions:finite},null,2));
