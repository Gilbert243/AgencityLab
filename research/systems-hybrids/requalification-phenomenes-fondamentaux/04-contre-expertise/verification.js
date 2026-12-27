// Controlled synthetic calculations and reproduction, standard JS (Node or V8).
function hartich(){
// V8, numerical control of Hartich & Godec (2024), eq. (3)-(4).
const tests=[];
for(const N of [4096,16384,65536,262144]){
 let mx=0,my=0,dx=0,dy=0;
 for(let i=0;i<N;i++){
  const v=(i+.5)/N;
  // v = exp(-2t); probability densities w.r.t. dv
  const p=4/3*(1-v**3), q=2/3*(1+2*v**3);
  const L=Math.log(p/q);
  mx+=p/N;my+=q/N;dx+=p*L/N;dy-=q*L/N;
 }
 let WTD=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const kl=i<2&&j>=2?dx:i>=2&&j<2?dy:0;
  WTD+=(1/4)**2*kl/(1/2)
 }
 tests.push({N,mx,my,dx,dy,WTD,unweighted:2*(dx+dy)});
}
return tests
}

function macro(){
// Four states, deterministic transitions and two-block partitions, exact closure plus mutual information under same law.
const N=4, entropy=weights=>-weights.reduce((s,p)=>p===0?s:s+p*Math.log2(p),0);
function mutual(joint,nx,ny){let px=Array(nx).fill(0),py=Array(ny).fill(0);for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){px[i]+=joint[i][j];py[j]+=joint[i][j]}let z=0;for(let i=0;i<nx;i++)for(let j=0;j<ny;j++)if(joint[i][j]>0)z+=joint[i][j]*Math.log2(joint[i][j]/(px[i]*py[j]));return z}
let total=0,close=0,dpiChecks=0,strictMacroEI=0,maxErr=0,witness;
for(let fcode=0;fcode<N**N;fcode++){
 const f=Array.from({length:N},(_,x)=>Math.floor(fcode/N**x)%N);
 for(let mask=1;mask<(1<<N)-1;mask++)if((mask&1)===0){ // one representative per two-block partition
  const p=Array.from({length:N},(_,i)=>(mask>>i)&1);
  const cm=Array.from({length:2},()=>Array(2).fill(0)),out=Array(N).fill(0);
  const nxt=[new Set(),new Set()];
  for(let x=0;x<N;x++){out[f[x]]+=1/N;cm[p[x]][p[f[x]]]+=1/N;nxt[p[x]].add(p[f[x]])}
  const micro=entropy(out),macSame=mutual(cm,2,2);
  total++;dpiChecks++;maxErr=Math.max(maxErr,macSame-micro);if(macSame>micro+1e-12)throw Error("DPI");
  if(nxt.every(s=>s.size===1)){
   close++;
   // uniform macro interventions (generally different from marginal uniform micro)
   const q=Array.from({length:2},()=>Array(2).fill(0));
   for(let i=0;i<2;i++)q[i][[...nxt[i]][0]]=1/2;
   const macEI=mutual(q,2,2);
   if(macEI>micro+1e-12){strictMacroEI++;if(!witness)witness={f,p,micro,macSame,macEI}}
  }
 }
}
return {total,close,dpiChecks,strictMacroEI,maxErr,witness}
}

function braess(){
// Braess/Wardrop toy control, demand 40 units (100 travellers/unit), path delays in minutes.
const total=40;
let eqNo=[],minNo={delay:Infinity};
for(let x=0;x<=total;x++){
 const y=total-x, costs=[x+45,y+45];
 if((x===0||costs[0]<=costs[1])&&(y===0||costs[1]<=costs[0]))eqNo.push({flows:[x,y],costs});
 let avg=(x*costs[0]+y*costs[1])/total;
 if(avg<minNo.delay)minNo={delay:avg,flows:[x,y]};
}
let eqLink=[],minLink={delay:Infinity},checks=0;
for(let x=0;x<=total;x++)for(let y=0;y<=total-x;y++){
 const z=total-x-y, flows=[x,y,z], costs=[x+z+45,y+z+45,x+y+2*z];
 if(flows.every((v,i)=>v===0||costs[i]===Math.min(...costs)))eqLink.push({flows,costs});
 let avg=flows.reduce((s,v,i)=>s+v*costs[i],0)/total;
 if(avg<minLink.delay)minLink={delay:avg,flows};
 checks++;
}
return {checks,eqNo,minNo,eqLink,minLink}
}

