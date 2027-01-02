// Campagne 23 — contre-expertise. node verification.js
// Calcul entier exact (valeurs << Number.MAX_SAFE_INTEGER).
const assert=(x,m)=>{if(!x)throw Error(m)};
const eq=(a,c)=>JSON.stringify(a)===JSON.stringify(c);
const neg=A=>A.map(r=>r.map(x=>-x));
const sub=(A,C)=>A.map((r,i)=>r.map((x,j)=>x-C[i][j]));
const trans=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const mul=(A,C)=>A.map(r=>C[0].map((_,j)=>r.reduce((s,x,k)=>s+x*C[k][j],0)));
const vec=(A,x)=>A.map(r=>r.reduce((s,v,j)=>s+v*x[j],0));
const dot=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0);
const comm=(A,C)=>sub(mul(A,C),mul(C,A));
const con=(R,A)=>mul(mul(R,A),trans(R));
const trace=A=>A.reduce((s,r,i)=>s+r[i],0);
const det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0];
const I=[[1,0],[0,1]],I8=[[8,0],[0,8]],J=[[0,-1],[1,0]];
const P1=[[2,0],[0,4]],P2=[[4,0],[0,6]],Q=[[4,1],[1,4]]; // all divided by 8
const K=comm(P1,Q); // divided by 64
assert(eq(K,[[0,-2],[2,0]]),"K1");
assert(eq(comm(P2,Q),K),"K2");
for(const A of [P1,P2,Q]){
  const B=sub(I8,A);
  assert(eq(A,trans(A))&&A[0][0]>0&&det(A)>0&&B[0][0]>0&&det(B)>0,"strict positive contraction");
}
assert(!eq(trace(P1),trace(P2)),"distinct spectra");
const x0=[1,0],states=()=>[vec(P1,x0),vec(Q,x0),x0.map(x=>8*x)];
assert(!states().some(x=>eq(x,vec(P2,x0))),"capacity difference");
const h=(J,x,y)=>[dot(x,y),dot(vec(J,x),y)];
let ys=[];for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)ys.push([x,y]);
const Rlist=[];for(let s of [-1,1])for(let t of [-1,1])Rlist.push([[s,0],[0,t]],[[0,s],[t,0]]);
let checks=0,orderChecks=0,diagChecks=0;
for(let R of Rlist){
 const Kp=comm(con(R,P1),con(R,Q)),Jp=con(R,J);
 assert(eq(Kp,Jp.map(r=>r.map(x=>2*x))),"transport K");
 assert(eq(mul(Jp,Jp),neg(I)),"complex");
 for(let x of ys)for(let y of ys){
   assert(eq(h(Jp,vec(R,x),vec(R,y)),h(J,x,y)),"mirror covariance");
   const [hr,hi]=h(J,x,y);
   assert(eq(h(neg(J),x,y),[hr,-hi]),"order reversal");
   checks++;orderChecks++;
 }
}
for(let x of ys){assert(h(J,x,x)[1]===0,"self phase");diagChecks++;}
let commuting=0,complexCommuting=0,tested=0;
for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)for(let e=-2;e<=2;e++){
 const L=[[a,c],[d,e]];tested++;
 if(Rlist.every(R=>eq(mul(L,R),mul(R,L)))){
  commuting++;
  assert(c===0&&d===0&&a===e,"only scalars");
  if(eq(mul(L,L),neg(I)))complexCommuting++;
 }
}
assert(complexCommuting===0,"no integer invariant J");
const sameK={K_numerator:K,K_denominator:64,P1_output_numerator:vec(P1,x0),P2_output_numerator:vec(P2,x0),Q_output_numerator:vec(Q,x0),output_denominator:8,storage_ratio_P1:"1/16",storage_ratio_P2:"1/4"};
const zeroK=comm(P1,I8);assert(eq(zeroK,[[0,0],[0,0]])&&dot(vec(P1,x0),vec(P1,x0))<64,"nontrivial passive transform K=0");
console.log(JSON.stringify({sameK,mirror_checks:checks,order_checks:orderChecks,self_real_checks:diagChecks,isotropic_integer_matrices_tested:tested,isotropic_commuting:commuting,isotropic_complex_commuting:complexCommuting,zeroK_active:true},null,2));
