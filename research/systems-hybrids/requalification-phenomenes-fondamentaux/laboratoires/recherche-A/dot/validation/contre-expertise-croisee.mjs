// Cross-validation runner, Node >=20.
import {readFileSync} from 'node:fs';
const A1=readFileSync(new URL('../A1-compatibilite/a1.mjs',import.meta.url),'utf8');
const A2=readFileSync(new URL('../A2-accessibilite/a2.mjs',import.meta.url),'utf8');
const A3=readFileSync(new URL('../A3-acquisition/laboratoire.mjs',import.meta.url),'utf8');
function compare(sourceA1,sourceA2,sourceA3){
 const mute={log:()=>{}};
 const A1=Function("console",sourceA1+"\nreturn {box,I,vertexO0,fmO0,satisfies};")(mute);
 const A2=Function("process","console",sourceA2+"\nreturn {O0,search,cap};")(undefined,mute);
 const A3=Function("console",sourceA3+"\nreturn {oracle,controls,calibration,holdout,satA,satB,joint};")(mute);
 const cases=[...A3.controls,...A3.calibration,...A3.holdout];
 const rationalBounds=(t,w)=>[[t[0]*w[1]-w[0]*t[1],t[1]*w[1]],[t[0]*w[1]+w[0]*t[1],t[1]*w[1]]];
 function inequalities(axis,t,w,f){
 const [lo,hi]=rationalBounds(t,w),[ln,ld]=lo,[un,ud]=hi;
 return axis===0?[A1.I(ln-ld,ln,-ln*f),A1.I(ud-un,-un,un*f)]:[A1.I(ln,ln-ld,-ln*f),A1.I(-un,ud-un,un*f)];
 }
 let gridPoints=0,staticCounts=0,continuousChecks=0,pathChecks=0,allSame=true,rows=[];
 for(const c of cases){
   const [C0,C1]=[inequalities(0,c.A,c.tolA,c.f),inequalities(1,c.B,c.tolB,c.f)];
   const D=A1.box(1,c.K,1,c.K),C=[...D,...C0,...C1];
   const vr=A1.vertexO0(C),fm=A1.fmO0(C);
   if(Boolean(vr)!==fm)throw Error("continuous O0 disagreement");
   continuousChecks++;
   let count=0;
   for(let x=1;x<=c.K;x++)for(let y=1;y<=c.K;y++){
    const f=A1.satisfies(C,BigInt(x),BigInt(y));
    if(f!==A3.joint(c,[x,y]))throw Error("cross point "+c.id);
    gridPoints++;count+=Number(f);
   }
   const o=A3.oracle(c);if(count!==o.O0||count>0&&!fm)throw Error("cross count "+c.id);staticCounts++;
   rows.push({id:c.id,A1RealFeasible:fm,A1GridWitnesses:count,A3O0:o.O0,paths:[]});
 }
 const selected=[...A3.controls,...A3.holdout.slice(-12)];
 for(const c of selected){
  const o=A3.oracle(c),[aLo,aHi]=rationalBounds(c.A,c.tolA),[nLo,nHi]=rationalBounds(c.B,c.tolB);
  const row=rows.find(r=>r.id===c.id);
  for(const H of [0,1,2,4,8]){
   const policy=[0,1].map(i=>c.fixed===i?"fixed":c.upOnly?"up":"free").concat("fixed");
   const input={id:c.id,lo:[1,1,c.f],hi:[c.K,c.K,c.f],start:{q:[...c.start,c.f],r:[H,H,0],e:H,l:[0,0,0]},cost:[1,1,0],policy,horizon:H,old:[{type:"voltage",excitation:[1,0,0],lo:aLo,hi:aHi}],new:[{type:"voltage",excitation:[0,1,0],lo:nLo,hi:nHi}]};
   for(const cont of [false,true]){
    const actual=A2.search(input,cont),m=(cont?o.O1continuous:o.O1terminal).minWrites;
    const expected=m!==null&&m<=H;
    if(actual.feasible!==expected||(expected&&actual.minSteps!==m))throw Error("cross reach "+c.id+" "+H);
    pathChecks++;
    row.paths.push({H,continuous:cont,a2:actual.feasible,minimum:actual.minSteps,a3Expected:expected});
   }
  }
 }
 return {schema:"cross-A1-A2-A3-v1",configs:cases.length,staticCounts,continuousChecks,gridPoints,pathChecks,pathsConfigured:selected.length,mismatch:0,rows};
}
console.log(JSON.stringify(compare(A1,A2,A3),null,2));
