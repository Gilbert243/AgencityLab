const eta=.5, tau=1, rho=.2, delta=.2;
const matrices={definie:[[2,0],[0,2]],indefinie:[[2,0],[0,-2]],indefinie_tournee:[[0,2],[2,0]]};
const quadratic=(K,t)=>{const x=Math.cos(t),y=Math.sin(t);return K[0][0]*x*x+2*K[0][1]*x*y+K[1][1]*y*y};
const norm=(K,t)=>Math.hypot(K[0][0]*Math.cos(t)+K[0][1]*Math.sin(t),K[1][0]*Math.cos(t)+K[1][1]*Math.sin(t));
const frob2=K=>K.flat().reduce((s,x)=>s+x*x,0);
const angles=Array.from({length:3600},(_,i)=>Math.PI*i/3600);
const close=(x,y)=>Math.abs(x-y)<1e-10;
const results={parameters:{eta,tau,rho,delta,grid:angles.length},cases:{}};
for(const [name,K] of Object.entries(matrices)){
  const vals=angles.map(t=>Math.abs(quadratic(K,t)));
  const vector=angles.map(t=>norm(K,t));
  const tr=K[0][0]+K[1][1];
  const three=[0,Math.PI/3,2*Math.PI/3].map(t=>quadratic(K,t));
  const three_sum=three.reduce((s,x)=>s+x*x,0);
  const identity=3/8*(tr*tr+2*frob2(K));
  if(!close(three_sum,identity))throw Error("identity");
  results.cases[name]={frob2:frob2(K),min_scalar:Math.min(...vals),max_scalar:Math.max(...vals),fraction_safe:vals.filter(x=>x*rho>delta+1e-10).length/angles.length,min_vector:Math.min(...vector),max_vector:Math.max(...vector),two_orthogonal:[quadratic(K,0),quadratic(K,Math.PI/2)],three_sum,three_expected:identity};
}
results.fixed_amplitude={A:.1,D_single:4*eta*.1**2/tau,D_three:36*eta*.1**2/tau};
if(!close(results.cases.definie.min_scalar,2)||!close(results.cases.indefinie.min_scalar,0)||!close(results.cases.indefinie_tournee.three_sum,6))throw Error("cases");
console.log(JSON.stringify(results,null,2));
