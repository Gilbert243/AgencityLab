// Exact rational verification at the critical relaxed tolerance.
// Run node seuil-tolerance.mjs. Only a check of the explicit family.
let points=0,initial=0,query=0,below=0;
const abs=x=>x<0n?-x:x;
for(let T=1n;T<=64n;T++){
 const N=2n*T,M=40n*N*N+4n*N+4n,L=64n*N*N+16n;
 for(const variant of [1,2]){
  const E=variant===1?M+1n:2n*M+L, e=variant===1?1n:2n, D=8n*E;
  const qnum=variant===1?E+1n:E+L;
  for(let i=1n;i<=T;i++){
   const a=2n*i-1n,c=2n*i;
   const X=D*(a+c)/2n,Y=D*(a*a+c*c)/2n+qnum;
   if(!(X>=0n&&X<=N*D&&Y>=0n&&Y<=N*N*D))throw Error("box");
   points++;
   for(let j=1n;j<=T;j++)for(let sign of [-1n,1n]){
    const aa=2n*j-1n,cc=2n*j;
    const Q=Y-(aa+cc)*X+aa*cc*D;
    const F=4n*Q-sign*(4n*X-2n*(aa+cc)*D)-D;
    const residual=abs(2n*F-M*D);
    if(residual>M*(D+8n*e))throw Error("initial");
    initial++;
    if(j===i){if(residual!==M*(D+8n*e)||residual<=M*(D+4n*e))throw Error("sharp initial");below++;}
   }
   const Q=Y-(a+c)*X+a*c*D;
   if(variant===1){
    if(abs(8n*Q)!==D+8n*e||abs(8n*Q)<=D+4n*e)throw Error("query 1");query++;below++;
   }else for(let sign of [-1n,1n]){
    const residual=abs(2n*(D+sign*8n*Q)-L*D);
    if(residual>L*(D+8n*e))throw Error("query 2");
    if(sign===-1n){if(residual!==L*(D+8n*e)||residual<=L*(D+4n*e))throw Error("sharp query 2");below++;}
    query++;
   }
  }
 }
}
console.log(JSON.stringify({Tmax:64,points,initial,query,below,mismatch:0},null,2));
