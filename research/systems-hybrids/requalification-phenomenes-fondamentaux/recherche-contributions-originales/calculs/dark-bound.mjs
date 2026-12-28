// Exact bound for dark-port activation in fully connected grounded network.
// R=h+3; modify h−1 predecessor edges by +1, then probe the last by +1.
// T_j tridiagonal with diagonal R+2 and off-diagonal -1.
let rows=[];for(let h=1;h<=20;h++){
 const R=BigInt(h+3);let dm2=1n,dm1=R+2n,det=h===1?1n:dm1;
 for(let j=2;j<=h-1;j++){det=(R+2n)*dm1-dm2;dm2=dm1;dm1=det;}
 let exactPden=R*det,upperPden=R**BigInt(h);
 if(exactPden<upperPden)throw Error('bound');
 // m'_hh=2/R - (T_{h-1}^{-1})_{h-1,h-1}/R = (2 det - det_{h-2})/(R det).
 let prev=h===1?0n:h===2?1n:dm2;
 // for h=1 no predecessor, 2/R exactly; formula with prev=0 consistent.
 let deltaDen=(R*det)*(R*det+2n*det-prev); // p'^2/(1+m'_hh)
 let upperDen=R**BigInt(2*h);
 if(deltaDen<upperDen)throw Error('probe bound');
 rows.push({h,R:Number(R),pNonzero:1/Number(exactPden),delta:1/Number(deltaDen),upper:1/Number(upperDen),deltaDen:deltaDen.toString()});
}
console.log(JSON.stringify(rows,null,2));
