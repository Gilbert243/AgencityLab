// Exact grid check for 2-dimensional promised-feasible continual slabs.
// N=2T; normalized theta=(x/N,y/N²); F=4Q-sign(4x-2(a+c))-1.
// M large enough on box, slab |2F/M-1|<=1 encoded as |2F-M|<=M.
// Added bounded-coefficient version: two slabs for the query 1 +/- 8Q >=0.
let histories=0,suffixes=0,witnessChecks=0,grid=0,individual=0,terminal=0,boundedQuery=0;
for(let T=1;T<=8;T++){
 const N=2*T,M=40*N*N+4*N+4,L=64*N*N+16;
 for(let s=0;s<(1<<T);s++){
 histories++;
 const F=(x,y,j)=>{let a=2*j-1,c=2*j,Q=y-(a+c)*x+a*c,sign=((s>>(j-1))&1)?-1:1;return 4*Q-sign*(4*x-2*(a+c))-1};
 const feasible=(x,y)=>{for(let j=1;j<=T;j++)if(F(x,y,j)<0)return false;return true};
 for(let x=1;x<=N;x++)for(let y=1;y<=N*N;y++){grid++;for(let j=1;j<=T;j++){individual++;let z=F(x,y,j);if((z>=0)!==(Math.abs(2*z-M)<=M))throw Error('slab mismatch');}}
 for(let i=1;i<=T;i++){
   suffixes++;const a=2*i-1,c=2*i,bit=(s>>(i-1))&1;let hits=0;
   for(const k of [a,c]){witnessChecks++;if(feasible(k,k*k)!==(k===a+bit))throw Error('pair');}
   for(let x=1;x<=N;x++)for(let y=1;y<=N*N;y++){
     let Q=y-(a+c)*x+a*c;
     let q1=1+8*Q,q2=1-8*Q, query= Math.abs(2*q1-L)<=L&&Math.abs(2*q2-L)<=L;
     boundedQuery++;if(query!==(Math.abs(8*Q)<=1))throw Error('query mismatch');
     if(query&&feasible(x,y)){hits++;terminal++;if(Number(2*x>a+c)!==bit)throw Error('decoder');}
   }
   if(hits===0)throw Error('infeasible');
 }
 }
}
console.log(JSON.stringify({histories,suffixes,witnessChecks,grid,individual,boundedQuery,terminal,mismatch:0},null,2));
