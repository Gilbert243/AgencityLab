// Integer-grid critical tolerance check. Exact rational comparison.
const abs=z=>z<0n?-z:z;let witness=0,queries=0,opposite=0;
for(let T=1n;T<=64n;T++){
 const N=2n*T,M=40n*N*N+4n*N+4n,L=64n*N*N+16n;
 if(6n>=7n*M||2n*M<=L||2n*M+6n*L>=16n*M)throw Error("integer query may allow nonzero Q");
 for(let i=1n;i<=T;i++){
  const a=2n*i-1n,c=2n*i,x=a,y=a*a;
  for(let j=1n;j<=T;j++)for(let sign of [-1n,1n]){
   const aa=2n*j-1n,cc=2n*j,Q=y-(aa+cc)*x+aa*cc,F=4n*Q-sign*(4n*x-2n*(aa+cc))-1n;
   if(abs(2n*F-M)>M+6n)throw Error("witness");
   witness++;
   if(i===j&&sign===-1n){if(F!==-3n||abs(2n*F-M)!==M+6n)throw Error("threshold");opposite++;}
  }
  const Q=y-(a+c)*x+a*c;
  if(Q!==0n||abs(8n*Q)>1n)throw Error("query");queries++;
  for(let sign of [-1n,1n]){if(abs(2n*(1n+sign*8n*Q)-L)>L)throw Error("query2");queries++;}
 }
}
console.log(JSON.stringify({Tmax:64,witness,queries,opposite,mismatch:0},null,2));
