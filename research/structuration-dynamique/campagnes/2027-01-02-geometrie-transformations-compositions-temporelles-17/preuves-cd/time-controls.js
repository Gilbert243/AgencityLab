// Exact finite-state refinement and RK4 witness for campaign 17 C/D.
// Run: node time-controls.js  (or JS V8; prints JSON)
function assert(c,m){if(!c)throw Error(m)}
function pairWitness(tr, obs, a, c){
 const queue=[[a,c,[]]], seen=new Set();
 while(queue.length){const [u,v,w]=queue.shift(),k=u+','+v;if(seen.has(k))continue;seen.add(k);
 if(obs[u]!==obs[v])return w;
 for(let j=0;j<tr.length;j++){const p=tr[j][u],q=tr[j][v];if((p<0)!==(q<0))return [...w,j];if(p>=0&&q>=0)queue.push([p,q,[...w,j]]);}
 }return null;
}
function refine(tr,obs){
 let cls=obs.slice(), rounds=0; const n=obs.length;
 while(true){let tags=Array.from({length:n},(_,i)=>JSON.stringify([cls[i],...tr.map(t=>t[i]<0?-1:cls[t[i]])]));let u=[...new Set(tags)], nxt=tags.map(x=>u.indexOf(x));let same=true;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if((cls[i]===cls[j])!==(nxt[i]===nxt[j]))same=false;
 if(same)return {cls:nxt,rounds};cls=nxt;rounds++;
 assert(rounds<=n-1,'refinement bound');
 }
}
const n=3;let maps=[];for(let i=-1;i<n;i++)for(let j=-1;j<n;j++)for(let k=-1;k<n;k++)maps.push([i,j,k]);
let finite={systems:0,pairs:0, initiallyEqualButDistinguishable:0, maxRounds:0,maxWitness:0,casesByWitness:{},example:null};
for(let A of maps)for(let C of maps)for(let mask=0;mask<8;mask++){
 const obs=[mask&1,(mask>>1)&1,(mask>>2)&1], tr=[A,C], r=refine(tr,obs);finite.systems++;finite.maxRounds=Math.max(finite.maxRounds,r.rounds);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 const w=pairWitness(tr,obs,i,j); assert((w===null)===(r.cls[i]===r.cls[j]),'quotient mismatch');finite.pairs++;
 if(w!==null){finite.maxWitness=Math.max(finite.maxWitness,w.length);finite.casesByWitness[w.length]=(finite.casesByWitness[w.length]||0)+1;if(obs[i]===obs[j])finite.initiallyEqualButDistinguishable++;if(w.length===2&&!finite.example)finite.example={tr,obs,pair:[i,j],w};}
 }
}
const norm=a=>Math.max(...a.map(Math.abs));
function step(x,r,h){const z=Math.exp(-h), [q,v,i]=x;return [q+(1-z)*v+(1-(1+h)*z)*i+(h-2+(h+2)*z)*r,z*v+h*z*i+(1-(1+h)*z)*r,z*i+(1-z)*r]}
function integrate(rs,h,steps){
 let x=[0,0,0,0,0],maxResidual=0,maxCurrent=0,path=[];const dt=h/steps;
 const F=(x,r)=>{const [q,v,i,U]=x;return [v,i-v,r-i,i*i+v*v-U,(r+v)*i-U]};
 const ad=(x,k,c)=>x.map((y,i)=>y+c*k[i]);
 for(let r of rs){for(let k=0;k<steps;k++){let l1=F(x,r),l2=F(ad(x,l1,dt/2),r),l3=F(ad(x,l2,dt/2),r),l4=F(ad(x,l3,dt),r);x=x.map((y,j)=>y+dt*(l1[j]+2*l2[j]+2*l3[j]+l4[j])/6);
 maxResidual=Math.max(maxResidual,Math.abs((x[1]**2+x[2]**2)/2+x[3]-x[4]));maxCurrent=Math.max(maxCurrent,Math.abs(x[2]));}path.push(x.slice());}
 return {x,path,maxResidual,maxCurrent};
}
function signature2(rs,h){
 let f=[0,0], S=[[0,0],[0,0]];
 for(const r of rs){const d=[h,h*r];for(let i=0;i<2;i++)for(let j=0;j<2;j++)S[i][j]+=f[i]*d[j]+d[i]*d[j]/2;f=f.map((x,j)=>x+d[j]);}
 return {level1:f,area01:(S[0][1]-S[1][0])/2};
}
function closure(h){const z=Math.exp(-h), r=[1,-(1+2*z),2*z+z*z,-z*z];let x=[0,0,0];for(let a of r)x=step(x,a,h);assert(norm(x)<1e-12,'exact formula closure');let s=signature2(r,h),neg=signature2(r.map(a=>-a),h);assert(Math.abs(s.level1[1])<1e-12,'first level');assert(Math.abs(s.area01+h*h*(1-z)**2)<1e-12,'area');assert(Math.abs(neg.area01+s.area01)<1e-12,'sign');return {h,r,x,s,neg};}
let closures=[0.25,0.5,1,2,4].map(closure);
let r=closures[2].r, samples=[];for(let N of [25,50,100,200]){let a=integrate(r,1,N), c=integrate(r.map(x=>-x),1,N);assert(Math.abs(a.x[3]-c.x[3])<1e-12,'thermal parity');assert(a.x[3]>0,'thermal');assert(a.maxCurrent>0.1,'exercise'); assert(norm(a.x.slice(0,3))<2e-6,'RK4 closure');samples.push({stepsPerPulse:N,plus:a,minus:c,terminalDifference:norm(a.x.map((v,j)=>v-c.x[j])),thermalHistoryDelta:Math.max(...a.path.map((v,j)=>Math.abs(v[3]-c.path[j][3])))});}
let order=[];for(let h of [.1,.05,.025,.0125]){let rs=[1,-1],a=[0,0,0],c=[0,0,0];for(let r of rs)a=step(a,r,h);for(let r of rs.slice().reverse())c=step(c,r,h);let diff=a.map((v,j)=>v-c[j]);order.push({h,diff,scaled:diff.map(x=>x/h**2),signature:signature2(rs,h)});}
console.log(JSON.stringify({finite,closures,samples,order},null,2));
