// No external dependencies. Finite equal-weight prescribed resistance waveform.
// All quantities dimensionless; no physical measurement.
const mean=x=>x.reduce((s,v)=>s+v,0)/x.length;
const bisect=(f,l,h)=>{for(let i=0;i<80;i++){const x=(l+h)/2;if(f(x)>0)l=x;else h=x;}return(l+h)/2};
const F=(a,q)=>-q*Math.expm1(-a/q);
const fp=(a,q)=>{const t=a/q;return -Math.expm1(-t)-t*Math.exp(-t)};
function optimal(r,B,a){
 const inner=(lam)=>r.map(x=>bisect(q=>fp(a,q)-2*lam*x*q,1e-15,1/(2*lam*x)));
 const power=lam=>mean(inner(lam).map((q,i)=>r[i]*q*q));
 let lo=1,hi=1;while(power(lo)<=B)lo/=2;while(power(hi)>B)hi*=2;
 const lam=bisect(l=>power(l)-B,lo,hi);return inner(lam);
}
function gain(r,B,a,policy){
 const S=mean(r.map(x=>1/x)),T=mean(r.map(x=>x**(1/3)));
 let q;
 if(policy==="opt")q=optimal(r,B,a);
 if(policy==="p")q=r.map(x=>Math.sqrt(B/S)/x);
 if(policy==="h")q=r.map(x=>Math.sqrt(B/T)*x**(-1/3));
 const d=mean(q.map(x=>F(a,x)))-F(a,1);
 return {d,power:mean(q.map((x,i)=>r[i]*x*x)),qmean:mean(q),meanReciprocal:mean(q.map(x=>1/x))};
}
const results=[];
for(const r0 of [[.2,1.8],[.5,1.5],[.2,.2,.2,3.4],[.2,.8,2],[.05,.95,2]]){
 const r=r0.map(x=>x/mean(r0)),Bmin=1/mean(r.map(x=>1/x)),Bcrit=mean(r.map(x=>x**(1/3)))**3;
 for(const B of [.95*Bmin,Bmin,(Bmin+Bcrit)/2,Bcrit,1]){
  const rows=[.02,.2,1,2,4,10,30].map(a=>({a,...gain(r,B,a,"opt"),constantPressure:gain(r,B,a,"p").d,harmonicBest:gain(r,B,a,"h").d}));
  const threshold=B>Bmin&&B<Bcrit?bisect(a=>-gain(r,B,a,"opt").d,.0001,100):null;
  if(rows.some(x=>Math.abs(x.power-B)>1e-8||x.d+1e-10<Math.max(x.constantPressure,x.harmonicBest)))throw Error("comparison failed");
  if(B>=Bcrit&&rows.some(x=>x.d<0))throw Error("all gain");
  if(B<=Bmin&&rows.some(x=>x.d>1e-10))throw Error("no gain");
  if(threshold&&!(gain(r,B,.9*threshold,"opt").d<0&&gain(r,B,1.1*threshold,"opt").d>0))throw Error("threshold");
  results.push({r,B,Bmin,Bcrit,threshold,rows});
 }
}

console.log(JSON.stringify(results,null,2));
