const fs=require('node:fs'); const path=require('node:path');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'fitness-donnees.json'),'utf8')).data;
function run(data){
// Reanalysis of published mean±k SD rectangular sensitivity bands.
// Dataset supplied as JSON parameter; no stochastic/causal claim, direct 5-mutation paths only.
const d=data;let m={},s={};d.genotypes.forEach((g,i)=>{m[g]=Math.round(1000*d.phenotypes[i]);s[g]=Math.round(1000*d.stdeviations[i]);});
const paths=[];function rec(g,P){if(g==="11111"){paths.push(P);return;}for(let j=0;j<5;j++)if(g[j]==="0"){const v=g.slice(0,j)+"1"+g.slice(j+1);rec(v,P.concat(v));}}
rec("00000",["00000"]);
const counts=[];for(const [num,den] of [[0,1],[1,4],[1,2],[1,1],[2,1],[3,1]]){let guaranteed=0,possible=0;for(const P of paths){
 if(P.slice(1).every((v,i)=>den*(m[v]-m[P[i]])>num*(s[v]+s[P[i]])))guaranteed++;
 let ok=true;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(den*(m[P[j]]-m[P[i]])+num*(s[P[i]]+s[P[j]])<=0)ok=false;
 if(ok)possible++;}
 counts.push({k:num/den,guaranteed,possible});}
let max=-Infinity,witness,bottleneck;
for(const P of paths){let min=Infinity,bl;for(let j=1;j<P.length;j++){let u=P[j-1],v=P[j],r=(m[v]-m[u])/(s[v]+s[u]);if(r<min){min=r;bl={u,v,numerator:m[v]-m[u],denominator:s[v]+s[u]};}}if(min>max){max=min;witness=P;bottleneck=bl;}}
const reachable=new Set(["00000"]);for(let j=0;j<5;j++){for(const u of [...reachable])for(let i=0;i<5;i++)if(u[i]==="0"){let v=u.slice(0,i)+"1"+u.slice(i+1);if((m[v]-m[u])*bottleneck.denominator>bottleneck.numerator*(s[v]+s[u]))reachable.add(v);}}
return {paths:paths.length,counts,kStar:max,witness,bottleneck,reachableAtThreshold:[...reachable].sort(),targetReachable:reachable.has("11111")};
}
console.log(JSON.stringify(run(data),null,2));
