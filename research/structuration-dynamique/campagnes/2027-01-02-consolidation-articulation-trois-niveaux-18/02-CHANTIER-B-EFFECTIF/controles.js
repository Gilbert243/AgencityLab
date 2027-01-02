// Node >=18. Aucun paquet. Contrôles exhaustifs de petits modèles finis, pas mesures.
const out={};
const universe=[0,1,2,3]; // bit 1 = p de M, bit 0 = p de T...
const set=(mask,n)=>Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i));
const pair=(a,c)=>2*a+c;
let triples=0,pairwiseNonempty=0,globalEmpty=0;
for(let mt=1;mt<16;mt++)for(let me=1;me<16;me++)for(let te=1;te<16;te++){
  triples++;
  // supports des projections marginales : chaque valeur existe dans chaque raccord adjacent
  let relation=[set(mt,4),set(me,4),set(te,4)];
  const left=r=>new Set(r.map(x=>x>>1));
  const right=r=>new Set(r.map(x=>x&1));
  const equal=(x,y)=>x.size===y.size&&[...x].every(v=>y.has(v));
  if(!equal(left(relation[0]),left(relation[1]))||!equal(right(relation[0]),left(relation[2]))||!equal(right(relation[1]),right(relation[2])))continue;
  pairwiseNonempty++;
  let W=[];
  for(let m=0;m<2;m++)for(let t=0;t<2;t++)for(let e=0;e<2;e++)
    if(relation[0].includes(pair(m,t))&&relation[1].includes(pair(m,e))&&relation[2].includes(pair(t,e)))W.push([m,t,e]);
  if(!W.length)globalEmpty++;
}
out.compatibilite={triples,pairwiseNonempty,globalEmpty};
let all=0,proper=0,criterion=0;
for(let a=1;a<16;a++)for(let c=1;c<16;c++){
 const A=set(a,4),C=set(c,4); // (observable,port), port bit faible
 const ObsA=[...new Set(A.map(x=>x>>1))],ObsC=[...new Set(C.map(x=>x>>1))];
 let projected=new Set();
 for(let x of A)for(let y of C)if((x&1)===(y&1))projected.add(pair(x>>1,y>>1));
 const candidate=ObsA.flatMap(x=>ObsC.map(y=>pair(x,y)));
 const exact=candidate.every(z=>projected.has(z));
 const compatible=ObsA.every(x=>ObsC.every(y=>[0,1].some(p=>A.includes(pair(x,p))&&C.includes(pair(y,p)))));
 if(exact!==compatible)throw Error('critère témoin');
 all++; if(!exact)proper++; if(exact===compatible)criterion++;
}
out.projection={all,proper,criterion};
let matrices=0,closed=0;
for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)for(let e=-2;e<=2;e++){
 // P=(1,0); tester la covariance des fibres pour états bornés
 let ok=true;
 for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++)if(a*x+c*y!==a*x+c*z)ok=false;
 if(ok!==(c===0))throw Error('fermeture');
 matrices++; if(ok)closed++;
}
out.fermeture={matrices,closed};
console.log(JSON.stringify(out,null,2));
