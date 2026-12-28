import {readFileSync} from 'node:fs';
// Independent exact-arithmetic verification of interference order.
// Node.js >=18, no dependencies. Conductance unit chosen as S, all shunts 1.
function det(A){A=A.map(r=>r.map(BigInt));let n=A.length,sgn=1n,den=1n;
 for(let k=0;k<n-1;k++){let p=k;while(p<n&&A[p][k]===0n)p++;if(p===n)return 0n;if(p!==k){[A[p],A[k]]=[A[k],A[p]];sgn=-sgn;}
 let v=A[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++){let z=A[i][j]*v-A[i][k]*A[k][j];if(z%den)throw Error('nonexact');A[i][j]=z/den;}A[i][k]=0n;}den=v;}
 return sgn*A[n-1][n-1];}

let rows=[];for(let h=1;h<=20;h++){
 const n=h+2,R=n+1;
 function response(k){let H=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?R-1:-1));for(let i=0;i<k;i++){H[i][i]++;H[i+1][i+1]++;H[i][i+1]--;H[i+1][i]--;}let f=Array.from({length:n},(_,i)=>i===0?1:i===n-1?-1:0);return {den:det(H),num:-det([...H.map((r,i)=>[...r,f[i]]),[...f,0]])};}
 const a=response(h-1),c=response(h),u=a.num*c.den-c.num*a.den,v=a.den*c.den;
 const candidate=JSON.parse(readFileSync(new URL('./dark-bound.json',import.meta.url),'utf8'))[h-1]; if(u*BigInt(candidate.deltaDen)!==v)throw Error('exact response mismatch');rows.push({h,matched:true});
}
console.log(JSON.stringify({checks:rows.length,mismatch:0},null,2));
