'use strict';
// Model from Barato-Hartich-Seifert (2013), Sec II. Grid comparison,
// no physical power measurement. Rates in arbitrary inverse-time units.
const hyper=Math.tanh, sigma=(g,c,K)=>g*c*Math.log((K+c*(K+2*g))/(K-c*(K+2*g)));
let n=0,invalid=0, cases=[];
for(const g of [0.1,1,5])for(const K of [0.5,2,10,100])for(const L of [0,0.05,0.5,2])for(const target of [0.05,0.25,0.5,0.75,0.9]){
 const c=target*Math.exp(2*g*L);
 if(c>=K/(K+2*g)){invalid++;continue}
 let v=sigma(g,c,K);
 for(let i=1;i<=1000;i++){
  let s=K*i/1000;if(s<=2*g*c/(1-c))continue;
  if(sigma(g,c,s)<v-1e-12)throw Error('rate optimizer');n++;
 }
 if(g===1&&K===10&&target===0.5)cases.push({g,K,L,target,c,sigma:v,heatPerKT:v});
 // independent balance equation for mismatch Markov chain
 const kp=(K+c*(K+2*g))/2,km=K-kp,e=(g+km)/(2*g+kp+km);
 if(Math.abs(1-2*e-c)>1e-12)throw Error('stationary mismatch');
 const directed=(1-e)*km-e*kp;
 if(Math.abs(directed+g*c)>1e-10)throw Error('current');
}
console.log(JSON.stringify({comparisons:n,infeasibleCases:invalid,cases},null,2));