function epistasis(){
// Independent toy control: low-order Walsh coefficients do not fix accessible mutational paths.
// All n=3 hypercube genotypes, 6 direct permutations. Integer scaled fitness.
function popcount(x){let n=0;while(x){x&=x-1;n++}return n}
function f(mask,sign,a,d,e){const k=popcount(mask);return a*k+d*k*(k-1)/2-sign*e*(-1)**k}
function paths(sign,a,d,e){let pathCount=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){let k=3-i-j;let seq=[0,1<<i,(1<<i)|(1<<j),7];if(seq.every((x,m)=>m===0||f(x,sign,a,d,e)>f(seq[m-1],sign,a,d,e)))pathCount++}return pathCount}
let cases=0,lowOrderChecks=0,pathDist=[],main;
for(let a=-4;a<=12;a++)for(let d=-4;d<=12;d++)for(let e=1;e<=8;e++){
 cases++;
 for(let feature=0;feature<8;feature++)if(popcount(feature)<3){
  let sum=0;for(let x=0;x<8;x++)sum+=(f(x,1,a,d,e)-f(x,-1,a,d,e))*((-1)**popcount(x&feature));
  lowOrderChecks++;if(sum!==0)throw Error('low order mismatch');
 }
 let plus=paths(1,a,d,e),minus=paths(-1,a,d,e);
 if(plus!==minus)pathDist.push({a,d,e,plus,minus});
 if(a===1&&d===2&&e===1)main={a,d,e,plus,minus,fitnessPlus:Array.from({length:8},(_,x)=>f(x,1,a,d,e)),fitnessMinus:Array.from({length:8},(_,x)=>f(x,-1,a,d,e))}
}
return {cases,lowOrderChecks,differentPathCounts:pathDist.length,example:main}
}

function box(){
const n=4,s=0,t=3,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
const intervals=[];for(let L=0;L<=2;L++)for(let U=L;U<=2;U++)intervals.push([L,U]);
function reachable(A,pred){let R=[true,false,false,false];for(let v=1;v<n;v++)for(let u=0;u<v;u++)if(R[u]&&A[u][v]&&pred(u,v)){R[v]=true;break}return R[t]}
function possibleDP(A,L,U){const M=Array(n).fill(Infinity);M[s]=L[s];for(let v=1;v<n;v++){for(let u=0;u<v;u++)if(A[u][v]&&M[u]<U[v])M[v]=Math.min(M[v],Math.max(L[v],M[u]));}return Number.isFinite(M[t]);}
let configs=0,endpointWorlds=0,possiblePathChecks=0,robustYes=0,possibleYes=0,possibleGraphFalsePositive=0,witness;
for(let mask=0;mask<64;mask++){
 const A=Array.from({length:n},()=>Array(n).fill(false));edges.forEach(([i,j],e)=>A[i][j]=!!(mask&(1<<e)));
 const paths=[];function walk(xs){const u=xs.at(-1);if(u===t){paths.push(xs);return}for(let v=u+1;v<n;v++)if(A[u][v])walk([...xs,v])}walk([s]);
 for(let z=0;z<intervals.length**n;z++){
  let choices=Array.from({length:n},(_,i)=>intervals[Math.floor(z/intervals.length**i)%intervals.length]),L=choices.map(x=>x[0]),U=choices.map(x=>x[1]);
  configs++;
  let forced=reachable(A,(i,j)=>U[i]<L[j]),every=true;
  for(let world=0;world<16;world++){let y=L.map((x,i)=>((world>>i)&1)?U[i]:x);every&&=reachable(A,(i,j)=>y[i]<y[j]);endpointWorlds++}
  if(forced!==every)throw Error('FORCED '+JSON.stringify({A,L,U}));
  if(forced)robustYes++;
  let pathPossible=false;for(const path of paths){let ok=true;for(let i=0;i<path.length;i++)for(let j=i+1;j<path.length;j++)if(L[path[i]]>=U[path[j]])ok=false;pathPossible||=ok;possiblePathChecks++}
  const dp=possibleDP(A,L,U);if(dp!==pathPossible)throw Error('DP '+JSON.stringify({A,L,U}));
  if(dp)possibleYes++;
  const naive=reachable(A,(i,j)=>L[i]<U[j]);
  if(naive&&!dp){possibleGraphFalsePositive++;if(!witness)witness={mask,edges:edges.filter((e,i)=>mask&(1<<i)),L,U}}
 }
}
return {configs,endpointWorlds,possiblePathChecks,robustYes,possibleYes,possibleGraphFalsePositive,witness}
}

const results={hartich:hartich(),macro:macro(),braess:braess(),epistasis:epistasis(),box:box()};
console.log(JSON.stringify(results,null,2));