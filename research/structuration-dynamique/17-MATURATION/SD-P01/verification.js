// SD-P01, exact and RK4 balance for a switched passive two-coordinate store.
const a=1.2, tprep=1.0, T=.7, U=1.5, V=.8;
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
const norm=x=>dot(x,x)/2;
function exact(x,v,u,t){
  const e=Math.exp(-a*t), d=(1-e)/a;
  const xf=x.map((z,i)=>z*e+v[i]*u*d);
  const work=u*(dot(v,x)*d+u*(t-d)/a);
  return {x:xf,W:work,Q:work+norm(x)-norm(xf)};
}
function rk(x,v,u,t,n=4000){
  let z=[...x,0,0],h=t/n;
  const f=q=>[-a*q[0]+v[0]*u,-a*q[1]+v[1]*u,u*(v[0]*q[0]+v[1]*q[1]),a*(q[0]**2+q[1]**2)];
  for(let i=0;i<n;i++){const k1=f(z),k2=f(z.map((q,j)=>q+h*k1[j]/2)),k3=f(z.map((q,j)=>q+h*k2[j]/2)),k4=f(z.map((q,j)=>q+h*k3[j]));z=z.map((q,j)=>q+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);}
  return {x:z.slice(0,2),W:z[2],Q:z[3]};
}
const prep=exact([0,0],[1,0],U,tprep), X=prep.x[0], E=norm(prep.x), d=(1-Math.exp(-a*T))/a;
let maxErr=0;const rows=[];
for(const deg of [0,45,90,135,180]){
  const q=deg*Math.PI/180,v=[Math.cos(q),Math.sin(q)],rho=v[0];
  const plus=exact(prep.x,v,V,T),minus=exact(prep.x,v,-V,T),zero=exact(prep.x,v,0,T);
  for(const u of [V,-V,0]){const c=exact(prep.x,v,u,T),r=rk(prep.x,v,u,T);
    maxErr=Math.max(maxErr,...c.x.map((x,i)=>Math.abs(x-r.x[i])),Math.abs(c.W-r.W),Math.abs(c.Q-r.Q),Math.abs(norm(r.x)-E-r.W+r.Q));}
  const latent=E*(1-rho*rho),diff=plus.W-minus.W,expected=2*V*X*rho*d;
  if(Math.abs(diff-expected)>1e-12||Math.abs(zero.Q-E*(1-Math.exp(-2*a*T)))>1e-12)throw Error('identity');
  rows.push({deg,rho,y_switch:rho*X,E_hidden:latent,free_dissipation:zero.Q,paired_work_difference:diff,returned_port_y:zero.x[0]});
}
if(maxErr>1e-10)throw Error('numerical check');
const output={parameters:{a,tprep,T,U,V},prepared_state:X,prepared_energy:E,max_error_RK4:maxErr,rows};
console.log(JSON.stringify(output,null,2));
