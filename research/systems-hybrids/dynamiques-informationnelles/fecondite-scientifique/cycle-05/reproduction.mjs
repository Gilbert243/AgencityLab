function run(alpha,sign,pattern,dt=0.01,overrides={}){
 const p={J:.02,d:.04,kappa:.1,k:.1,L:.05,Rm:1,Rte:1,C:10,Cm:15,G:.2,h:.05,hm:.1,T0:300,theta0:1,T:4,gap:4,end:40,...overrides}
 const stop=pattern==="single"?p.T:2*p.T+p.gap;
 const pulses=pattern==="single"?[[0,sign]]:[[0,sign],[p.T+p.gap,-sign]];
 function motion(t){
  let q=0,v=0,a=0,j=0;
  for(const [start,s] of pulses)if(t>start&&t<start+p.T){const x=Math.PI*(t-start)/p.T,w=Math.PI/p.T;
  q+=s*p.theta0*Math.sin(x)**4;
  v+=s*p.theta0*w*(Math.sin(2*x)-.5*Math.sin(4*x));
  a+=s*p.theta0*w*w*(2*Math.cos(2*x)-2*Math.cos(4*x));
  j+=s*p.theta0*w**3*(-4*Math.sin(2*x)+8*Math.sin(4*x));}
  return {q,v,i:(p.J*a+p.d*v+p.kappa*q)/p.k,di:(p.J*j+p.d*a+p.kappa*v)/p.k}
 }
 function flow(t,y){
  const {q,v,i,di}=motion(t),[x1,x2,xm]=y;
  const t1=p.T0+x1,t2=p.T0+x2,tm=p.T0+xm,D=x2-x1;
  const e=(p.Rm+p.Rte)*i+alpha*D+p.k*v+p.L*di;
  const h1=-alpha*t1*i+.5*p.Rte*i*i+p.G*D-p.h*x1;
  const h2=alpha*t2*i+.5*p.Rte*i*i-p.G*D-p.h*x2;
  const hm=p.Rm*i*i+p.d*v*v-p.hm*xm;
  const out=p.h*(x1+x2)+p.hm*xm;
  const ep=.5*p.Rte*i*i*(1/t1+1/t2)+(p.Rm*i*i+p.d*v*v)/tm+p.G*D*D/(t1*t2)+p.h*x1*x1/(t1*p.T0)+p.h*x2*x2/(t2*p.T0)+p.hm*xm*xm/(tm*p.T0);
  return {dy:[h1/p.C,h2/p.C,hm/p.Cm,e*i,out,i,ep,p.Rm*i*i+p.Rte*i*i,p.d*v*v,alpha*D*i],q,v,i,e,storedMechanical:.5*p.J*v*v+.5*p.kappa*q*q,storedMagnetic:.5*p.L*i*i}
 }
 function plus(y,k,h){return y.map((v,i)=>v+h*k[i])}
 let y=Array(10).fill(0),samples=[],residual=0,minEntropyRate=Infinity,maxI=0,maxV=0,minT=Infinity;
 function snapshot(t){
  const f=flow(t,y); const en=f.storedMechanical+f.storedMagnetic+p.C*(y[0]+y[1])+p.Cm*y[2];
  const entropy=p.C*(Math.log1p(y[0]/p.T0)+Math.log1p(y[1]/p.T0))+p.Cm*Math.log1p(y[2]/p.T0)+y[4]/p.T0;
  residual=Math.max(residual,Math.abs(y[3]-y[4]-en));
  minEntropyRate=Math.min(minEntropyRate,f.dy[6]); maxI=Math.max(maxI,Math.abs(f.i)); maxV=Math.max(maxV,Math.abs(f.e)); minT=Math.min(minT,p.T0+y[0],p.T0+y[1],p.T0+y[2]);
  return {t,q:f.q,omega:f.v,i:f.i,voltage:f.e,T1:p.T0+y[0],T2:p.T0+y[1],Tm:p.T0+y[2],delta:y[1]-y[0],meanRise:(y[0]+y[1])/2,sourceWork:y[3],heatOut:y[4],netCharge:y[5],entropyProduction:y[6],entropyResidual:entropy-y[6],joule:y[7],friction:y[8],PeltierNetWork:y[9],stored:en}
 }
 for(let n=0;n<=Math.round(p.end/dt);n++){const t=n*dt;const s=snapshot(t);if(n%Math.round(.25/dt)===0||n===Math.round(stop/dt))samples.push(s);if(n===Math.round(p.end/dt))break;
 const a=flow(t,y).dy,b=flow(t+dt/2,plus(y,a,dt/2)).dy,c=flow(t+dt/2,plus(y,b,dt/2)).dy,d=flow(t+dt,plus(y,c,dt)).dy;y=y.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6)
 }
 const at=t=>samples.find(s=>Math.abs(s.t-t)<1e-8);
 return {alpha,sign,pattern,dt,p,stop,atStop:at(stop),at20:at(20),at40:at(40),residual,minEntropyRate,maxI,maxV,minT,samples}
}

