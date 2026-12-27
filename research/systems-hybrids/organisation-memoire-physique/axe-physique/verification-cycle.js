/* Vérification numérique cycle OU, sans dépendances. W en unités de k_B T ; mode1 et mode2 = amplitudes normalisées au carré, non travaux. */
console.log(JSON.stringify((function(){

const K=(r,s)=>r*s/(1-r*s);
const f=(u,r,s,c,d,W)=>u*u*K(r,r)+(1-u)**2*K(s,s)+2*u*(1-u)*K(r,s)+ (Math.sqrt(c)*Math.abs(u)+Math.sqrt(d)*Math.abs(1-u))**2/W;
function best(r,s,c,d,W) {
  let A=K(r,r)+K(s,s)-2*K(r,s), B=2*(K(r,s)-K(s,s)), arr=[];
  for(const [lo,hi,p,q] of [[-Infinity,0,-Math.sqrt(c)-Math.sqrt(d),Math.sqrt(d)],[0,1,Math.sqrt(c)-Math.sqrt(d),Math.sqrt(d)],[1,Infinity,Math.sqrt(c)+Math.sqrt(d),-Math.sqrt(d)]]) {
    let u=Math.max(lo,Math.min(hi,-(B+2*p*q/W)/(2*(A+p*p/W))));
    let V=f(u,r,s,c,d,W);
    arr.push({u,V,SNR:1/V,info:.5*Math.log1p(1/V),mode1:W*Math.abs(u)/Math.sqrt(c)/(Math.abs(u)*Math.sqrt(c)+Math.abs(1-u)*Math.sqrt(d)),mode2:W*Math.abs(1-u)/Math.sqrt(d)/(Math.abs(u)*Math.sqrt(c)+Math.abs(1-u)*Math.sqrt(d))});
  }
  return arr.sort((x,y)=>x.V-y.V)[0];
}
function direct(t,r,s,c,d,W) {
 let a=W*t/c, e=W*(1-t)/d;
 let M=1+a*K(r,r), N=1+e*K(s,s), P=Math.sqrt(a*e)*K(r,s);
 let q=(a*N+e*M-2*Math.sqrt(a*e)*P)/(M*N-P*P);
 return 0.5*Math.log1p(q);
}
let tests=0,bad=0,maxUnder=0,maxGap=0,example=null;
for(const r of [.15,.25,.4,.6,.8,.95]) for(const s of [.1,.2,.3,.5,.7,.9]) if(r!==s)for(const c of [.4,1,4])for(const d of [.4,1,4])for(const W of [.05,.2,1,5,20,100]){
 const p=best(r,s,c,d,W);let grid=0;
 for(let j=0;j<=1000;j++)grid=Math.max(grid,direct(j/1000,r,s,c,d,W));
 let val=direct(c*p.mode1/W,r,s,c,d,W);if(Math.abs(val-p.info)>1e-8||p.info<grid-1e-8)bad++;
 maxUnder=Math.max(maxUnder,grid-p.info);maxGap=Math.max(maxGap,p.info-grid);tests++;
 if(Math.abs(p.u)>0.00001&&Math.abs(1-p.u)>0.00001 && p.info-Math.max(direct(0,r,s,c,d,W),direct(1,r,s,c,d,W))>.1 && !example) example={r,s,c,d,W,p,single:[direct(1,r,s,c,d,W),direct(0,r,s,c,d,W)]};
}
let physical=[];
for(let W of [.01,.1,1,5,10,100,1000,1e5]){
 let w=1,h=1,l1=.2,l2=1.5,r=Math.exp(-l1*(w+h)),s=Math.exp(-l2*(w+h)),c=(.5+1/(l1*w))*Math.exp(2*l1*h),d=(.5+1/(l2*w))*Math.exp(2*l2*h);
 let p=best(r,s,c,d,W);physical.push({W,...p,single:[direct(1,r,s,c,d,W),direct(0,r,s,c,d,W)],Icap:-Math.log(r*s),c,d});
}

const w=1,h=1,l1=.2,l2=1.5,r=Math.exp(-l1*(w+h)),s=Math.exp(-l2*(w+h)),c=(.5+1/(l1*w))*Math.exp(2*l1*h),d=(.5+1/(l2*w))*Math.exp(2*l2*h);
const W1=(Math.sqrt(d)-Math.sqrt(c))*Math.sqrt(c)/(K(r,r)-K(r,s)),W2=(Math.sqrt(d)-Math.sqrt(c))*Math.sqrt(d)/(K(r,s)-K(s,s)),W3=(Math.sqrt(d)+Math.sqrt(c))*Math.sqrt(d)/(K(r,s)-K(s,s));
let seed=19990909;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;}
function gaussian(){return Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand());}
function sim(W,R,S,C,D,N=250000){
  const sol=best(R,S,C,D,W), a=Math.sqrt(sol.mode1), g=Math.sqrt(sol.mode2);
  const var1=1+a*a/(1-R*R),var2=1+g*g/(1-S*S), cov=a*g/(1-R*S);
  let x=0,y=0,mean=[0,0,0],sq=[0,0,0,0,0,0];
  for(let j=-2000;j<N;j++){const u=gaussian();x=R*x+a*u+Math.sqrt(1-R*R)*gaussian();y=S*y+g*u+Math.sqrt(1-S*S)*gaussian();if(j>=0){mean[0]+=u;mean[1]+=x;mean[2]+=y;sq[0]+=u*u;sq[1]+=x*x;sq[2]+=y*y;sq[3]+=u*x;sq[4]+=u*y;sq[5]+=x*y;}}
  const [U,X,Y]=mean.map(z=>z/N);const [vu,vx,vy,cux,cuy,cxy]=sq.map(z=>z/N).map((z,i)=>z-[U*U,X*X,Y*Y,U*X,U*Y,X*Y][i]);
  const R2=(cux*cux*vy+cuy*cuy*vx-2*cxy*cux*cuy)/(vx*vy-cxy*cxy)/vu;
  return {W,N,predI:sol.info,empI:-.5*Math.log(1-R2),predCov:[var1,var2,cov],empCov:[vx,vy,cxy]};
}
let simulations=[.1,10,100,1000,1e5].map(W=>sim(W,r,s,c,d));
let degeneracy=[];
for(let W of [1,100,1e8]){let equal=best(.6,.6,1,1,W);degeneracy.push({W,info:equal.info,cap:-Math.log(.6)});}
return {tests,bad,maxUnder,maxGap,example,physical,W1,W2,W3,simulations,degeneracy};
})(),null,2));
