// Independent finite-transit RTD checks. Node >=18. Run: node volume-rtd.mjs
const eps=.8, p=Math.sqrt(1-eps*eps), qh=p/(1-eps), ql=p/(1+eps), mu=(qh+ql)/2;
const N=typeof process==='undefined'?65536:Number(process.argv[2]??65536);
function run(P){
 const L=mu*P, h=qh*P/2;
 function F(u){const k=Math.floor(u/L), x=u-k*L;return k*P+Math.min(x,h)/qh+Math.max(0,x-h)/ql;}
 const ages=Array.from({length:N},(_,i)=>{const u=(i+.5)*L/N;return F(u)-F(u-1);});
 const avg=f=>ages.reduce((s,t)=>s+f(t),0)/N;
 const moment=mu*avg(x=>x*x), v=avg(x=>(x-1/mu)**2);
 const delta=(qh-mu)*P/2;
 const D=a=>mu*avg(t=>-Math.expm1(-a*t))+Math.expm1(-a);
 let root=null;if(moment>1+1e-10){let lo=1e-5,hi=1;while(D(hi)<0)hi*=2;for(let i=0;i<50;i++){let m=(lo+hi)/2;if(D(m)>0)hi=m;else lo=m;}root=(lo+hi)/2;}
 let err=0;for(const a of [.1,1,2,4,10]){const actual=D(a), jensen=mu*(-Math.expm1(-a/mu))+Math.expm1(-a);err=Math.max(err,Math.max(0,actual-jensen,jensen-actual-mu*a*a*v/2));}
 return {P,mu,meanAge:avg(t=>t),moment,variance:v,delta,guarantee:delta*delta<=mu-1,threshold:root,D01:D(.1),D1:D(1),D4:D(4),varianceBoundResidual:Math.max(0,moment-(1+delta*delta)/mu),captureBoundsResidual:err};
}
const results=[.06,.1,.12,.15,.2,.24,.3,.4,.5,.6,.7,.9,1.2,1.8,3,6,12,60,120].map(run);
console.log(JSON.stringify({eps,p,qh,ql,mu,N,results},null,2));