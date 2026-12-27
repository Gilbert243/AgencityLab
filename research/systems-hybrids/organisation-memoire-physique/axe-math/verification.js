'use strict';
// Node.js >=18; no dependencies. Numerical verification, not a physical experiment.
// Model and notation documented in README.md. s=alpha^2.
function f(t){return t/(1+t)}
function z(L,s){let out=0;for(let j=0;j<L;j++)out+=s**j;return out}
function marginal(L,s,h){let d=0;for(let j=0;j<L;j++)d+=s**j/(1+h*s**j)**2;return d/z(L,s)}
function hAt(L,s,mu,Q){let lo=0,hi=Math.max(1,Q);while(marginal(L,s,hi)>mu)hi*=2;for(let i=0;i<72;i++){let mid=(lo+hi)/2;if(marginal(L,s,mid)>mu)lo=mid;else hi=mid}return (lo+hi)/2}
function opt(n,m,s,Q){m=Math.min(n,m);const L=Array.from({length:m},(_,i)=>Math.floor((n-1-i)/m)+1);
 if(Q===0)return{C:0,L,h:L.map(()=>0),spectrum:Array(n).fill(0)};
 if(s===0)return{C:m*f(Q/m),L,h:L.map(()=>Q/m),spectrum:[...Array(m).fill(Q/m),...Array(n-m).fill(0)]};
 let lo=0,hi=1,h;for(let k=0;k<74;k++){let mu=(lo+hi)/2;h=L.map(v=>hAt(v,s,mu,Q));let total=h.reduce((sum,v,i)=>sum+v*z(L[i],s),0);if(total>Q)lo=mu;else hi=mu}
 h=L.map(v=>hAt(v,s,(lo+hi)/2,Q));let r=Q/h.reduce((sum,v,i)=>sum+v*z(L[i],s),0);h=h.map(x=>x*r);
 const spectrum=h.flatMap((v,i)=>Array.from({length:L[i]},(_,j)=>v*s**j)).sort((a,c)=>c-a);
 return {C:spectrum.reduce((a,v)=>a+f(v),0),L,h,spectrum}}
