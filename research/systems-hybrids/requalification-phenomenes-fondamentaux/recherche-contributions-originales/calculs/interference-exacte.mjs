// Independent exact-arithmetic verification of interference order.
// Node.js >=18, no dependencies. Conductance unit chosen as S, all shunts 1.
function det(A){A=A.map(r=>r.map(BigInt));let n=A.length,sgn=1n,den=1n;
 for(let k=0;k<n-1;k++){let p=k;while(p<n&&A[p][k]===0n)p++;if(p===n)return 0n;if(p!==k){[A[p],A[k]]=[A[k],A[p]];sgn=-sgn;}
 let v=A[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++){let z=A[i][j]*v-A[i][k]*A[k][j];if(z%den)throw Error('nonexact');A[i][j]=z/den;}A[i][k]=0n;}den=v;}
 return sgn*A[n-1][n-1];}
function chk(h,x){
 const n=h+2,R=n+1;
 let H=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?R-1:-1));
 for(let i=0;i<h;i++){H[i][i]+=x[i];H[i+1][i+1]+=x[i];H[i][i+1]-=x[i];H[i+1][i]-=x[i];}
 let f=Array.from({length:n},(_,i)=>i===0?1:i===n-1?-1:0),q=Array.from({length:n},(_,i)=>i===h?1:i===n-1?-1:0);
 let d=det(H),num=-det([...H.map((r,i)=>[...r,f[i]]),[...q,0]]);
 let T=Array.from({length:h},(_,i)=>Array.from({length:h},(_,j)=>(i===j?R:0)+(i===j?2:Math.abs(i-j)===1?-1:0)*x[j]));
 let z=det(T),prod=x.reduce((s,g)=>s*BigInt(g),1n),deltaNum=BigInt(R)*num-d;
 if(deltaNum*z!==d*prod)throw Error('formula');
 if((deltaNum===0n)!==x.some(v=>v===0))throw Error('support');
 return {zero:deltaNum===0n,num:deltaNum.toString(),den:(BigInt(R)*d).toString()};
}
const counts=[], alphabet=[-1,0,1,2];let seed=19071;
const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
for(let h=1;h<=12;h++){let total=0,zero=0,nonzero=0;
 const run=x=>{const a=chk(h,x);total++;if(a.zero)zero++;else nonzero++;};
 if(h<=6){for(let j=0;j<4**h;j++){let a=j;run(Array.from({length:h},()=>{let v=alphabet[a%4];a=Math.floor(a/4);return v}));}}
 else{for(let j=0;j<150;j++){run(Array.from({length:h},()=>alphabet[(rng()>>>16)%4]));}run(Array(h).fill(1));}
 counts.push({h,total,zero,nonzero});
}
console.log(JSON.stringify({counts,total:counts.reduce((s,r)=>s+r.total,0),zero:counts.reduce((s,r)=>s+r.zero,0),nonzero:counts.reduce((s,r)=>s+r.nonzero,0),mismatch:0},null,2));
