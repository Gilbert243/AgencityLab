// DMF-03 follow-up arithmetic; deterministic, no physical data, no dependencies
// Run node verification.js. r is squared tail-to-head gain, s squared forward gain.
function score(q,s,r,H,N1=1,N2=1) {
  const S1=q/(1-s*r),S2=s*S1;
  let C=0,imp=q;
  for(let j=0;j<H;j++){
    C+=imp/(j%2===0?N1+S1:N2+S2);
    imp*=j%2===0?s:r;
  }
  return C;
}
const cases=[];
for(let H=1;H<=8;H++){
  let best={v:-1,r:0};
  for(let k=0;k<=10000;k++){
    const r=.5*k/10000,v=score(.75,.5,r,H);
    if(v>best.v)best={v,r};
  }
  cases.push({H,open:score(.75,.5,0,H),cycle:score(.75,.5,.5,H),best});
}
// Same innovation covariance .5I in raw coordinates, outside matched stationary noise contract.
const sameNoise=[];
for(let H=1;H<=6;H++)sameNoise.push({H,open:score(.75,.5,0,H,.5,.75),cycle:score(.75,.5,.5,H,1,1)});
const crossing=[];
for(const q of [.01,.1,.25,.5,.75,1,2,4,10])for(const s of [.1,.25,.5,.75,.9]){
  let H=1;
  while(H<=1000&&score(q,s,s,H)<=score(q,s,0,H))H++;
  crossing.push({q,s,H});
}
const witness={r:.4,Q:.75*1.5/(1-.5*.4),H3:score(.75,.5,.4,3)};
if(!(witness.H3>cases[2].cycle && cases[1].open>cases[1].cycle))throw Error("failed comparison");
console.log(JSON.stringify({cases,sameNoise,crossing,witness},null,2));