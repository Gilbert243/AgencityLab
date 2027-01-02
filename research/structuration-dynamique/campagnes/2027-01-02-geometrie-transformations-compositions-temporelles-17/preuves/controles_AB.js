
function run(){
const assert=(condition,message)=>{if(!condition)throw new Error(message)};
const maps=Array.from({length:8},(_,k)=>Array.from({length:3},(_,i)=>(k>>i)&1));
const relation=(f,g)=>new Set(f.map((x,k)=>x+','+g[k]));
const compose=(r,s)=>new Set([...r].flatMap(p=>[...s].filter(q=>p[2]===q[0]).map(q=>p[0]+','+q[2])));
const equal=(r,s)=>r.size===s.size&&[...r].every(e=>s.has(e));
const kernel=(f,g)=>f.every((x,j)=>f.every((y,k)=>x!==y||g[j]===g[k]));
let factor={cases:0,exist:0,reversible:0},triples={cases:0,strict:0,eq:0};
for(const f of maps)for(const g of maps){
 const R=relation(f,g), functional=[0,1].every(x=>[...R].filter(y=>+y[0]===x).length<=1);
 assert(functional===kernel(f,g),'factorization');
 const reverse=relation(g,f),functionalReverse=[0,1].every(x=>[...reverse].filter(y=>+y[0]===x).length<=1);
 assert((functional&&functionalReverse)===(kernel(f,g)&&kernel(g,f)),'invertibility');
 factor.cases++;if(functional)factor.exist++;if(functional&&functionalReverse)factor.reversible++;
 for(const h of maps){const direct=relation(f,h),composed=compose(R,relation(g,h));assert([...direct].every(x=>composed.has(x)),'inclusion');triples.cases++;if(equal(direct,composed))triples.eq++;else triples.strict++;}
}
const add=(a,c)=>Array.from({length:Math.max(a.length,c.length)},(_,j)=>(a[j]||0)+(c[j]||0));
const neg=a=>a.map(x=>-x);const mul=(a,c)=>{const r=Array(a.length+c.length-1).fill(0);for(let j=0;j<a.length;j++)for(let k=0;k<c.length;k++)r[j+k]+=a[j]*c[k];return r};
const sub=(a,c)=>add(a,neg(c));const qp=[[1,0,-4,5],[1,-3,4],[-1,3]],vp=[[0,0,3,-4],[0,2,-3],[1,-2]],ip=[[0,0,1,-1],[0,1,-1],[1,-1]];
const dp=[sub(mul(qp[1],vp[2]),mul(qp[2],vp[1])),sub(mul(qp[2],vp[0]),mul(qp[0],vp[2])),sub(mul(qp[0],vp[1]),mul(qp[1],vp[0]))];
const det=dp.map((x,k)=>mul(x,ip[k])).reduce(add,[]);while(det.at(-1)===0)det.pop();assert(JSON.stringify(det)===JSON.stringify([0,1,-4,6,-4,1]),'det polynomial');
const z=Math.exp(-1),ev=p=>p.reduceRight((a,c)=>a*z+c,0),q=qp.map(ev),v=vp.map(ev),i=ip.map(ev),d=dp.map(ev),dot=(a,c)=>a.reduce((s,x,j)=>s+x*c[j],0);
assert(Math.abs(dot(q,d))<1e-15&&Math.abs(dot(v,d))<1e-15,'mechanical null');assert(Math.abs(dot(i,d)-z*(1-z)**4)<1e-15,'EM nonnull');
function simulate(a,n){
let x=[0,0,0,0,0],h=1/n,maxBalance=0;
const f=(x,r)=>[x[1],x[2]-x[1],r-x[2],x[2]**2+x[1]**2-x[3],(r+x[1])*x[2]-x[3]];
const step=(x,k,s)=>x.map((y,j)=>y+s*k[j]);
for(let l=0;l<3;l++)for(let j=0;j<n;j++){let r=a[l],k1=f(x,r),k2=f(step(x,k1,h/2),r),k3=f(step(x,k2,h/2),r),k4=f(step(x,k3,h),r);
x=x.map((y,j)=>y+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
maxBalance=Math.max(maxBalance,Math.abs(x[1]**2/2+x[2]**2/2+x[3]-x[4]));}
return {x,maxBalance};
}
let detail=[];
for(const n of [50,100,200]){
let base=simulate(d,n);const thermal=base.x[3];assert(thermal>0,'thermal positive');let samples=[];
for(const e of [0.2,0.1,0.05,0.025]){
let a=d.map((x,j)=>e*x),c=a.map((x,j)=>x+(j===0?e*e:0));
const xa=simulate(a,n),xc=simulate(c,n);
const error=Math.max(...[q,v,i].flatMap((row,k)=>[Math.abs(xa.x[k]-dot(row,a)),Math.abs(xc.x[k]-dot(row,c))]));
assert(error<1e-7,'analytic terminal test');
const D=u=>u-300*Math.log1p(u/300);
samples.push({epsilon:e,straight:xa.x.slice(0,4),curved:xc.x.slice(0,4),mechanicalCurvedOrder2:[xc.x[0]/e**2,xc.x[1]/e**2],thermalStraightOrder2:xa.x[3]/e**2,thermalCurvedOrder2:xc.x[3]/e**2,contrastStraightOrder4:D(xa.x[3])/e**4,contrastCurvedOrder4:D(xc.x[3])/e**4,currentStraightOrder1:xa.x[2]/e,currentCurvedOrder1:xc.x[2]/e,errorTerminal:error,maxBalance:Math.max(xa.maxBalance,xc.maxBalance)});
}
detail.push({stepsPerSecond:n,thermal_d:thermal,thermalContrastLimit:thermal**2/600,samples});
}
return {factor,triples,detPolynomial:det,detValue:z*(1-z)**4,q,v,i,d,dot_q_d:dot(q,d),dot_v_d:dot(v,d),dot_i_d:dot(i,d),mechanicalCurvedCoeff:[q[0],v[0]],detail};
}

console.log(JSON.stringify(run(),null,2));