function assert(cond,msg){if(!cond)throw Error(JSON.stringify(msg))}
let grid=0, feasibleChecks=0, random=0, constructions=0, reciprocal=0;
let worst=0; const eps=1e-8;
for(let n=1;n<=7;n++)for(let m=1;m<=n;m++)for(let s of [0,.25,.5,.75,1-1e-3])for(let T of [0,3,8,14,22]){
 const Q=T/4, expected=opt(n,m,s,Q);
 function rec(v,left,max){if(v.length===n){if(left)return;grid++;if(v.some((x,i)=>i>=m&&x>s*v[i-m]+1e-10))return;let C=v.reduce((a,x)=>a+f(x/4),0);assert(C<=expected.C+eps,{kind:'partition',n,m,s,T,v,C,expected});worst=Math.max(worst,C-expected.C);feasibleChecks++;return}
 for(let k=Math.min(max,left);k>=0;k--){if(left-k>k*(n-v.length-1))continue;rec(v.concat(k),left-k,k)}}
 rec([],T,T)
}
function mat(n,m=n){return Array.from({length:n},()=>Array(m).fill(0))}
function tr(A){return A.reduce((v,r,i)=>v+r[i],0)}
function add(A,B){return A.map((r,i)=>r.map((v,j)=>v+B[i][j]))}
function scale(A,c){return A.map(r=>r.map(v=>v*c))}
function transpose(A){return A[0].map((_,j)=>A.map(r=>r[j]))}
function mul(A,B){return A.map(r=>B[0].map((_,j)=>r.reduce((s,v,i)=>s+v*B[i][j],0)))}
function eye(n){let M=mat(n);for(let i=0;i<n;i++)M[i][i]=1;return M}
function inv(A){let n=A.length,M=A.map((r,i)=>r.concat(eye(n)[i]));for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(M[j][i])>Math.abs(M[k][i]))k=j;[M[i],M[k]]=[M[k],M[i]];let d=M[i][i];assert(Math.abs(d)>1e-14,'singular');M[i]=M[i].map(v=>v/d);for(let j=0;j<n;j++)if(j!==i){let z=M[j][i];M[j]=M[j].map((v,k)=>v-z*M[i][k])}}return M.map(r=>r.slice(n))}
function gram(A,G,H=150){let P=G,S=mat(A.length);for(let i=0;i<H;i++){S=add(S,mul(P,transpose(P)));P=mul(A,P)}return S}
function capacity(S,Sh=S){return tr(mul(inv(add(eye(S.length),S)),Sh))}
let seed=0x5e3edead;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
function randMat(n,m){return Array.from({length:n},()=>Array.from({length:m},()=>2*rnd()-1))}
function frob(A){return Math.sqrt(A.flat().reduce((a,v)=>a+v*v,0))}
const examples=[];
for(let n=1;n<=8;n++)for(let m=1;m<=n;m++)for(let s of [.01,.25,.5,.81])for(let Q of [.125,1,8]){
 let E=opt(n,m,s,Q),u=Math.sqrt(s);
 // Infinite-horizon construction: one independent input per balanced cyclic chain.
 let A=mat(n),G=mat(n,m),offset=0;for(let i=0;i<m;i++){let L=E.L[i];for(let j=0;j<L;j++)A[offset+(j+1)%L][offset+j]=u;G[offset][i]=Math.sqrt(E.h[i]*(1-s**L));offset+=L}
 let S=gram(A,G);assert(Math.abs(tr(S)-Q)<eps,{kind:'cyclic tr',n,m,s,Q});assert(Math.abs(capacity(S)-E.C)<eps,{kind:'cyclic capacity',n,m,s,Q});
 assert(Math.abs(tr(mul(G,transpose(G)))-(1-s)*Q)<eps,{kind:'write',n,m,s,Q});constructions++;
 // Every finite-H optimum (storage bound only).
 for(let H of [1,2,3,8]){
  let d=Math.min(n,m*H),F=opt(d,m,s,Q);A=mat(n);G=mat(n,m);offset=0;
  for(let i=0;i<m;i++){let L=F.L[i];for(let j=0;j<L-1;j++)A[offset+j+1][offset+j]=u;G[offset][i]=Math.sqrt(F.h[i]);offset+=L}
  S=gram(A,G);let Sh=gram(A,G,H);
  assert(Math.abs(tr(S)-Q)<eps&&Math.abs(capacity(S,Sh)-F.C)<eps,{kind:'finite shift',n,m,s,Q,H,got:capacity(S,Sh),F});constructions++
 }
 // General feasible examples: A normalized by its Frobenius norm, rank-m injection.
 for(let k=0;k<4;k++){
  A=randMat(n,n);A=scale(A,u/frob(A));G=randMat(n,m);S=gram(A,G);G=scale(G,Math.sqrt(Q/tr(S)));S=gram(A,G);
  let C=capacity(S);assert(C<=E.C+eps,{kind:'random∞',n,m,s,Q,C,E});assert(tr(mul(G,transpose(G)))>=(1-s)*Q-eps,'write lower bound');
  random++;
  for(let H of [1,2,3,8]){let Ch=capacity(S,gram(A,G,H)),F=opt(Math.min(n,m*H),m,s,Q);assert(Ch<=F.C+eps,{kind:'randomH',n,m,s,Q,H,Ch,F});random++}
 }
}
for(let Q of [.25,1,3,8])for(let u of [.2,.5,.9])for(let l of [0.01,u/2]){
 if(l>=u)continue;let s=u*u,detmax=Q*Q/4*((u-l)/(1-u*l))**2,Rmax=(Q+2*detmax)/(1+Q+detmax),E=opt(2,1,s,Q).C;
 assert(Rmax<E,'reciprocal gap');
 for(let j=0;j<=12;j++)for(let k=0;k<=12;k++)for(let p=0;p<=12;p++){
 let a=l+(u-l)*j/12,c=l+(u-l)*k/12,diag1=Q*p/12,diag2=Q-diag1;
 let g1=Math.sqrt(diag1*(1-a*a)),g2=Math.sqrt(diag2*(1-c*c));let S=[[diag1,g1*g2/(1-a*c)],[g1*g2/(1-a*c),diag2]];
 assert(capacity(S)<=Rmax+eps,{kind:'reciprocal',Q,u,l,j,k,p});reciprocal++;
 }
 let S=[[Q/2,Q/2*Math.sqrt((1-l*l)*(1-u*u))/(1-l*u)],[Q/2*Math.sqrt((1-l*l)*(1-u*u))/(1-l*u),Q/2]];
 assert(Math.abs(capacity(S)-Rmax)<eps,'reciprocal attaining');
}
for(let [n,m,s,Q] of [[8,1,.5,8],[8,2,.5,8],[8,4,.5,8],[8,8,.5,8],[5,2,.5,5],[2,1,.25,2]]){
 let E=opt(n,m,s,Q);examples.push({n,m,s,Q,capacity:E.C,Jensen:n*f(Q/n),heads:E.h,spectrum:E.spectrum})
}
let output={seed:'0x5e3edead',grid,feasibleChecks,random,constructions,reciprocal,worst,examples};console.log(JSON.stringify(output,null,2));
