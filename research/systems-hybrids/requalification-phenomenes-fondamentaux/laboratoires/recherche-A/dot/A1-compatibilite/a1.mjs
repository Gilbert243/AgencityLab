// A1 — exact static O0 laboratory. Node >=18; no dependency.
const abs=x=>x<0n?-x:x, gcd=(x,y)=>y===0n?abs(x):gcd(y,x%y);
function frac(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('zero denominator');if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]}
const add=([n,d],[m,e])=>frac(n*e+m*d,d*e),neg=([n,d])=>[-n,d],sub=(x,y)=>add(x,neg(y)),mul=([n,d],[m,e])=>frac(n*m,d*e),div=([n,d],[m,e])=>frac(n*e,d*m),cmp=([n,d],[m,e])=>n*e<m*d?-1:n*e>m*d?1:0;
const R=frac, zero=R(0),one=R(1),eq=(x,y)=>cmp(x,y)===0,max=(x,y)=>cmp(x,y)<0?y:x;
const inRange=(x,lo,hi)=>cmp(x,R(lo))>=0&&cmp(x,R(hi))<=0;
const serial=x=>JSON.stringify(x,(_,v)=>typeof v==='bigint'?v.toString():v);
let cnt={vertices:0,vertexInequalities:0,fmPairs:0,fm1D:0,gridPoints:0,gridTaskChecks:0,kclChecks:0,powerBalanceChecks:0,oracles:0};
const I=(a,c,r)=>[BigInt(a),BigInt(c),BigInt(r)];
const band=(a,c,l,h,scale=1)=>[I(BigInt(scale)*BigInt(a),BigInt(scale)*BigInt(c),h),I(-BigInt(scale)*BigInt(a),-BigInt(scale)*BigInt(c),-BigInt(l))];
const box=(x0,x1,y0,y1)=>[I(-1,0,-x0),I(1,0,x1),I(0,-1,-y0),I(0,1,y1)];
const bound=(i,[l,ld],[u,ud])=>i===0?[I(-ld,0,-l),I(ud,0,u)]:[I(0,-ld,-l),I(0,ud,u)];
const flatten=tasks=>tasks.flatMap(t=>band(...t));
function satisfies(C,X,Y,D=1n){return C.every(([a,c,r])=>a*X+c*Y<=r*D)}
// Exact compact O0, independent of initial state, order and learning.
// At least one vertex exists for every nonempty closed compact polytope in R²,
// including segment/point. All pair intersections are examined, including box.
function vertexO0(C){for(let j=0;j<C.length;j++)for(let k=j+1;k<C.length;k++){
 const [a,c,r]=C[j],[u,v,w]=C[k];let D=a*v-c*u;if(D===0n)continue;
 let X=r*v-c*w,Y=a*w-r*u;if(D<0n){D=-D;X=-X;Y=-Y}cnt.vertices++;
 let ok=true;for(const [f,g,h] of C){cnt.vertexInequalities++;if(f*X+g*Y>h*D){ok=false;break}}
 if(ok)return[R(X,D),R(Y,D)];
 }return null}
