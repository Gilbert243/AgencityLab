// Exact exhaustive structural control: no physics or measured trajectories.
// All partitions of three contexts (canonical restricted growth strings).
const parts=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]];
const cells=p=>[...new Set(p)].map(k=>p.map((v,i)=>v===k?i:-1).filter(i=>i>=0));
const refines=(fine,coarse)=>fine.every((v,i)=>fine.every((w,j)=>v!==w||coarse[i]===coarse[j]));
const admiss=(masks,partition)=>cells(partition).map(c=>c.reduce((s,i)=>s&masks[i],3));
function policies(masks,p){
 const out=[];
 for(let x=0;x<8;x++){
  const a=[0,1,2].map(i=>(x>>i)&1);
  if(a.every((v,i)=>(masks[i]&(1<<v))&&a.every((w,j)=>p[i]!==p[j]||v===w)))out.push(x);
 }
 return out;
}
let pairs=0,comparisons=0,equal=0,vacuous=0,strict=0,disagreements=0,witness;
for(const coarse of parts)for(const fine of parts)if(refines(fine,coarse)){
 pairs++;
 for(let q=0;q<64;q++){
  const masks=[q&3,(q>>2)&3,(q>>4)&3];
  const A=policies(masks,fine),B=policies(masks,coarse);
  const f=cells(fine),ad=admiss(masks,fine);
  let criterion=ad.includes(0)||cells(coarse).every(c=>{
   const ix=f.map((v,i)=>c.includes(v[0])?i:-1).filter(i=>i>=0);
   return ix.length===1||([1,2].includes(ad[ix[0]])&&ix.every(i=>ad[i]===ad[ix[0]]));
  });
  comparisons++; let eq=A.length===B.length;
  if(eq)equal++; else {strict++; if(!witness&&B.length>0)witness={masks,fine,coarse,A,B}}
  if(A.length===0)vacuous++;
  if(eq!==criterion||B.some(x=>!A.includes(x)))disagreements++;
 }
}
if(disagreements)throw Error("counterexample to criterion");
console.log(JSON.stringify({pairs,comparisons,equal,vacuous,strict,disagreements,witness},null,2));
