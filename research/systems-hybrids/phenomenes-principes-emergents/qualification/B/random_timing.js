// Node.js or V8; fixed seed, no dependencies, synthetic OU pair trials.
let seed=20261228; function uniform(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+0.5)/4294967296}
function normal(){return Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform())}
const a=1,l=.05,u=.25,L=u-l,N=512,R=1000,delta=.05;
const varmax=2+(Math.exp(2*a*u)-1)/2, radius=Math.sqrt(varmax/(N*delta));
let rows=[];
for(const w of [0,1,5,10,20,50,100,1000]){
 let covered=0,finite=0,sum=0,ss=0; let bounds=[];
 for(let r=0;r<R;r++){
  let total=0;
  for(let i=0;i<N;i++){
   const h=l+L*uniform(), x=normal(),y=normal(),v=normal(),z=normal();
   const cross=Math.cos(w*h)*(x*x+y*y)/2+Math.sqrt(Math.expm1(2*a*h))*(x*v+y*z)/2;
   total+=cross;
  }
  const m=total/N;sum+=m;ss+=m*m;
  const low=Math.abs(m)-radius;
  const U=low>0?2/a*(2/(L*low))**2:Infinity;
  covered+=+(U>=2*w*w/a);finite+=+Number.isFinite(U);
  if(Number.isFinite(U))bounds.push(U);
 }
 bounds.sort((a,b)=>a-b);
 rows.push({w,truth:2*w*w/a,target:w===0?1:(Math.sin(w*u)-Math.sin(w*l))/(w*L),mean:sum/R,sd:Math.sqrt(ss/R-(sum/R)**2),finite,covered,medianFinite:bounds.length?bounds[Math.floor(bounds.length/2)]:null});
}
const result={seed:20261228,a,l,u,N,R,delta,varmax,radius,rows};

console.log(JSON.stringify(result,null,2));
