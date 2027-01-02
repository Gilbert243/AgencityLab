// Campagne 17, axe F : exécutable node controles-axe-f.js
const mat=(a,c,d)=>[[a,c],[c,d]];
const add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j]));
const sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j]));
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0)));
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0];
const adj=A=>[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]];
const mul=(x,A)=>A.map(r=>r.map(y=>x*y));
const vec=A=>[A[0][0],A[0][1],A[1][1]];
const d3=([a,c,d])=>a[0]*(c[1]*d[2]-c[2]*d[1])-a[1]*(c[0]*d[2]-c[2]*d[0])+a[2]*(c[0]*d[1]-c[1]*d[0]);
const sign=Math.sign;
const zero=A=>A.flat().every(x=>x===0);
const eq=(A,B)=>zero(sub(A,B));
const assert=(x,msg)=>{if(!x)throw Error(msg)};
function calc(M,T,E){
 const G=add(add(M,T),E), dt=det(G), dg=d3([vec(M),vec(T),vec(E)]);
 if(dt<=0||G[0][0]<=0)return null;
 const X=mm(adj(G),M),Y=mm(adj(G),T),Z=mm(adj(G),E);
 const K=sub(mm(X,Y),mm(Y,X)), L=mm(G,K);
 assert(eq(K,sub(mm(Y,Z),mm(Z,Y))),"cyclic 1");assert(eq(K,sub(mm(Z,X),mm(X,Z))),"cyclic 2");
 assert(L[0][0]===0&&L[1][1]===0&&L[0][1]===-L[1][0],"skew");
 assert(L[0][1]===dg*dt,"orientation identity");
 assert(zero(K)===(dg===0),"noncommuting equivalence");
 return {G,dt,dg,K,L};
}
const fs=[];
for(let a=0;a<=2;a++)for(let d=0;d<=2;d++)for(let c=-2;c<=2;c++)if(a*d>=c*c)fs.push(mat(a,c,d));
let total=0,ordinary=0,commuting=0,scaled=0,transformed=0;
const changes=[[[2,1],[1,1]],[[1,2],[0,1]],[[-1,1],[0,1]],[[0,1],[1,0]]];
for(const M of fs)for(const T of fs)for(const E of fs){
 const q=calc(M,T,E); if(!q)continue; total++; if(q.dg===0)commuting++;else ordinary++;
 const r=calc(mul(2,M),mul(3,T),mul(5,E));assert(r&&sign(r.dg)===sign(q.dg),"positive scales");scaled++;
 for(const A of changes){
  const pull=P=>mm(mm(tr(A),P),A);const v=calc(pull(M),pull(T),pull(E));
  assert(v&&sign(v.dg)===sign(q.dg)*sign(det(A)),"change orientation");transformed++;
 }
}
// explicit 2D SPD triple G = 16 I, integer scale
const M=mat(8,0,2), sample=[];
for (const t of [-1,0,1]){const T=mat(2,t,4), E=mat(6,-t,10);const q=calc(M,T,E);sample.push({t,detForms:q.dg,commutatorNumerator:q.K,sign:sign(q.dg)});}
const z=Math.exp(-1), A=1-z,A0=1-2*A+(1-z*z)/2;
const w11=A0+A*A*(1-z*z)/2,w12=A*A*A/2,w22=A0;
const energy=(r,s)=>w11*r*r+2*w12*r*s+w22*s*s;
const q=e=>e*e;
let checked=0,maxerr=0;
for(const r of [-2,-1,0,1,2])for(const s of [-2,-1,0,1,2]){
 let integ=0,N=10000;
 for(let k=0;k<N;k++){let t=(k+.5)/N,x=r*(1-Math.exp(-t)), y=r*A*Math.exp(-t)+s*(1-Math.exp(-t));integ+=(q(x)+q(y))/N;}
 const err=Math.abs(integ-energy(r,s));maxerr=Math.max(maxerr,err);assert(err<1e-7,"history integral");assert(energy(r,s)===energy(-r,-s),"even history");checked++;
}
const a=1,c=-z,terminal=A*(z*a+c);
assert(Math.abs(terminal)<1e-14&&energy(a,c)>0,"endpoint-null");
const results={integerTriples:total,commuting,noncommuting:ordinary,positiveScalingChecks:scaled,congruenceChecks:transformed,singularCrossing:sample,history:{z,w11,w12,w22,determinant:w11*w22-w12*w12,terminalNull:{first:a,second:c,terminal,historyIntegral:energy(a,c)},resetComparison:{historyIntegral:energy(1,1),separateFromRest:2*A0},numericalCases:checked,maxMidpointError:maxerr}};
console.log(JSON.stringify(results,null,2));