// SD-P02. Deterministic ideal conservation model; no experimental data.
const K=.25, Omega=1.1, A=.65, d0=1.1;
const N=20000, dt=2*Math.PI/Omega/N;
function integralRange(delta,H=0, amplitude=A) {
 let prev=2*d0-(d0+amplitude+H+d0+amplitude*Math.cos(delta)+H*Math.cos(2*delta)), q=0,min=0,max=0;
 for(let j=1;j<=N;j++){
  const th=Omega*j*dt;
  const rate=2*d0-(d0+amplitude*Math.cos(th)+H*Math.cos(2*th)+d0+amplitude*Math.cos(th+delta)+H*Math.cos(2*(th+delta)));
  q+=dt*(prev+rate)/2;prev=rate;min=Math.min(min,q);max=Math.max(max,q);
 }
 return {range:max-min,closure:q};
}
let rows=[];
for(const xi of [0,.1,.3,.5,.7,.9,.99]){
 const delta=Math.PI+Math.asin(xi), analytic=4*A/Omega*Math.abs(Math.cos(delta/2));
 const lambda=2*K*Math.sqrt(1-xi*xi);
 const f=x=>2*K*xi+2*K*Math.sin(x);
 const deriv=-(f(delta+1e-6)-f(delta-1e-6))/2e-6;
 const numeric=integralRange(delta);
 if(Math.abs(numeric.range-analytic)>1e-6 || Math.abs(numeric.closure)>1e-9 || Math.abs(deriv-lambda)>1e-8)throw Error("failed");
 rows.push({xi,analytic,numeric:numeric.range,lambda,lambda_numeric:deriv,closure:numeric.closure});
}
const H=.2, A2=Math.sqrt(A*A-H*H), second=integralRange(Math.PI,H,A2);
if(Math.abs(second.range-2*H/Omega)>1e-6)throw Error("harmonic failed");
console.log(JSON.stringify({K,Omega,A,d0,N,rows,counterexample:{H,A2,variance:A*A/2,variance2:(A2*A2+H*H)/2,predicted:2*H/Omega,numerical:second.range,closure:second.closure}},null,2));
