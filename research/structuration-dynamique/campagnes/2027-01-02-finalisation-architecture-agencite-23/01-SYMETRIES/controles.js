"use strict";
// C23 E7: exact finite checks, no measurements, no fitted constants.
function run(){
 const fail=(ok,msg)=>{if(!ok)throw Error(msg)};
 const mm=(x,y)=>x.map((r,i)=>y[0].map((_,j)=>r.reduce((s,v,k)=>s+v*y[k][j],0)));
 const tr=x=>x[0].map((_,i)=>x.map(r=>r[i]));
 const sub=(x,y)=>x.map((r,i)=>r.map((v,j)=>v-y[i][j]));
 const neg=x=>x.map(r=>r.map(v=>-v));
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 const vec=(T,x)=>mm(T,x.map(v=>[v])).map(r=>r[0]);
 const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
 const P=[[2,0],[0,6]],Q=[[4,1],[1,4]],I=[[1,0],[0,1]];
 // P,Q scaled by 8. The commutator numerator is 4J.
 const C=sub(mm(P,Q),mm(Q,P)),J=C.map(r=>r.map(v=>v/4));
 fail(eq(mm(J,J),neg(I)),"J^2");
 let transforms=0,comparisons=0,detNegative=0,labelExchanges=0;
 const vals=[-2,-1,0,1,2],vectors=[];
 for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)vectors.push([x,y]);
 for(const p of vals)for(const q of vals)for(const r of vals)for(const s of vals){
   const det=p*s-q*r;if(Math.abs(det)!==1)continue;
   const T=[[p,q],[r,s]],V=[[s/det,-q/det],[-r/det,p/det]];
   fail(eq(mm(T,V),I),"inverse");
   const gp=mm(tr(V),V),pp=mm(mm(T,P),V),qp=mm(mm(T,Q),V);
   const cp=sub(mm(pp,qp),mm(qp,pp)),jp=cp.map(row=>row.map(v=>v/4));
   fail(eq(jp,mm(mm(T,J),V)),"J covariance");
   fail(eq(mm(tr(jp),gp),neg(mm(gp,jp))),"G skew");
   fail(eq(mm(jp,jp),neg(I)),"complex square");
   fail(eq(mm(mm(tr(jp),gp),jp),gp),"isometry");
   fail(eq(sub(mm(qp,pp),mm(pp,qp)),neg(cp)),"label exchange conjugates");
   transforms++;if(det<0)detNegative++;labelExchanges++;
   for(const x of vectors)for(const y of vectors){
     const X=vec(T,x),Y=vec(T,y);
     fail(dot(X,vec(gp,Y))===dot(x,y),"real invariance");
     fail(dot(vec(jp,X),vec(gp,Y))===dot(vec(J,x),y),"imag invariance");
     comparisons++;
   }
 }
 // Relations on two binary ports, 4 outcomes. Equal marginals may mask contextual capacity.
 const marg=m=>[0,1].map(axis=>[0,1].map(v=>[0,1,2,3].some(i=>(m&(1<<i))&&((axis===0?i>>1:i&1)===v))));
 let pairs=0,marginEqual=0,marginEqualDistinct=0,contextChecks=0,contextDistinguishes=0;
 for(let x=0;x<16;x++)for(let y=0;y<16;y++){
   pairs++;let differ=false;
   for(let c=0;c<16;c++){contextChecks++;if(Boolean(x&c)!==Boolean(y&c))differ=true}
   fail(differ===(x!==y),"contextual equivalence with arbitrary singleton contexts");
   if(JSON.stringify(marg(x))===JSON.stringify(marg(y))){
     marginEqual++;if(x!==y){marginEqualDistinct++;if(differ)contextDistinguishes++}
   }
 }
 // Car: m=1000kg, accel ±0.01m/s2, T=1800s, two 900s segments. Exact integers:
 // integer velocity and position in mm; acceleration mm/s2, F newton;
 // kinetic, gravitational potential and work numerators in J*2000.
 function drive(sign,gravity){
   let x=0,v=0,wpos=0,wneg=0,energyChecks=0,peak=0,maxF=0,samples=[];
   for(let t=0;t<1800;t++){
     const a=sign*(t<900?10:-10),F=a+gravity;
     const ke0=v*v,dx=v+a/2;
     x+=dx;v+=a;
     const W=2*F*dx,dU=2*gravity*dx,dK=v*v-ke0;
     fail(W===dK+dU,"mechanical balance");
     if(W>=0)wpos+=W;else wneg+=W;
     maxF=Math.max(maxF,Math.abs(F));peak=Math.max(peak,v*v);
     energyChecks++;
     if(t===899||t===1799)samples.push({t:t+1,x_m:x/1000,v_m_s:v/1000,kinetic_J:v*v/2000});
   }
   return {sign,gravity_mm_s2:gravity,samples,peak_K_J:peak/2000,max_abs_F_N:maxF,positive_work_J:wpos/2000,negative_work_J:wneg/2000,net_work_J:(wpos+wneg)/2000,energyChecks};
 }
 const flatA=drive(1,0),flatB=drive(-1,0),gradeA=drive(1,5),gradeB=drive(-1,5),mirroredGrade=drive(-1,-5);
 for(const [a,z] of [[flatA,flatB],[gradeA,mirroredGrade]]){
   fail(a.positive_work_J===z.positive_work_J&&a.negative_work_J===z.negative_work_J,"mirror costs");
   fail(a.samples.every((r,i)=>r.x_m===-z.samples[i].x_m&&r.v_m_s===-z.samples[i].v_m_s&&r.kinetic_J===z.samples[i].kinetic_J),"mirror trajectory");
 }
 fail(gradeA.peak_K_J===gradeB.peak_K_J&&gradeA.positive_work_J>50000&&gradeB.positive_work_J<=50000,"fixed-slope budget distinction");
 return {geometry:{transforms,detNegative,comparisons,labelExchanges,arithmetic:"exact integer; P,Q numerator scale 8",J},ports:{pairs,marginEqual,marginEqualDistinct,contextChecks,contextDistinguishes,witness:{relation1:[0,3],relation2:[1,2],context:[0,3]}},mechanical:{flatA,flatB,gradeA,gradeB,mirroredGrade,budget_J:50000,totalBalanceChecks:9000,classification:"ideal imposed trajectory; positive mechanical work budget, not measured fuel/electrical energy"}};
}

if(typeof module!=="undefined" && require.main===module) console.log(JSON.stringify(run(),null,2));
