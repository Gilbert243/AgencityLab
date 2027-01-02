// Qualification exacte des symétries dans un plan mécanistique orthonormal.
// Exécuter: node verification-quotient.mjs
const I=[[1,0],[0,1]], J=[[0,-1],[1,0]];
const mm=(a,c)=>a.map(r=>c[0].map((_,k)=>r.reduce((s,v,i)=>s+v*c[i][k],0)));
const tr=a=>a[0].map((_,i)=>a.map(r=>r[i]));
const mv=(a,x)=>a.map(r=>r.reduce((s,v,i)=>s+v*x[i],0));
const neg=a=>a.map(r=>r.map(x=>-x));
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
const h=(j,x,y)=>[dot(x,y),dot(mv(j,x),y)];
const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const assert=(x,why)=>{if(!x)throw Error(why)};
const vectors=[];for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)vectors.push([x,y]);
const transforms=[];for(const s of [-1,1])for(const t of [-1,1]){transforms.push([[s,0],[0,t]],[[0,s],[t,0]]);}
let transport=0, conjugations=0, nonreal=0, diag=0, bound=0, fixedUnderReversal=0;
for(const x of vectors){
  assert(h(J,x,x)[1]===0,"diagonale hermitienne");diag++;
  for(const y of vectors){
    const z=h(J,x,y);
    const w=h(neg(J),x,y);
    assert(w[0]===z[0] && w[1]===-z[1],"échange d'orientation conditionnel");conjugations++;
    if(z[1]!==0)nonreal++;
    if(eq(z,w)){assert(z[1]===0,"descente par quotient");fixedUnderReversal++;}
    assert(z[0]**2+z[1]**2===dot(x,x)*dot(y,y),"identité du plan");bound++;
    for(const T of transforms){
      assert(eq(mm(tr(T),T),I),"isométrie");
      const J2=mm(mm(T,J),tr(T));
      assert(eq(z,h(J2,mv(T,x),mv(T,y))),"transport des témoins et orientation");
      transport++;
    }
  }
}
const example=h(J,[1,1],[3,4]);
const reflected=h(mm(mm([[-1,0],[0,1]],J),[[-1,0],[0,1]]),[-1,1],[-3,4]);
assert(eq(example,reflected),"miroir");
console.log(JSON.stringify({vectors:vectors.length,isometries:transforms.length,transport,conjugations,nonreal,diag,bound,fixedUnderReversal,example,reflected,orderReversed:h(neg(J),[1,1],[3,4])},null,2));
