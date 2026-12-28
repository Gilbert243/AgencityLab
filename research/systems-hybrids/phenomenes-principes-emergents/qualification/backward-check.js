// Independent time-coordinate calculation of a periodic square-wave plug flow.
const results=[];const qh=3,ql=1/3,mu=5/3,N=10000;
function age(t,P){
 let n=Math.floor(1/(mu*P)),rem=1-n*mu*P,s=n*P;
 if(rem<1e-13)return s;
 let phase=((t%P)+P)%P;
 while(rem>1e-13){if(phase<1e-13)phase=P;let q=phase>P/2?ql:qh;let d=phase>P/2?phase-P/2:phase;if(q*d>=rem){s+=rem/q;break;}s+=d;rem-=q*d;phase-=d;}
 return s;
}
for (const P of [.05,.6,1.2,2,5,20,100]){
 let qage=0,m2=0,D01=0,D1=0;
 for(let i=0;i<N;i++){const t=(i+.5)*P/N,q=t<P/2?qh:ql,s=age(t,P);qage+=q*s;m2+=q*s*s;D01+=q*(-Math.expm1(-.1*s));D1+=q*(-Math.expm1(-s));}
 results.push({P,qage:qage/N,moment:m2/N,D01:D01/N+Math.expm1(-.1),D1:D1/N+Math.expm1(-1)});
}
console.log(JSON.stringify({N,results},null,2));