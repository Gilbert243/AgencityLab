// Node.js no dependencies; linear-current motor, thermal dynamics, 4 one-second pulses.
const N=4,T=4;
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),mv=(A,x)=>A.map(r=>dot(r,x)),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mul=(A,B)=>A.map(r=>tr(B).map(c=>dot(r,c)));
function solve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(M[i][k])>Math.abs(M[p][k]))p=i;[M[p],M[k]]=[M[k],M[p]];let d=M[k][k];if(Math.abs(d)<1e-13)throw Error("singular");M[k]=M[k].map(x=>x/d);for(let i=0;i<n;i++)if(i!==k){let c=M[i][k];M[i]=M[i].map((v,j)=>v-c*M[k][j]);}}return M.map(r=>r[n]);}
const inverse=A=>tr(A.map((_,i)=>solve(A,A.map((_,j)=>+(i===j)))));
const basis=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const f=(x,r)=>{let [q,v,i,U]=x;return [v,i-v,r-i,i*i+v*v-U,(r+v)*i-U]};
function step(x,r,h){const add=(a,b,t)=>a.map((z,j)=>z+t*b[j]);let a=f(x,r),b=f(add(x,a,h/2),r),c=f(add(x,b,h/2),r),d=f(add(x,c,h),r);return x.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)}
function run(a,h){let x=[0,0,0,0,0],peak=0,peakI=0,peakVoltage=0;for(let r of a)for(let n=0;n<Math.round(1/h);n++){peakVoltage=Math.max(peakVoltage,Math.abs(r+x[1]));x=step(x,r,h);peak=Math.max(peak,x[3]);peakI=Math.max(peakI,Math.abs(x[2]));peakVoltage=Math.max(peakVoltage,Math.abs(r+x[1]))}return {x,peak,peakI,peakVoltage,balance:x[1]**2/2+x[2]**2/2+x[3]-x[4]}}
const response=t=>t<=0?[0,0,0]:[t-2+(t+2)*Math.exp(-t),1-(1+t)*Math.exp(-t),1-Math.exp(-t)];
const A=tr(basis(N).map((_,j)=>response(T-j).map((v,k)=>v-response(T-j-1)[k])));
function geometry(h){let es=basis(N),d=es.map(e=>run(e,h).x[3]),Q=es.map((e,i)=>es.map((_,j)=>i===j?d[i]:(run(e.map((v,k)=>v+es[j][k]),h).x[3]-d[i]-d[j])/2));
let AQ=mul(A,inverse(Q)),G=mul(AQ,tr(A)),K=inverse(G),map=mul(mul(inverse(Q),tr(A)),K),res=[];for(let target of [[1,0,0],[0,1,0],[0,0,1],[1,.3,.2]]){
 const free=mv(map,target),restricted=[...solve(A.map(r=>r.slice(0,3)),target),0],Uf=dot(free,mv(Q,free)),Ur=dot(restricted,mv(Q,restricted)),xF=run(free,h),xR=run(restricted,h);let limit=(Uf+Ur)/2;res.push({target,free,restricted,Uf,Ur,ratio:Ur/Uf,limit,freeRun:xF,restrictedRun:xR,freeFeasible:Uf<=limit,restrictedFeasible:Ur<=limit,certificationError:Math.max(Math.abs(Uf-dot(target,mv(K,target))),Math.abs(Uf-xF.x[3]),Math.abs(Ur-xR.x[3])),terminalError:Math.max(...target.flatMap((v,j)=>[Math.abs(xF.x[j]-v),Math.abs(xR.x[j]-v)]))});}
let Ab=A.map(r=>r.slice(0,3)),QB=Q.slice(0,3).map(r=>r.slice(0,3)),KB=mul(tr(inverse(Ab)),mul(QB,inverse(Ab)));let diff=KB.map((r,i)=>r.map((x,j)=>x-K[i][j]));
let n=[1,-(1+2*Math.exp(-1)),2*Math.exp(-1)+Math.exp(-2),-Math.exp(-2)];
let orth=dot(n,mv(Q,res[0].free));
const a=res[0].free, c=0.7,shift=a.map((v,i)=>v+c*n[i]),identity=dot(shift,mv(Q,shift))-dot(a,mv(Q,a))-c*c*dot(n,mv(Q,n));
if(Math.max(...mv(A,n).map(Math.abs))>1e-11||Math.abs(orth)>1e-10||Math.abs(identity)>1e-10||res.some(x=>x.terminalError>1e-6||x.certificationError>1e-9))throw Error("validation failed");
return {h,A,Q,K,KB,diff,n,nullCost:dot(n,mv(Q,n)),orth,identity,res};
}
const results=[.02,.01,.005].map(geometry);const det=A=>{let n=A.length,M=A.map(r=>r.slice()),d=1;for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(M[i][j])>Math.abs(M[k][j]))k=i;if(k!==j){[M[j],M[k]]=[M[k],M[j]];d=-d}let p=M[j][j];d*=p;for(let i=j+1;i<n;i++){let f=M[i][j]/p;for(let l=j+1;l<n;l++)M[i][l]-=f*M[j][l]}}return d};
for(let r of results){let freeMap=mul(mul(inverse(r.Q),tr(r.A)),r.K),ell=freeMap[3],c=r.nullCost/r.n[3]**2;
 let error=Math.max(...r.diff.flatMap((row,i)=>row.map((v,j)=>Math.abs(v-c*ell[i]*ell[j]))));
 let ratio=Math.sqrt(det(r.KB)/det(r.K));r.rankOne={ell,c,error,volumeRatioFreeOverRestricted:ratio,detK:det(r.K),detKB:det(r.KB)};if(error>1e-8)throw Error("rank one");
}
console.log(JSON.stringify(results,null,2));