// Independent exact Fourier–Motzkin: eliminate y, then bound x.
// Positive and negative y coefficients combine with positive factors;
// neither method derives labels from a learning trajectory.
function fmO0(C){
 const P=C.filter(x=>x[1]>0n),N=C.filter(x=>x[1]<0n),Z=C.filter(x=>x[1]===0n).map(([a,,r])=>[a,r]);
 for(const [a,c,r] of P)for(const [u,v,w] of N){cnt.fmPairs++;Z.push([(-v)*a+c*u,(-v)*r+c*w])}
 let L=null,H=null;for(const [a,r] of Z){cnt.fm1D++;if(a===0n){if(r<0n)return false;continue}const q=R(r,a);if(a<0n){if(L===null||cmp(q,L)>0)L=q}else if(H===null||cmp(q,H)<0)H=q}
 return L===null||H===null||cmp(L,H)<=0;
}
function O0(domain,tasks){cnt.oracles++;const C=domain.concat(flatten(tasks)),w=vertexO0(C),f=fmO0(C);if(Boolean(w)!==f)throw Error('oracle disagreement');return w}
// Distinct lattice O0: direct point test, independently intersect task sets.
function discreteO0(domain,tasks,limit){let pts=[],common=[];const C=flatten(tasks);
 for(let x=0;x<=limit;x++)for(let y=0;y<=limit;y++){cnt.gridPoints++;if(!satisfies(domain,BigInt(x),BigInt(y)))continue;pts.push([x,y]);let pass=true;for(const p of C){cnt.gridTaskChecks++;if(!satisfies([p],BigInt(x),BigInt(y)))pass=false}if(pass)common.push([x,y])}
 let set=new Set(pts.map(p=>p.join(','))),individualSets=[];for(const t of tasks){const D=band(...t),good=new Set(pts.filter(([x,y])=>satisfies(D,BigInt(x),BigInt(y))).map(p=>p.join(',')));individualSets.push(good);set=new Set([...set].filter(x=>good.has(x)))}
 if(set.size!==common.length||common.some(p=>!set.has(p.join(','))))throw Error('lattice mismatch');return {jointCount:common.length,individually:individualSets.every(x=>x.size>0),individualCounts:individualSets.map(x=>x.size),pairwise:individualSets.every((x,i)=>individualSets.slice(i+1).every(y=>[...x].some(p=>y.has(p))))};
}
function status(domain,tasks){const individually=tasks.every(t=>Boolean(O0(domain,[t]))),joint=O0(domain,tasks),pairwise=tasks.every((t,i)=>tasks.slice(i+1).every(u=>Boolean(O0(domain,[t,u]))));return{individually,joint:Boolean(joint),pairwise,witness:joint}}
function assert(t,msg){if(!t)throw Error(msg)}
const rows=[];const put=(id,group,domain,tasks,expected=null,lattice=null)=>{
 const s=status(domain,tasks);if(expected!==null)assert(s.joint===expected,id+' expected failure');
 let grid=lattice===null?null:discreteO0(domain,tasks,lattice),discrete=grid===null?null:grid.jointCount;
 if(discrete!==null&&discrete>0)assert(s.joint,id+' finite-to-continuous');if(grid?.individually)assert(s.individually,id+' finite individual-to-continuous');rows.push({id,group,domain,tasks,...s,discrete,grid});return rows[rows.length-1];
};
const base=box(0,4,0,4);
put('E01','analytic',base,[[1,0,1,2],[0,1,2,3]],true,4);
put('E02','analytic',base,[[1,0,0,1],[1,0,2,3]],false,4);
put('E03','analytic',base,[[1,0,0,1],[1,0,1,3]],true,4);
put('E04','analytic',base,[[1,0,2,4],[0,1,2,4],[1,1,0,3]],false,4); // pairwise yes, jointly no
put('E05','analytic',base,[[2,0,1,1],[0,2,1,1]],true,4); // lattice infeasible
put('E06','analytic',base,[[1,0,5,6]],false,4);
put('E07','analytic',base,[[0,0,0,0]],true,4);
put('E08','analytic',base,[[0,0,1,1]],false,4);
put('E09','analytic',base,[],true,4);
put('E10','analytic',box(1,1,2,2),[[1,1,3,3]],true,4);
put('E11','analytic',box(1,1,2,2),[[1,1,4,4]],false,4);
put('E12','analytic',base,[[1,0,0,4],[0,1,0,4],[1,1,8,8]],true,4);
assert(rows.find(x=>x.id==='E04').pairwise,'pairwise trap');
assert(rows.find(x=>x.id==='E05').discrete===0,'grid trap');
const q=10n**24n;
put('E13','exact_edge',base,[[q,0,1n,1n],[q,0,2n,2n]],false);
put('E14','exact_edge',base,[[q,0,1n,1n],[0,q,2n,2n]],true);
assert(eq(rows.find(x=>x.id==='E14').witness[0],R(1n,q)),'near boundary');
const floatTrap=put('E15','exact_edge',base,[[q,0,q,q],[q,0,q+1n,q+1n]],false);floatTrap.float64Collapse=(Number(q)===Number(q+1n));assert(floatTrap.float64Collapse,'floating trap not reproduced');
const rng=seed=>()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0));
function generator(seed,group,orientations,n){
 const next=rng(seed);
 for(let k=0;k<n;k++){
 const tasks=[],m=2+next()%7;
 for(let j=0;j<m;j++){
 const [a,c]=orientations[next()%orientations.length];
 const corners=[0,4*a,4*c,4*(a+c)],lo=Math.min(...corners),hi=Math.max(...corners);
 const center=lo-1+next()%(hi-lo+3),tol=next()%4;
 tasks.push([a,c,center-tol,center+tol]);
 }
 const r=put(group+'-'+k,group,base,tasks,null,4);
 // Uniformly widen bands; no feasible instance can become impossible.
 const widened=tasks.map(([a,c,l,h])=>[a,c,l-1,h+1]);const z=O0(base,widened);
 assert(!r.joint||Boolean(z),'tolerance monotonic');
 r.relaxedJoint=Boolean(z);
 // Further restrict domain; no infeasible instance can become feasible.
 const strict=O0(box(1,3,1,3),tasks);assert(r.joint||!strict,'domain monotonic');r.restrictedJoint=Boolean(strict);
 }
}
generator(69017,'calibration',[[1,0],[0,1],[1,1],[1,-1]],96);
generator(84509,'heldout',[[2,1],[-1,2],[3,-2],[-3,1],[1,3],[-2,-3]],96);
// Physical O0: ideal DC sources 1 V/0 V; positive rational conductances,
// static KCL, high-impedance measurement. No learning/no energy resource claim.
function dividerDomain(h1,h2,l1,u1,l2,u2){
 return bound(0,R(l1,l1+h1),R(u1,u1+h1)).concat(bound(1,R(l2,l2+h2),R(u2,u2+h2)))}
