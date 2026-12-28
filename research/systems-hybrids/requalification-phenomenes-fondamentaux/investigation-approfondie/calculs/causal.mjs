// Enumerate all 4-state graphs, 3 nonempty task sets, 4 start states.
const n=4,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
let total=0,one=0,two=0,offlineN=0,falsepos=0,nonanticip=0,mismatch=0,policies=0;
for(let g=0;g<1<<edges.length;g++){
 const adj=Array.from({length:n},(_,i)=>[i]);edges.forEach(([u,v],i)=>{if(g>>i&1){adj[u].push(v);adj[v].push(u);}});
 for(let a=1;a<16;a++)for(let c=1;c<16;c++)for(let d=1;d<16;d++)for(let s=0;s<n;s++){
 const m=[a,c,d],p1=Array.from({length:n},(_,i)=>m.every(t=>adj[i].some(y=>t>>y&1)));
 const dp=m.every(t=>adj[s].some(y=>(t>>y&1)&&p1[y]));
 const off=m.every(t=>m.every(k=>adj[s].some(y=>(t>>y&1)&&adj[y].some(z=>k>>z&1))));
 let brute=false;const choices=m.map(t=>adj[s].filter(y=>t>>y&1));
 search:for(const x of choices[0])for(const y of choices[1])for(const z of choices[2]){
 policies++;const v=[x,y,z];let ok=true;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){let found=false;for(const k of adj[v[i]])if(m[j]>>k&1)found=true;if(!found)ok=false;}
 if(ok){brute=true;break search;}
 }
 total++;one+=+p1[s];two+=+dp;offlineN+=+off;falsepos+=+(p1[s]&&!dp);nonanticip+=+(off&&!dp);mismatch+=+(dp!==brute);
 }
}
if(mismatch)throw Error('divergence');
console.log(JSON.stringify({total,one,two,offlineN,falsepos,nonanticip,mismatch,policies},null,2));
