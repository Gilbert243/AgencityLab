let err=0,min=Infinity,max=0;
for(let i=1;i<=1000;i++){
 let F1=1+(i%13)/13,F2=.5+(i%17)/17,a=(i%29)/29,d=(i%31)/31,
 J1=F1*a,J2=F2*d,m=1+(i%7)/7,mean=(J1+J2)/(F1+F2),
 lhs=.5/m*(J1*J1/F1+J2*J2/F2-(J1+J2)**2/(F1+F2)),
 rhs=.5/m*(F1*(a-mean)**2+F2*(d-mean)**2);
 err+=Math.abs(lhs-rhs)>1e-12?1:0;
 min=Math.min(min,lhs);max=Math.max(max,Math.abs(lhs-rhs));
}
let q=J=>2-J.reduce((s,x)=>s+x-x*x/2,0);
console.log({tests:1000,err,min,max,A:q([.5,.5]),B:q([.9,.1]),defect:q([.9,.1])-q([.5,.5])});