function verifyDivider([U,V],[h1,h2,l1,u1,l2,u2]){
 const g1=div(mul(R(h1),U),sub(one,U)),g2=div(mul(R(h2),V),sub(one,V));assert(inRange(g1,l1,u1)&&inRange(g2,l2,u2),'conductance');
 for(const [g,h,z] of [[g1,R(h1),U],[g2,R(h2),V]]){
 const drop=sub(one,z),Is=mul(g,drop),Ig=mul(h,z);assert(eq(Is,Ig),'divider KCL');cnt.kclChecks++;
 const P=add(mul(g,mul(drop,drop)),mul(h,mul(z,z)));assert(eq(P,Is),'divider power balance');cnt.powerBalanceChecks++;
 }return {g1,g2}
}
function tapDomain(h,k,l1,u1,l2,u2){
 const r=h+k,d=h*k;return bound(0,R(l1*r,(l1+u2)*r+d),R(u1*r,(u1+l2)*r+d)).concat([I(-h,r,0),I(h,-r,0)])}
function verifyTap([U,V],[h,k,l1,u1,l2,u2]){
 const d=R(h*k,h+k),g1=max(R(l1),div(mul(U,add(R(l2),d)),sub(one,U))),g2=sub(div(mul(g1,sub(one,U)),U),d);
 assert(inRange(g1,l1,u1)&&inRange(g2,l2,u2),'tap conductance');
 const I0=mul(g1,sub(one,U)),Ig=mul(g2,U),It=mul(R(h),sub(U,V)),Ik=mul(R(k),V);
 assert(eq(I0,add(Ig,It))&&eq(It,Ik),'tap KCL');cnt.kclChecks+=2;
 const P=add(add(mul(g1,mul(sub(one,U),sub(one,U))),mul(g2,mul(U,U))),add(mul(R(h),mul(sub(U,V),sub(U,V))),mul(R(k),mul(V,V))));
 assert(eq(P,I0),'tap power balance');cnt.powerBalanceChecks++;return {g1,g2}
}
function phys(id,topology,params,tasks,expected=null,group=topology){
 const D=topology==='dividers'?dividerDomain(...params):tapDomain(...params);
 const r=put(id,group,D,tasks,expected);r.params=params;r.topology=topology;
 // Validate witness physically for each individual, pair and joint feasible contract.
 const ver=topology==='dividers'?verifyDivider:verifyTap;
 for(const t of tasks){const w=O0(D,[t]);if(w)ver(w,params)}
 for(let i=0;i<tasks.length;i++)for(let j=i+1;j<tasks.length;j++){const w=O0(D,[tasks[i],tasks[j]]);if(w)ver(w,params)}
 if(r.witness)r.physicalWitness=ver(r.witness,params);
 return r;
}
// Explicit same tasks with one conductance constraint modified.
phys('P01','dividers',[1,1,1,4,1,4],[[1,0,3,4,4],[0,1,3,4,4]],true);
phys('P02','dividers',[1,1,1,2,1,4],[[1,0,3,4,4],[0,1,3,4,4]],false);
// Individual feasible but incompatible after constraint tying output gains.
const pair=[[1,0,2,2,3],[0,1,1,1,3]];
phys('P03','dividers',[1,2,1,4,1,4],pair,true);
phys('P04','tap',[1,1,1,4,1,4],pair,true);
const pair2=[[1,0,1,1,2],[0,1,1,1,3]];
phys('P05','dividers',[1,2,1,4,1,4],pair2,true);
const incompatible=phys('P06','tap',[1,1,1,4,1,4],pair2,false);
assert(incompatible.individually,'physical intrinsic incompatibility');
phys('P07','tap',[2,1,1,4,1,4],pair2,true); // change only tap ratio
phys('P08','tap',[1,1,1,4,1,4],[[1,0,1,1,2],[0,1,3,4,12]],true); // widen only second tolerance
function physicalGenerator(seed,topology,orientations,n){
 const next=rng(seed);
 for(let k=0;k<n;k++){
 const h=1+next()%5,j=1+next()%5,l1=1+next()%3,l2=1+next()%3,u1=l1+next()%5,u2=l2+next()%5;
 const tasks=[];for(let z=0,m=2+next()%5;z<m;z++){
 const [a,c]=orientations[next()%orientations.length],center=-5+next()%17,tol=next()%4;tasks.push([a,c,center-tol,center+tol,10]);
 }
 phys(topology+'-'+k,topology,[h,j,l1,u1,l2,u2],tasks);
 }
}
physicalGenerator(17417,'dividers',[[1,0],[0,1],[1,1],[1,-1]],64);
physicalGenerator(20911,'tap',[[2,1],[-1,2],[3,-2],[-2,-1]],64);
// Individually feasible suite: sample each target independently at a physical
// witness. No common witness and no joint label are forced. Distinct suite from
// unconditional random negative controls.
function conditionalPhysical(seed,topology,orientations,n){
 const next=rng(seed);
 for(let k=0;k<n;k++){
 const h=1+next()%5,j=1+next()%5,l1=1+next()%3,l2=1+next()%3,u1=l1+1+next()%5,u2=l2+1+next()%5;
 const tasks=[],sourceWitnesses=[];for(let z=0,m=2+next()%5;z<m;z++){
 const [a,c]=orientations[next()%orientations.length],g1=l1+next()%(u1-l1+1),g2=l2+next()%(u2-l2+1);
 let U=R(g1,g1+h),V=R(g2,g2+j);
 if(topology==='tap'){U=div(R(g1),add(R(g1+g2),R(h*j,h+j)));V=mul(R(h,h+j),U)}
 const [p,d]=add(mul(R(a),U),mul(R(c),V)),tol=[0n,1n,4n][next()%3];
 tasks.push([a,c,20n*p-tol*d,20n*p+tol*d,20n*d]);sourceWitnesses.push({g1,g2,U,V});
 }
 const r=phys(topology+'-conditioned-'+k,topology,[h,j,l1,u1,l2,u2],tasks,null,topology+'_individual');r.sourceWitnesses=sourceWitnesses;
 assert(r.individually,'witness-conditioned generation failed');
 const D=topology==='dividers'?dividerDomain(h,j,l1,u1,l2,u2):tapDomain(h,j,l1,u1,l2,u2);
 const wider=tasks.map(([a,c,l,u,d])=>[a,c,10n*l-d,10n*u+d,10n*d]);
 r.relaxedJoint=Boolean(O0(D,wider));assert(!r.joint||r.relaxedJoint,'physical widening');
 }
}
conditionalPhysical(91837,'dividers',[[1,0],[0,1],[1,1],[1,-1]],96);
conditionalPhysical(28451,'tap',[[2,1],[-1,2],[3,-2],[-2,-1]],96);
const summary={};for(const r of rows){let z=summary[r.group]??={n:0,joint:0,individualOnly:0,singleImpossible:0,pairwiseOnly:0,gridVsContinuous:0,relaxedFlip:0,restrictedFlip:0};z.n++;if(r.joint)z.joint++;else if(r.individually)z.individualOnly++;else z.singleImpossible++;if(r.individually&&r.pairwise&&!r.joint)z.pairwiseOnly++;if(r.discrete===0&&r.joint)z.gridVsContinuous++;if(r.relaxedJoint&&!r.joint)z.relaxedFlip++;if(r.restrictedJoint===false&&r.joint)z.restrictedFlip++}
const latticeSummary={joint:0,intrinsicConflict:0,singleImpossible:0,rows:0};for(const row of rows)if(row.grid){latticeSummary.rows++;if(row.discrete>0)latticeSummary.joint++;else if(row.grid.individually)latticeSummary.intrinsicConflict++;else latticeSummary.singleImpossible++}
const output={schema:'A1-v1',seed:{calibration:69017,heldout:84509,dividers:17417,tap:20911,dividersIndividual:91837,tapIndividual:28451},summary,latticeSummary,counters:cnt,rows,mismatch:0};
console.log(serial(output));
