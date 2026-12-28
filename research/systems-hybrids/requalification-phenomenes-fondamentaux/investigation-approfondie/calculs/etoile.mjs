// Inspect joint feasibility, freezing and conserved norm in a resistor star.
const sum=x=>x.reduce((a,v)=>a+v,0),norm2=x=>sum(x.map(v=>v*v)),p=(x,i)=>x[i]/sum(x);let rows=0,maxNorm=0,maxTarget=0,maxJoint=0,minGap=Infinity;
for(let m=3;m<=64;m++)for(let j=1;j<100;j++){
 const t=.001+(Math.min(1-1/m,Math.sqrt(m-1)/(1+Math.sqrt(m-1)))-.002)*j/100;if(Math.abs(t-1/m)<1e-12)continue;
 const old=1/m,w=[old,t,...Array(m-2).fill((1-old-t)/(m-2))],full=w.map(v=>v*Math.sqrt(m/norm2(w))),wb=Array(m).fill((1-t)/(m-1));wb[1]=t;
 const single=wb.map(v=>v*Math.sqrt(m/norm2(wb))),A=t*t+(1-t)**2/(m-2),D=(1-t)/(m-2),C=1/(m-2)-(m-1),S=(D+Math.sqrt(D*D-A*C))/A,freeze=[1,t*S,...Array(m-2).fill(((1-t)*S-1)/(m-2))];
 if(freeze.some(v=>v<=0))continue;const free=w.map(v=>m*v),gap=p(freeze,0)-old;if(gap< -1e-12)throw Error('violated');
 rows++;maxNorm=Math.max(maxNorm,Math.abs(norm2(freeze)-m),Math.abs(norm2(full)-m),Math.abs(norm2(single)-m));
 maxTarget=Math.max(maxTarget,...[freeze,full,single,free].map(x=>Math.abs(p(x,1)-t)));maxJoint=Math.max(maxJoint,Math.abs(p(full,0)-old),Math.abs(p(free,0)-old));minGap=Math.min(minGap,gap);
}
console.log(JSON.stringify({rows,maxNorm,maxTarget,maxJoint,minGap},null,2));
