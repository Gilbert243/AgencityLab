// Node.js; normalized SI example, RK4 and independent Taylor-coefficient checks.
// State q,v,i,U, accumulated net external energy. r is prescribed before each segment.
function deriv(x,r){let [q,v,i,U]=x;return [v,i-v,r-i,i*i+v*v-U,(r+v)*i-U]}
function step(x,r,h){let a=deriv(x,r),b=deriv(x.map((z,j)=>z+h*a[j]/2),r),c=deriv(x.map((z,j)=>z+h*b[j]/2),r),d=deriv(x.map((z,j)=>z+h*c[j]),r);return x.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)}
function advance(x,r,t,h){let n=Math.round(t/h);if(Math.abs(n*h-t)>1e-10)throw Error("grid");for(let j=0;j<n;j++)x=step(x,r,h);return x}
function initial(){return [0,0,0,0,0]}
function energyError(x){return x[1]**2/2+x[2]**2/2+x[3]-x[4]}
function assert(test,msg){if(!test)throw Error(msg)}
const results=[];
for(let h of [.02,.01,.005]){
 let p=advance(initial(),1,1,h),m=advance(initial(),-1,1,h),z=advance(initial(),0,1,h);
 assert(p.slice(0,3).every((x,j)=>Math.abs(x+m[j])<1e-12),"odd electric mechanical");
 assert(Math.abs(p[3]-m[3])<1e-12,"even temperature");
 assert(z.every(x=>x===0),"baseline");
 let a=advance(p.slice(),1,1,h),b=advance(m.slice(),1,1,h);
 assert(a[3]>b[3],"thermal distinction after common context");
 results.push({step:h,plus:p,minus:m,afterCommonPlus:a,afterCommonMinus:b,thermalDifference:a[3]-b[3],energyResidual:Math.max(...[p,m,a,b].map(x=>Math.abs(energyError(x))))});
}
const smallTimes=[.1,.05,.025,.0125,.00625];
const asymptotic=smallTimes.map(t=>{let p=advance(initial(),1,t,t/200),m=advance(initial(),-1,t,t/200);return {t,iOverT:p[2]/t,vOverT2:p[1]/t**2,qOverT3:p[0]/t**3,UOverT3:p[3]/t**3,thermalOddDifference:p[3]-m[3]}});
const h=0.0001;let p=advance(initial(),1,1,h),m=advance(initial(),-1,1,h);
const afterSwitch=[.1,.05,.025,.0125].map(t=>{let a=advance(p.slice(),1,t,t/200),b=advance(m.slice(),1,t,t/200);return {t,deltaU:a[3]-b[3],deltaOverT2:(a[3]-b[3])/t**2}});
const limit=2*(1-Math.exp(-1));
assert(Math.abs(asymptotic.at(-1).UOverT3-1/3)<.004,"thermal order");
assert(Math.abs(afterSwitch.at(-1).deltaOverT2-limit)<.025,"switch order");
console.log(JSON.stringify({results,asymptotic,afterSwitch,limit},null,2));
// Exact integer polynomial Lie-derivative checks, variables q,v,i,U,r.
const zeroKey="0,0,0,0,0";
const mono=(exps,c=1)=>new Map([[exps.join(","),c]]);
const vars=Array.from({length:5},(_,j)=>mono(Array.from({length:5},(_,k)=>+(k===j))));
function plus(...ps){const r=new Map;for(const p of ps)for(const [k,c] of p)r.set(k,(r.get(k)||0)+c);return new Map([...r].filter(([k,c])=>c!==0))}
function scale(p,c){return new Map([...p].map(([k,v])=>[k,c*v]).filter(([k,v])=>v!==0))}
function mul(p,q){let terms=[];for(let [a,c] of p)for(let [b,d] of q){let aa=a.split(",").map(Number),bb=b.split(",").map(Number);terms.push(mono(aa.map((x,j)=>x+bb[j]),c*d))}return plus(...terms)}
function partial(p,j){let terms=[];for(let [a,c] of p){let x=a.split(",").map(Number);if(x[j]){let k=x[j]--;terms.push(mono(x,c*k))}}return plus(...terms)}
const [Q,V,I,U,R]=vars;
const field=[V,plus(I,scale(V,-1)),plus(R,scale(I,-1)),plus(mul(I,I),mul(V,V),scale(U,-1))];
function L(p){return plus(...field.map((f,j)=>mul(partial(p,j),f)))}
function atOrigin(p){return new Map([...p].filter(([k,c])=>k.split(",").slice(0,4).every(x=>x==="0")))}
function equals(p,q){return plus(p,scale(q,-1)).size===0}
const targets=[{name:"i",f:I,order:1,coefficient:R},{name:"v",f:V,order:2,coefficient:R},{name:"q",f:Q,order:3,coefficient:R},{name:"U",f:U,order:3,coefficient:scale(mul(R,R),2)}];
for(let {name,f,order,coefficient} of targets){for(let k=1;k<=order;k++){f=L(f);assert(equals(atOrigin(f),k===order?coefficient:new Map),"symbolic "+name+" "+k)}}
console.log(JSON.stringify({exactLieDerivatives:targets.map(({name,order,coefficient})=>({name,order,polynomial:[...coefficient]}))},null,2));