// Independent scope checks of the historical family; integers safe for T<=128.
let witness=0,relaxed=0,excluded=0,prefix=0,suffix=0;
for(let T=1;T<=128;T++){
 const N=2*T,M=40*N*N+4*N+4;
 for(let j=1;j<=T;j++)for(let k=1;k<=N;k++)for(let sign of [-1,1]){
  const a=2*j-1,c=2*j,Q=(k-a)*(k-c),F=4*Q-sign*(4*k-2*(a+c))-1,ex=k===(sign===1?c:a);
  if(ex){excluded++;if(F!==-3)throw Error('wrong excluded');}
  else if(F<1||F>M/2)throw Error('wrong witness');
  witness++;if(Math.abs(2*F-M)>M+6)throw Error('relax');relaxed++;
 }
 if(T<=10)for(let s=0;s<2**T;s++){
  const violations=(k,n)=>{let count=0;for(let j=1;j<=n;j++){const a=2*j-1,c=2*j,Q=(k-a)*(k-c),sign=((s>>(j-1))&1)?-1:1,F=4*Q-sign*(4*k-2*(a+c))-1;if(Math.abs(2*F-M)>M)count++;}return count;}
  for(let i=1;i<=T;i++){if(violations(1,i)>1)throw Error('prefix');prefix++;if(violations(2*i-1,T)>1)throw Error('suffix');suffix++;}
 }
}
console.log(JSON.stringify({witness,relaxed,excluded,prefix,suffix,mismatch:0},null,2));
