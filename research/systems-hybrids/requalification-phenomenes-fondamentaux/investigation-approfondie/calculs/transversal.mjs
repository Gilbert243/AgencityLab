// Independent reachability and tangent control.
const edges=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edges.push([i,j]);let reach=0,continuous=0;
for(let m=0;m<64;m++){
 let a=Array.from({length:4},()=>[]);edges.forEach(([i,j],k)=>{if(m>>k&1){a[i].push(j);a[j].push(i)}});
 function find(allow){let s=new Set([0]),q=[0];while(q.length){for(let x of a[q.shift()])if(allow(x)&&!s.has(x)){s.add(x);q.push(x)}}return s.has(2)}
 reach+=+find(()=>true);continuous+=+find(x=>x!==3);
}
const arc=Array.from({length:9},(_,i)=>{let x=Math.cos(Math.PI*i/8),y=Math.sin(Math.PI*i/8);return {i,A:x*x+y*y,B:((x+1)**2+y*y)/2}});
console.log(JSON.stringify({graphs:64,static:64,reach,continuous,interrupted:reach-continuous,arc,maxConstraintError:Math.max(...arc.map(r=>Math.abs(r.A-1))),divider:{max:Math.sqrt(7)/(1+Math.sqrt(7)),static:.75,sameM:[3/7,4/7]}},null,2));
