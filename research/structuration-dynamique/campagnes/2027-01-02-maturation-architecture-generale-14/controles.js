// Node.js, no dependency. Synthetic mathematical controls only.
const subsets=(n)=>Array.from({length:1<<n},(_,i)=>i);
const subset=(a,b)=>(a&b)===a;
const min=F=>[...new Set(F)].filter(a=>!F.some(b=>b!==a&&subset(b,a))).sort((a,b)=>a-b);
const up=(F,n)=>subsets(n).filter(g=>F.some(f=>subset(f,g)));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
let families=0,pairs=0,composition=0;
const fams=n=>subsets((1<<n)-1).map(mask=>subsets(n).slice(1).filter((_,i)=>mask&(1<<i)));
const F3=fams(3);
for(const F of F3){if(!eq(up(F,3),up(min(F),3)))throw Error('up');families++;}
for(const F of F3)for(const G of F3){if(eq(up(F,3),up(G,3))!==eq(min(F),min(G)))throw Error('canonical');pairs++;}
const prod=(a,b)=>{let c=0;for(let i=0;i<2;i++)for(let j=0;j<2;j++)if((a&(1<<i))&&(b&(1<<j)))c|=1<<(2*i+j);return c};
for(const F of fams(2))for(const G of fams(2)){const cross=(F,G)=>F.flatMap(a=>G.map(b=>prod(a,b)));if(!eq(min(cross(F,G)),min(cross(min(F),min(G)))))throw Error('product');composition++;}
const add=(x,y,h)=>x.map((z,i)=>z+h*y[i]);
function simulate(r,f,dt){
 let x=[0,0,0,0,0]; // q,v,i,U, integrated net external energy; unit SI coefficients
 const fun=([q,v,i,U])=>[v,i-v-f,r-i,i*i+v*v-U,(r+v)*i-f*v-U];
 for(let n=0;n<Math.round(20/dt);n++){let a=fun(x),b=fun(add(x,a,dt/2)),c=fun(add(x,b,dt/2)),d=fun(add(x,c,dt)); x=x.map((z,j)=>z+dt*(a[j]+2*b[j]+2*c[j]+d[j])/6);}
 let [q,v,i,U,W]=x;return {r,f,dt,q,v,i,U,T:300+U,voltage:r+v,energyResidual:0.5*v*v+0.5*i*i+U-W,success:v>=.95&&U<=5.1&&i<=2.1};
}
const runs=[.1,.05,.025].flatMap(dt=>[0,1].flatMap(f=>[1,2].map(r=>simulate(r,f,dt))));
const fine=runs.filter(x=>x.dt===.025);
const ok=(r,f)=>fine.find(x=>x.r===r&&x.f===f).success;
const blind=[[1,1],[2,2]],observed=[[1,1],[1,2],[2,1],[2,2]];
const guarantees=P=>P.filter(p=>p.every((r,f)=>ok(r,f)));
const result={families,pairs,composition,runs,blindGuarantees:guarantees(blind),observedGuarantees:guarantees(observed)};
console.log(JSON.stringify(result,null,2));