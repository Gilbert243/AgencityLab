// node, standalone. Two piecewise-constant current commands, each 1 s.
// The physical model is the same as campaigns 14–15; no measured data.
function step(x,r,h){const f=([q,v,i,U])=>[v,i-v,r-i,i*i+v*v-U,(r+v)*i-U];const add=(a,b,c)=>a.map((v,j)=>v+c*b[j]);let a=f(x),b=f(add(x,a,h/2)),c=f(add(x,b,h/2)),d=f(add(x,c,h));return x.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)}
function run(a,h){let x=[0,0,0,0,0];for(let r of a)for(let j=0;j<Math.round(1/h);j++)x=step(x,r,h);return x}
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);const mv=(A,x)=>A.map(r=>dot(r,x));
const outer=(v,c=1)=>v.map(x=>v.map(y=>c*x*y));
const add=(...M)=>M[0].map((r,i)=>r.map((_,j)=>M.reduce((s,A)=>s+A[i][j],0)));
const det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0];
const inv=A=>[[A[1][1]/det(A),-A[0][1]/det(A)],[-A[1][0]/det(A),A[0][0]/det(A)]];
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0)));
const tr=A=>A[0][0]+A[1][1];const diff=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j]));
const eig=A=>{let t=tr(A),d=det(A),s=Math.sqrt(Math.max(0,t*t-4*d));return [(t-s)/2,(t+s)/2]};
const norm=A=>Math.hypot(...A.flat());
const phi=U=>{let x=U/300;if(Math.abs(x)<1e-3){let sum=0;for(let n=2;n<=10;n++)sum+=(-1)**n*x**n/n;return 300*sum}return U-300*Math.log1p(x)};
const ref=[1,1];const dirs=[[1,0],[0,1],[1,1],[1,-1]];
const result=[];
for(let h of [.02,.01,.005]){
 let p=run([1,0],h),q=run([0,1],h),pq=run([1,1],h);
 let av=[p[1],q[1]],ai=[p[2],q[2]],aq=[p[0],q[0]];
 let cross=(pq[3]-p[3]-q[3])/2,Q=[[p[3],cross],[cross,q[3]]];
 const Gm=outer(av),Ge=outer(ai);
 const out=(a)=>({q:dot(aq,a),v:dot(av,a),i:dot(ai,a),U:dot(a,mv(Q,a))});
 let y0=out(ref),g=mv(Q,ref).map(x=>2*x),Gt=outer(g,300/(300+y0.U)**2);
 const total=add(Gm,Ge,Gt),P=[Gm,Gt,Ge].map(G=>mul(inv(total),G));
 const eigs=P.map(eig),comm=diff(mul(P[0],P[1]),mul(P[1],P[0]));
 const check=[[-.7,.4],[.3,.8],[1,-1],[0,0]].map(a=>{let x=run(a,h),y=out(a);return Math.max(...[y.q,y.v,y.i,y.U].map((z,j)=>Math.abs(z-x[j])))});
 const dir=[ai[1],-ai[0]]; // final current is identically zero
 const cancel=out(dir),cancelX=run(dir,h);
 const eps=[.1,.05,.025,.0125].map(e=>{let a=[e,0],y=out(a);return {e,mechanicalPower:.5*y.v**2/2,magneticPower:.5*y.i**2/2,thermalPower:phi(y.U)/2,thermalPowerOverE4:phi(y.U)/2/e**4}});
 let directionData=dirs.map(d=>{let x=[dot(d,mv(Gm,d)),dot(d,mv(Gt,d)),dot(d,mv(Ge,d))];return {d,shares:x.map(v=>v/x.reduce((a,b)=>a+b,0))}});
 const sumP=add(...P);
 const changeOfBasis=[[2,1],[1,1]],transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
 const change=G=>mul(transpose(changeOfBasis),mul(G,changeOfBasis));
 const newTotal=change(total),newEigs=[Gm,Gt,Ge].map(G=>eig(mul(inv(newTotal),change(G))));
 if(Math.max(...check)>1e-10||det(Q)<=0||det(total)<=0||norm(diff(sumP,[[1,0],[0,1]]))>1e-10||Math.abs(cancel.i)>1e-12)throw Error("model check");
 const invariant=Math.max(...eigs.flatMap((e,j)=>e.map((x,k)=>Math.abs(x-newEigs[j][k]))));
 if(invariant>1e-10||Math.abs(cancelX[2])>1e-10)throw Error("invariance/cancel");
 result.push({h,av,ai,aq,Q,ref:y0,Gm,Gt,Ge,total,eigs,comm,commNorm:norm(comm),commInvariant:det(comm),directionData,cancel,cancelDirect:cancelX,eps,checkMax:Math.max(...check),invariant});
}
console.log(JSON.stringify(result,null,2));
// Reconstruction of a rank-one symmetric tensor from the three local quadratic forms.
function solve(A,b){let M=A.map((r,j)=>[...r,b[j]]);for(let k=0;k<3;k++){let p=k;for(let j=k+1;j<3;j++)if(Math.abs(M[j][k])>Math.abs(M[p][k]))p=j;[M[k],M[p]]=[M[p],M[k]];if(Math.abs(M[k][k])<1e-15)throw Error("singular");let d=M[k][k];M[k]=M[k].map(x=>x/d);for(let j=0;j<3;j++)if(j!==k){let c=M[j][k];M[j]=M[j].map((x,i)=>x-c*M[k][i])}}return M.map(r=>r[3])}
const f=result.at(-1);
const M=[f.Gm,f.Gt,f.Ge].map(G=>[G[0][0],2*G[0][1],G[1][1]]);
let tests=0,maxError=0;for(let a=-1;a<=1;a+=.25)for(let b=-1;b<=1;b+=.25){let x=[a*a,a*b,b*b],y=mv(M,x),xx=solve(M,y);maxError=Math.max(maxError,...xx.map((v,j)=>Math.abs(v-x[j])));tests++}
const x=[1,-.5,.25],y=mv(M,x),noisy=y.slice();noisy[1]*=1.001;const noisyTensor=solve(M,noisy);
const d=M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
if(maxError>1e-9)throw Error("tensor reconstruction");
console.log(JSON.stringify({tensorReconstruction:{M,det:d,tests,maxError,trueTensor:x,noisyTensor,relativeThermalError:.001,noisyTensorError:Math.hypot(...x.map((v,j)=>v-noisyTensor[j]))}},null,2));