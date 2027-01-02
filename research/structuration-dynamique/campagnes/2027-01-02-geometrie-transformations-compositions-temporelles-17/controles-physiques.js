
"use strict";
function run() {
const gcd=(a,d)=>{a=a<0n?-a:a;d=d<0n?-d:d;while(d){[a,d]=[d,a%d]}return a||1n};
const q=(a,d=1n)=>{a=BigInt(a);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){a=-a;d=-d}let g=gcd(a,d);return [a/g,d/g]};
const add=(a,c)=>q(a[0]*c[1]+c[0]*a[1],a[1]*c[1]), mul=(a,c)=>q(a[0]*c[0],a[1]*c[1]), neg=a=>q(-a[0],a[1]), inv=a=>q(a[1],a[0]);const Z=q(0);
const P=(...a)=>a.map(n=>q(n)), at=(p,n)=>p[n]??Z, trim=p=>{while(p.length>1&&!p.at(-1)[0])p.pop();return p};
const plus=(...args)=>trim(Array.from({length:Math.max(...args.map(p=>p.length))},(_,i)=>args.reduce((t,p)=>add(t,at(p,i)),Z)));
const scale=(p,c)=>trim(p.map(x=>mul(x,c))), minus=(p,r)=>plus(p,scale(r,q(-1))), prod=(p,r)=>{let out=Array.from({length:p.length+r.length-1},()=>Z);p.forEach((a,i)=>r.forEach((c,j)=>out[i+j]=add(out[i+j],mul(a,c))));return trim(out)};
const der=p=>p.length===1?[Z]:p.slice(1).map((x,k)=>mul(x,q(k+1))), integ=p=>p.reduce((a,x,i)=>add(a,mul(x,q(1,i+1))),Z), eval1=p=>p.reduce(add,Z);
const fmt=a=>a[0]+"/"+a[1], approx=a=>Number(a[0])/Number(a[1]), z=p=>p.every(x=>x[0]===0n);
let checks=0;function assert(v,label){checks++;if(!v)throw Error(label)}
const M=q(2), K=q(3), D=q(4), L=q(5), R=q(6), C=q(7), T=q(300), G=q(8), KE=q(2), GAM=q(1,10), S=q(3);
assert(mul(R,mul(G,T))[0]*mul(S,S)[1]>mul(S,S)[0]*mul(R,mul(G,T))[1],"thermal-electrical block positive");
const results=[];
for(let mask=1;mask<8;mask++){
const mec=!!(mask&1), th=!!(mask&2), em=!!(mask&4);
const position=mec?scale(P(0,0,1,-2,1),q(1,1000)):P(0), momentum=scale(der(position),M);
const flux=em?scale(P(0,0,1,-1),q(1,100)):P(0), heat=th?P(0,1,-1):P(0);
const velocity=scale(momentum,inv(M)), current=scale(flux,inv(L)), thetaRatio=scale(heat,inv(mul(C,T)));
const ke=mec&&em?KE:Z,gamma=mec&&th?GAM:Z,s=th&&em?S:Z;
const mechanical=mec?plus(der(momentum),scale(position,K),scale(velocity,D),scale(current,neg(ke)),scale(thetaRatio,neg(mul(gamma,T)))):P(0);
const electric=em?plus(der(flux),scale(current,R),scale(velocity,ke),scale(thetaRatio,s)):P(0);
const thermal=th?plus(der(heat),scale(thetaRatio,mul(G,T)),scale(velocity,mul(gamma,T)),scale(current,s)):P(0);
const energy=scale(plus(scale(prod(position,position),K),scale(prod(momentum,momentum),inv(M)),scale(prod(flux,flux),inv(L)),scale(prod(heat,heat),inv(mul(C,T)))),q(1,2));
const pMech=prod(mechanical,velocity),pEM=prod(electric,current),pTh=prod(thermal,thetaRatio);
const dissip=plus(scale(prod(velocity,velocity),D),scale(prod(current,current),R),scale(prod(thetaRatio,thetaRatio),mul(G,T)),scale(prod(current,thetaRatio),mul(q(2),s)));
const supply=plus(pMech,pEM,pTh);
assert(z(minus(der(energy),minus(supply,dissip))),"pointwise identity "+mask);
assert(!energy[0][0]&&!eval1(energy)[0],"terminal storage vanishes "+mask);
assert([position,momentum,flux,heat].every(p=>!p[0][0]&&!eval1(p)[0]),"same full terminal state "+mask);
const W=integ(supply), diss=integ(dissip);
assert(W[0]>0n,"nonzero dissipative loop "+mask);
assert(W[0]===diss[0]&&W[1]===diss[1],"exact integral "+mask);
const reverse = plus(prod(scale(mechanical,q(-1)),scale(velocity,q(-1))),prod(scale(electric,q(-1)),scale(current,q(-1))),prod(scale(thermal,q(-1)),scale(thetaRatio,q(-1))));
assert(z(minus(supply,reverse)),"opposite orientation same quadratic supply "+mask);
let oppositeElectromagneticCost=null;
if(th&&em){
  const inverse=scale(current,q(-1));
  const opposite=plus(scale(prod(velocity,velocity),D),scale(prod(inverse,inverse),R),scale(prod(thetaRatio,thetaRatio),mul(G,T)),scale(prod(inverse,thetaRatio),mul(q(2),s)));
  const V=integ(opposite), gap=add(W,neg(V)), predicted=mul(q(4),mul(s,integ(prod(current,thetaRatio))));
  assert(gap[0]!==0n&&gap[0]===predicted[0]&&gap[1]===predicted[1],"relative orientation changes dissipation "+mask);
  assert(V[0]>0n,"opposite partial orientation remains dissipative "+mask);
  const force2=mec?plus(der(momentum),scale(position,K),scale(velocity,D),scale(inverse,neg(ke)),scale(thetaRatio,neg(mul(gamma,T)))):P(0);
  const voltage2=plus(scale(der(flux),q(-1)),scale(inverse,R),scale(velocity,ke),scale(thetaRatio,s));
  const thermal2=plus(der(heat),scale(thetaRatio,mul(G,T)),scale(velocity,mul(gamma,T)),scale(inverse,s));
  const supply2=plus(prod(force2,velocity),prod(voltage2,inverse),prod(thermal2,thetaRatio));
  assert(z(minus(der(energy),minus(supply2,opposite))),"reversed EM realization exact "+mask);
  oppositeElectromagneticCost={W_J:fmt(V),gap_J:fmt(gap),sameMarginalEnergyHistories:true};
}
results.push({oppositeElectromagneticCost,territoire:[mec?"mécanique":"",th?"thermique":"",em?"électromagnétique":""].filter(Boolean).join("+"),W_J:fmt(W),W_J_approx:approx(W),ports_J:[pMech,pTh,pEM].map(p=>fmt(integ(p))),pathIntegralStorage_Js:fmt(integ(energy))});
}
const pos=scale(P(0,0,1,-2,1),q(1,1000)),vel=der(pos),mom=scale(vel,M),F0=der(mom);const work=integ(prod(F0,vel)), kinetic=scale(prod(vel,vel),mul(M,q(1,2)));
assert(!work[0]&&integ(kinetic)[0]>0n&&!eval1(pos)[0]&&!eval1(mom)[0],"conservative closed loop");
return {checks,results,conservative:{work_J:fmt(work),integralKinetic_Js:fmt(integ(kinetic))}};
}

console.log(JSON.stringify(run(),null,2));
