// SD-P04 toy exercise: limits of transfer from scalar relaxation to sparse-input forecast.
// Node.js >= 18, no dependencies. Run: node coverage_relaxation.js
const rho=.8, phi=.8, h=1, sigma=.8, threshold=.79;
function run(c, mask, K) {
 const A=[[rho-c,c],[c,rho-c]];
 const v=[...mask], w=[[],[]];
 for(let i=0;i<K;i++){
  w[0].push(v[0]);w[1].push(v[1]);
  const t=A.map(r=>r[0]*v[0]+r[1]*v[1]);v[0]=t[0];v[1]=t[1];
 }
 const d=w.map(r=>r.reduce((s,u,i)=>s+u*phi**(h+i),0));
 const C=w.map((r,a)=>w.map((q,b)=>{
  let s=a===b?sigma**2:0;
  for(let i=0;i<K;i++)for(let j=0;j<K;j++)s+=r[i]*q[j]*phi**Math.abs(i-j);
  return s;
 }));
 const det=C[0][0]*C[1][1]-C[0][1]*C[1][0];
 const explained=(C[1][1]*d[0]**2+C[0][0]*d[1]**2-2*C[0][1]*d[0]*d[1])/det;
 return {c,mask,det,rmse:Math.sqrt(1-explained)};
}
const conditions=[0,.1,.2,.3,.4];
const results=conditions.flatMap(c=>[[1,0],[0,1],[1,1]].map(mask=>run(c,mask,256)));
function exact(c, mask) {
  // Sum of double geometric series for modes lambda, mu.
  const modes=[rho,rho-2*c];
  const T=[[1,1],[1,-1]].map((row,i)=>row.map((v,k)=>v*(mask[0]+(k===0?1:-1)*mask[1])/2));
  const R=(l,m)=>(1/(1-l*phi)+1/(1-m*phi)-1)/(1-l*m);
  const d=T.map(row=>row.reduce((s,v,k)=>s+v*phi**h/(1-modes[k]*phi),0));
  const C=T.map((r,i)=>T.map((q,j)=>r.reduce((s,v,k)=>s+q.reduce((t,z,l)=>t+v*z*R(modes[k],modes[l]),0),0)+(i===j?sigma**2:0)));
  const det=C[0][0]*C[1][1]-C[0][1]*C[1][0];
  const explained=(C[1][1]*d[0]**2+C[0][0]*d[1]**2-2*C[0][1]*d[0]*d[1])/det;
  return Math.sqrt(1-explained);
}
const check=conditions.flatMap(c=>[[1,0],[0,1],[1,1]].map(mask=>run(c,mask,384)));
console.log(JSON.stringify({rho,phi,h,sigma,threshold,results, minCoverage:conditions.map(c=>({c,f:Math.min(...results.filter(r=>r.c===c&&r.rmse<=threshold).map(r=>r.mask.reduce((a,x)=>a+x,0)/2))})), maxAnalyticDifference:Math.max(...results.map(r=>Math.abs(r.rmse-exact(r.c,r.mask)))), maxNumericalDifference:Math.max(...results.map((r,i)=>Math.abs(r.rmse-check[i].rmse)))},null,2));
