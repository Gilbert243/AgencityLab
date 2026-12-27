'use strict';
// Exact rational arithmetic; independently checks the finite-horizon reduction.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n}
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]}
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>rat(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],repr=a=>a[0]+'/'+a[1];
const one=rat(1),zero=rat(0);
let scalarComparisons=0,matrixComparisons=0;
const qs=[rat(1,100),rat(1,10),rat(1,2),rat(1),rat(2),rat(10),rat(100)];
for(const q of qs)for(let den=1;den<=16;den++)for(let num=0;num<den;num++){
 const x=rat(num,den),delta=sub(one,x),eps=div(delta,q);
 // White-Lee-Sompolinsky eqs 1–3: fixed innovation noise at each parameter.
 const cov=div(add(one,eps),delta);
 let total=zero;
 for(let j=0;j<20;j++){
  const mc=div(pow(x,j),cov);total=add(total,mc);
  const expectedLag=div(mul(mul(q,delta),pow(x,j)),add(q,delta));
  const expectedH=div(mul(q,sub(one,pow(x,j+1))),add(q,delta));
  if(!eq(mc,expectedLag)||!eq(total,expectedH))throw Error('scalar');
  scalarComparisons+=2;
 }
 const Q=div(q,delta);
 if(!eq(div(one,mul(cov,delta)),div(Q,add(one,Q))))throw Error('infinite horizon');
 scalarComparisons++;
}
function trace2(A){return add(A[0][0],A[1][1])}
function matadd(A,B){return A.map((r,i)=>r.map((v,j)=>add(v,B[i][j])))}
function matmul(A,B){return A.map((r,i)=>r.map((v,j)=>add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j]))))}
function matinv(A){const d=sub(mul(A[0][0],A[1][1]),mul(A[0][1],A[1][0]));return [[div(A[1][1],d),div(neg(A[0][1]),d)],[div(neg(A[1][0]),d),div(A[0][0],d)]]}
for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++)for(let w=-3;w<=3;w++)for(let z=-3;z<=3;z++){
 // H H^T provides a positive-semidefinite signal covariance without a floating eigensolver.
 const sig=[[rat(u*u+v*v),rat(u*w+v*z)],[rat(u*w+v*z),rat(w*w+z*z)]];
 for(const k of [1,2,3])for(const l of [1,2,3]){
  const K=[[rat(k),zero],[zero,rat(l)]],noise=[[rat(1,k),zero],[zero,rat(1,l)]];
  const mc=trace2(matmul(matinv(matadd(sig,noise)),sig));
  const energy2=trace2(matmul(K,sig)); // 2 U_ex / (k_B T), k_B T normalized to 1
  const bound=div(mul(rat(2),energy2),add(rat(2),energy2));
  const iso=sig[0][1][0]===0n && eq(mul(K[0][0],sig[0][0]),mul(K[1][1],sig[1][1]));
  if(!le(mc,bound)||(eq(mc,bound)!==iso))throw Error('matrix');
  matrixComparisons++;
 }
}
const examples=[rat(1,4),rat(1,2),rat(3,4)].map(x=>{
 const eps=rat(1,2),q=rat(1),delta=sub(one,x);
 return {x:repr(x),fixedInnovationC5:repr(div(sub(one,pow(x,5)),add(one,eps))),thermalC5:repr(div(mul(q,sub(one,pow(x,5))),add(q,delta)))};
});
console.log(JSON.stringify({scalarComparisons,matrixComparisons,examples},null,2));
