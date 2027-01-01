let checks=0, failures=0, acuteFeasibleWrong=0, obtuseInfeasible=0, specialWrong=0;
const dot=(a,c)=>a.reduce((s,x,i)=>s+x*c[i],0);
const add=(a,c,k)=>a.map((x,i)=>x+k*c[i]);
const proj=(v,n)=>add(v,n,Math.max(0,-dot(v,n))), n1=[1,0];
for(let j=0;j<=180;j++){
  let t=Math.PI*j/180, n2=[Math.cos(t),Math.sin(t)],c=n2[0],
  u=add(n2,n1,-c),v=add(n1.map(x=>-x),u,-1),w=proj(proj(v,n1),n2);
  let feas=dot(w,n1)>=-1e-10&&dot(w,n2)>=-1e-10,
  orth=Math.abs(dot(add(v,w,-1),w))<1e-10;
  checks++;
  if(j===0||j===90||j===180){if(!feas||!orth)specialWrong++}
  else if(c>0){if(feas&&!orth)acuteFeasibleWrong++;else failures++}
  else{if(!feas)obtuseInfeasible++;else failures++}
}
console.log({checks,failures,acuteFeasibleWrong,obtuseInfeasible,specialWrong,phaseBound:(.8-.5)*4/2});
