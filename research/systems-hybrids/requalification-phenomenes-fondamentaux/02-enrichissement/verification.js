// Deterministic checks for two already-known mechanisms.
// No measurements. 6-state CTMC: visible symmetric jump, hidden cycle rate depends on visible.
function ctmc(scale, backwardRatio) {
  const n=6, Q=Array.from({length:n},()=>Array(n).fill(0));
  const id=(v,h)=>v*3+h;
  for(let v=0;v<2;v++)for(let h=0;h<3;h++){
    const i=id(v,h); Q[i][id(1-v,h)]=1; 
    const forward=scale*(1+v), backward=forward*backwardRatio;
    Q[i][id(v,(h+1)%3)]=forward;Q[i][id(v,(h+2)%3)]=backward;
    Q[i][i]=-Q[i].reduce((a,b)=>a+b,0);
  }
  let row=0,col=0,lump=0,sigma=0;
  for(let i=0;i<n;i++){
    row=Math.max(row,Math.abs(Q[i].reduce((a,b)=>a+b,0)));
    col=Math.max(col,Math.abs(Q.reduce((s,r)=>s+r[i]/n,0)));
    const v=Math.floor(i/3);
    const flow=Q[i].slice(3*(1-v),3*(2-v)).reduce((a,b)=>a+b,0);
    lump=Math.max(lump,Math.abs(flow-1));
    for(let j=i+1;j<n;j++)if(Q[i][j]>0&&Q[j][i]>0){const x=Q[i][j]/n,y=Q[j][i]/n;sigma+=(x-y)*Math.log(x/y);}
  }
  const expected=1.5*scale*(1-backwardRatio)*Math.log(1/backwardRatio);
  return {scale,backwardRatio,row,col,lump,sigma,expected,absError:Math.abs(sigma-expected)};
}
function perm(x){if(!x.length)return [[]];return x.flatMap((v,i)=>perm(x.filter((_,j)=>i!==j)).map(p=>[v,...p]));}
function f(x,sign) {
  const bits=Array.from({length:3},(_,i)=>(x>>i)&1);
  return 3*bits[0]+3*bits[1]+bits[2]+sign*((bits.reduce((s,v)=>s+v,0)%2)?-1:1);
}
function walsh(sign){
  return Array.from({length:8},(_,m)=>Array.from({length:8},(_,x)=>f(x,sign)*((-1)**(Array.from({length:3},(_,i)=>((m&x)>>i)&1).reduce((a,b)=>a+b,0)))).reduce((a,b)=>a+b,0));
}
function paths(sign){return perm([0,1,2]).filter(p=>{let x=0;for(const i of p){let y=x|(1<<i);if(f(y,sign)<=f(x,sign))return false;x=y;}return true;});}
const rows=[];for(const s of [1,2,10,100])for(const r of [1,.5,.1,.01]) rows.push(ctmc(s,r));
const ap=walsh(1),am=walsh(-1),pp=paths(1),pm=paths(-1);
const res={CTMC:{cases:rows.length,rows,maxError:Math.max(...rows.map(r=>r.absError)),maxLump:Math.max(...rows.map(r=>r.lump)),maxStationarityResidual:Math.max(...rows.map(r=>r.col))},epistasis:{declaredRepresentation:"f=1+epsilon*g",scaledWalshNumeratorsPlus:ap,scaledWalshNumeratorsMinus:am,equalLowOrder:ap.slice(0,7).every((v,i)=>v===am[i]),plusPaths:pp.map(p=>p.map(i=>i+1)),minusPaths:pm.map(p=>p.map(i=>i+1)),overlap:pp.filter(p=>pm.some(q=>q.join()==p.join())).length,permutationsChecked:12,uniformDistanceInEpsilonUnits:Math.max(...Array.from({length:8},(_,x)=>Math.abs(f(x,1)-f(x,-1))))}};
console.log(JSON.stringify(res,null,2));