// Control for sector invariant in a normalized ohmic star, no empirical data.
// Node.js >=18: node controle-masse.mjs
import assert from 'node:assert/strict';
const steps=[.01,.05,.1], thresholds=[0,.005,.02,.05,.1,.2];
const out={cases:0,allActive:0,allFrozen:0,partial:0,positiveRate:0,negativeRate:0,zeroRate:0,maxIdentityError:0,maxFullRate:0,examples:{}};
const dot=(a,c)=>a.reduce((s,x,i)=>s+x*c[i],0), K=g=>dot(g,g)/2;
function rate(g,j,t){
  const S=g.reduce((a,c)=>a+c,0), p=g[j]/S;
  return g.map((_,i)=>(t-p)*((i===j?1:0)-p)/S);
}
for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
 const g=[i,j,k]; for(let src=0;src<3;src++)for(let t=1;t<10;t++){
 const u=rate(g,src,t/10); out.maxFullRate=Math.max(out.maxFullRate,Math.abs(dot(g,u)));
 for(const threshold of thresholds){
  const v=u.map(x=>Math.abs(x)>threshold?x:0), n=v.filter(x=>x!==0).length, r=dot(g,v), leak=-dot(g,u.map((x,a)=>v[a]===0?x:0));
  out.cases++; if(n===0)out.allFrozen++;else if(n===3)out.allActive++;else{
    out.partial++; const sign=r>1e-12?'positive':r< -1e-12?'negative':'zero';
    out[sign+'Rate']++; if(!out.examples[sign])out.examples[sign]={g,src,target:t/10,threshold,u,v,r,leak};
  }
  assert.ok(Math.abs(r-leak)<1e-12);
  for(const dt of steps){
    const q=g.map((x,a)=>x+dt*v[a]); assert.ok(q.every(x=>x>0));
    out.maxIdentityError=Math.max(out.maxIdentityError,Math.abs(K(q)-K(g)-dt*r-dt*dt*dot(v,v)/2));
  }
 }
 }
}
assert.ok(out.maxFullRate<1e-12&&out.maxIdentityError<1e-12);
console.log(JSON.stringify(out,null,2));