function approx(lambda,delay=0,alpha=.02){const T=4,gap=4,C=10,T0=300,J=.02,d=.04,kappa=.1,k=.1,a=Math.PI/T;const integral=(-Math.expm1(-lambda*T))/8*(3/lambda-4*lambda/(lambda*lambda+4*a*a)+lambda/(lambda*lambda+16*a*a));return 2*alpha*T0/C*(J*lambda*lambda-d*lambda+kappa)/k*integral*(-Math.expm1(-lambda*(T+gap)))*Math.exp(-lambda*delay)}

function maximize(delay){let lo=Math.log(.005),hi=Math.log(10),best=-1,lb=0;for(let i=0;i<=2000;i++){const l=Math.exp(lo+(hi-lo)*i/2000),v=approx(l,delay);if(v>best){best=v;lb=l}}let a=Math.log(lb)-.015,b=Math.log(lb)+.015;for(let i=0;i<80;i++){let m=a+(b-a)/3,n=b-(b-a)/3;if(approx(Math.exp(m),delay)<approx(Math.exp(n),delay))a=m;else b=n}return Math.exp((a+b)/2)}

const cases=[];
for(const alpha of [0,.02]) for(const pattern of ["single","opposed"]) for(const sign of [1,-1]) cases.push(run(alpha,sign,pattern,.005));
const coarse=run(.02,1,"opposed",.01),fine=run(.02,1,"opposed",.0025);
const principal=cases.find(c=>c.alpha===.02&&c.sign===1&&c.pattern==="opposed");
let symmetry=0,entropyResidual=0;for(const c of cases){for(const s of c.samples)entropyResidual=Math.max(entropyResidual,Math.abs(s.entropyResidual));if(c.sign===1){const r=cases.find(x=>x.sign===-1&&x.alpha===c.alpha&&x.pattern===c.pattern);for(let j=0;j<c.samples.length;j++){const a=c.samples[j],b=r.samples[j];symmetry=Math.max(symmetry,Math.abs(a.q+b.q),Math.abs(a.i+b.i),Math.abs(a.T1-b.T2),Math.abs(a.T2-b.T1),Math.abs(a.sourceWork-b.sourceWork),Math.abs(a.entropyProduction-b.entropyProduction));}}}
const opt=[0,8,28].map(delay=>{const lambda=maximize(delay),G=(10*lambda-.05)/2;const c=run(.02,1,"opposed",.01,{G});const s=c.samples.find(s=>s.t===12+delay);return {delay,lambda,tau:1/lambda,G,predicted:approx(lambda,delay),exact:Math.abs(s.delta),work:c.atStop.sourceWork,residual:c.residual}});
const stress=[];for(const alpha of [.005,.02,.05])for(const lambda of [.005,.02,.045,.1,.2,.4,1,2]){const G=(10*lambda-.05)/2;if(G < -1e-14)continue;const c=run(alpha,1,"opposed",.02,{G:Math.max(0,G)});const exact=Math.abs(c.atStop.delta),pred=approx(lambda,0,alpha);stress.push({alpha,lambda,exact,pred,relativeError:Math.abs(exact-pred)/Math.max(exact,1e-12),energyResidual:c.residual,minTemp:c.minT})}
const curve=[.005,.01,.02,.03,.045,.06,.08,.1,.15,.2,.3,.4,.6,.8,1,1.5,2,3,4,6,10].map(lambda=>({lambda,atStop:approx(lambda),after8:approx(lambda,8),after28:approx(lambda,28)}));
const summary=cases.map(({samples,p,...s})=>s), energyResidual=Math.max(...cases.map(c=>c.residual));
if(energyResidual>1e-8 || entropyResidual>1e-10 || symmetry>1e-10 || cases.some(c=>c.minEntropyRate< -1e-12))throw Error("Physical qualification failed");
console.log(JSON.stringify({summary,symmetry,entropyResidual,energyResidual,convergenceDeltaCoarse:Math.abs(coarse.atStop.delta-principal.atStop.delta),convergenceDeltaFine:Math.abs(fine.atStop.delta-principal.atStop.delta),opt,stress,curve},null,2));
