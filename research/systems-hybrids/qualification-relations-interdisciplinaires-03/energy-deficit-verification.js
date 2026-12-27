'use strict';
let sequences=0,checks=0;
function bound(w,lambda){let cap=0;for(let i=0;i<w.length;i++){let s=0,p=1;for(let j=i;j<w.length;j++){p*=lambda;s-=w[j]/p;cap=Math.max(cap,s);}}return cap}
function sim(w,lambda,C){let e=C;for(const v of w){e=Math.min(C,lambda*e+v);if(e < -1e-9)return false;}return true}
for(let n=1;n<=6;n++)for(let z=0;z<5**n;z++){let k=z,w=[];for(let j=0;j<n;j++){w.push(k%5-2);k=Math.floor(k/5);}sequences++;for(const lambda of [.5,.75,1]){let c=bound(w,lambda);for(const C of [0,.1,1,2,3,5,10,c,Math.max(0,c-1e-5),c+1e-5]){let p=sim(w,lambda,C),q=C+1e-9>=c;if(p!==q)throw Error(JSON.stringify({w,lambda,c,C,p,q}));checks++;}}}
console.log(JSON.stringify({sequences,checks,examples:[[2,-1,-1],[0,0,0],[-1,-1,2],[1,-1,1,-1],[1,1,-1,-1]].map(w=>({w,c:[1,.75,.5].map(lambda=>bound(w,lambda))}))},null,2));
