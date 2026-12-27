// Node.js  standard, no external dependency.
const dataset = require("./khan-resume.json");
// Intervals independent; graph oriented potential; Node/V8, no packages.
// Tests exhaustive all 4-vertex topologically ordered DAGs and all intervals
// with integer endpoints between 0 and 2. Grid 1/5 resolves all weak orders
// on <=4 vertices (between integer endpoints at most 4 distinct ranks).
function adjacency(n,edges){let A=Array.from({length:n},()=>[]);for(let [u,v] of edges)A[u].push(v);return A;}
function robust(n,edges,L,U,s,t){if(s===t)return true;const A=adjacency(n,edges),seen=new Set([s]),q=[s];for(let a of q)for(let v of A[a])if(U[a]<L[v]&&!seen.has(v)){seen.add(v);q.push(v);}return seen.has(t)}
function possible(n,edges,L,U,s,t){if(s===t)return true;const A=adjacency(n,edges),m=Array(n).fill(Infinity),done=Array(n).fill(false);m[s]=L[s];for(let j=0;j<n;j++){let u=-1;for(let i=0;i<n;i++)if(!done[i]&&(u<0||m[i]<m[u]))u=i;if(u<0||m[u]===Infinity)break;if(u===t)return true;done[u]=true;for(let v of A[u])if(!done[v]&&m[u]<U[v]){let cand=Math.max(m[u],L[v]);if(cand<m[v])m[v]=cand;}}return false}
function maskOf(f,edges){let m=0;for(let e=0;e<edges.length;e++){const [u,v]=edges[e];if(f[u]<f[v])m|=1<<e;}return m}
function reach(n,edges,mask,s,t){if(s===t)return true;let seen=1<<s;for(let j=0;j<n;j++){let prev=seen;for(let i=0;i<edges.length;i++){let [u,v]=edges[i];if((mask&(1<<i))&&(seen&(1<<u)))seen|=1<<v;}if(seen===prev)break;}return Boolean(seen&(1<<t));}
function boxesAndWorldMasks(n,edges,callback){let ints=[];for(let i=0;i<=2;i++)for(let j=i;j<=2;j++)ints.push([i*5,j*5]);let L=Array(n),U=Array(n),f=Array(n);let configs=0,worldCount=0;function box(i){if(i<n){for(let [l,u] of ints){L[i]=l;U[i]=u;box(i+1);}return;}configs++;const masks=new Set;function worlds(v){if(v===n){worldCount++;masks.add(maskOf(f,edges));return;}for(let x=L[v];x<=U[v];x++){f[v]=x;worlds(v+1)}}worlds(0);callback(L,U,[...masks]);}box(0);return {configs,worldCount}}
function exhaustDAG(){let n=4,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);let cases=0,bad=0,edgeFalse=0,robustCount=0,possibleCount=0;const stats=boxesAndWorldMasks(n,edges,(L,U,worlds)=>{for(let g=0;g<(1<<edges.length);g++){let ep=edges.filter((_,i)=>g&(1<<i));let yes=false,all=true;for(let m of worlds){let r=reach(n,edges,g&m,0,3);yes||=r;all&&=r;if(yes&&!all)break;}let R=robust(n,ep,L,U,0,3),P=possible(n,ep,L,U,0,3);if(R!==all||P!==yes)bad++;cases++;robustCount+=R;possibleCount+=P;let em=0;for(let e=0;e<edges.length;e++){let [u,v]=edges[e];if(L[u]<U[v])em|=1<<e}if(reach(n,edges,g&em,0,3)&&!yes)edgeFalse++;}});return {cases,checks:2*cases,bad,edgeFalse,robustCount,possibleCount,...stats}}
function sampleDirected(){let n=4,edges=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)edges.push([i,j]);let cases=0,bad=0,edgeFalse=0,robustCount=0,possibleCount=0;let seed=20261227;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}const stats=boxesAndWorldMasks(n,edges,(L,U,worlds)=>{for(let c=0;c<16;c++){let g=rand()&((1<<edges.length)-1),s=(rand()>>>24)%n,t=(rand()>>>24)%n;let ep=edges.filter((_,i)=>g&(1<<i));let yes=false,all=true;for(let m of worlds){let r=reach(n,edges,g&m,s,t);yes||=r;all&&=r;if(yes&&!all)break;}let R=robust(n,ep,L,U,s,t),P=possible(n,ep,L,U,s,t);if(R!==all||P!==yes)bad++;cases++;robustCount+=R;possibleCount+=P;let em=0;for(let e=0;e<edges.length;e++){let [u,v]=edges[e];if(L[u]<U[v])em|=1<<e}if(reach(n,edges,g&em,s,t)&&!yes)edgeFalse++;}});return {cases,checks:2*cases,bad,edgeFalse,robustCount,possibleCount,...stats,seed}}
const tests={DAG:exhaustDAG(),directedSample:sampleDirected()};
// Summary data are factual published numerical values, not new measurements.
// Integer-rational comparisons throughout the path analysis.
function empirical(dataset){
 const {mu,sd}=dataset,n=5,N=1<<n,paths=[];
 function rec(x,p){if(x===N-1){paths.push(p);return;}for(let i=0;i<n;i++)if(!(x&(1<<i)))rec(x|(1<<i),p.concat(x|(1<<i)));}rec(0,[0]);
 function cmp(a,c){return a.p*c.q-c.p*a.q}
 function gth(path){let m={p:Infinity,q:1};for(let i=1;i<path.length;i++){let a=path[i-1],v=path[i],e={p:mu[v]-mu[a],q:sd[v]+sd[a]};if(cmp(e,m)<0)m=e;}return m}
 function pth(path){let m={p:-Infinity,q:1};for(let j=1;j<path.length;j++)for(let i=0;i<j;i++){let a=path[i],v=path[j],e={p:mu[a]-mu[v],q:sd[v]+sd[a]};if(cmp(e,m)>0)m=e;}return m}
 const vals=paths.map(path=>({path,g:gth(path),p:pth(path)}));
 // "possible" means an entire path is feasible in one fixed realization;
 // "edgePossible" combines individual-edge feasibilities, a relaxation.
 function evalBand(k){
 let guaranteed=0,possibleCount=0,edgePossible=0;
 for(let z of vals){guaranteed+=cmp(z.g,k)>0;possibleCount+=cmp(z.p,k)<0;let yes=true;for(let i=1;i<z.path.length;i++){let a=z.path[i-1],v=z.path[i];if(cmp({p:mu[a]-mu[v],q:sd[a]+sd[v]},k)>=0)yes=false;}edgePossible+=yes}
 let L=mu.map((x,i)=>x*k.q-sd[i]*k.p),U=mu.map((x,i)=>x*k.q+sd[i]*k.p),E=[];
 for(let u=0;u<N;u++)for(let i=0;i<n;i++)if(!(u&(1<<i)))E.push([u,u|(1<<i)]);
 return {k,guaranteed,possible:possibleCount,edgePossible,robustExistence:robust(N,E,L,U,0,N-1),possibleExistence:possible(N,E,L,U,0,N-1)}
 }
 let g=vals.reduce((m,z)=>cmp(z.g,m)>0?z.g:m,vals[0].g);
 let pAll=vals.reduce((m,z)=>cmp(z.p,m)>0?z.p:m,vals[0].p);
 let pAny=vals.reduce((m,z)=>cmp(z.p,m)<0?z.p:m,vals[0].p);
 // exact boundary: S reachable using forced edges, blocks all remaining arcs
 const S=[0];for(let u of S)for(let i=0;i<n;i++)if(!(u&(1<<i))){let v=u|(1<<i);if(cmp({p:mu[v]-mu[u],q:sd[u]+sd[v]},g)>0&&!S.includes(v))S.push(v)}
 let cut=[];for(let u of S)for(let i=0;i<n;i++)if(!(u&(1<<i))){let v=u|(1<<i);if(!S.includes(v))cut.push({u,v,p:mu[v]-mu[u],q:sd[u]+sd[v]})}
 return {sourceBlobSha:dataset.sourceBlobSha,genotypes:N,paths:paths.length,nReplicatesReported:dataset.nReplicatesReported,counts:[{p:0,q:1},{p:1,q:4},{p:1,q:2},{p:1,q:1},g,{p:2,q:1},{p:3,q:1}].map(evalBand),guaranteedThreshold:g,witnesses:vals.filter(z=>cmp(z.g,g)===0).map(z=>z.path),cut:{S,edges:cut.length,maxRatio:cut.reduce((m,z)=>cmp(z,m)>0?z:m,cut[0]),targetExcluded:!S.includes(N-1)},allPossibleThreshold:pAll,anyPossibleThreshold:pAny};
}
const result={tests,empirical:empirical(dataset)};
console.log(JSON.stringify(result,null,2));
