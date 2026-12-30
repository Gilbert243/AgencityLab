// H02 transposition: conditional calculations, not physical measurements.
// Run: node h02-conditional.js
const tauS=2300,tauW=28.8,period=9.6; // published approximate dwell scales (ns)
const intervals=Array.from({length:10},(_,i)=>period*(i+1));
const scores=(s,r,w1=1,w2=1)=>{
  const result={};
  // Enumerate actual two interval flip paths, starting X1=X2=+1.
  // Symmetric channel gives identical accuracy for every starting pair.
  for(const p of [[1,1],[2,2],[1,2],[2,1]]){
    let acc=0,probTotal=0;
    for(let e=0;e<16;e++){
      const f=Array.from({length:4},(_,j)=>(e>>j)&1?-1:1);
      let prob=1;
      for(let t=0;t<2;t++)for(let j=0;j<2;j++){
        const rho=p[t]===j+1?s:r;
        prob*= (1+rho*f[t*2+j])/2;
      }
      probTotal+=prob;
      acc+=prob*(w1*Number(f[0]===1)+w2*Number(f[1]*f[3]===1))/(w1+w2);
    }
    if(Math.abs(probTotal-1)>1e-12)throw Error('normalization');
    result[p.join('')]=acc;
  }
  const exp={'11':.5+(w1*s+w2*r*r)/(2*(w1+w2)),
    '22':.5+(w1*r+w2*s*s)/(2*(w1+w2)),
    '12':.5+(w1*s+w2*r*s)/(2*(w1+w2)),
    '21':.5+(w1*r+w2*r*s)/(2*(w1+w2))};
  for(const k of Object.keys(exp))if(Math.abs(exp[k]-result[k])>1e-12)throw Error('mismatch '+k);
  return result;
};
const profile = intervals.map(T=>{
 const m=Math.round(T/period),s=Math.exp(-2*T/tauS),r=Math.exp(-2*T/tauW);
 const c=scores(s,r),gain=c['12']-Math.max(c['11'],c['22']);
 const sd=(2*Math.exp(-period/tauS)-1)**m,rd=(2*Math.exp(-period/tauW)-1)**m;
 const d=scores(sd,rd),gd=d['12']-Math.max(d['11'],d['22']);
 const g=(2+s+s*s)/4;
 for(const a of [.4,.6,.8,1,1.2]){
   const z=scores(s,r,a,1);
   if(Math.abs(z['12']-z['22'])>1e-12&&Math.sign(z['12']-z['22'])!==Math.sign(a-s))throw Error('threshold');
 }
 return {T_ns:T,s,r,continuous_scores:c,gain_equal_weights:gain,
   conditionalDualStrong:g,conditionalDualStrongMinusSwitch:g-c['12'],
   sd,rd,discrete_scores:d,discreteGain:gd};
});
console.log(JSON.stringify({method:"Analytic plug-in approximations, enumeration of 16 flip paths per schedule; no data fitting or physical measurements",source:"https://arxiv.org/pdf/2509.13458 (Fig. 5–6/§III.2)",verification:{intervals:10,schemes_per_interval_per_model:4,models:2,additional_weight_values:5,enumerated_scheduled_channels:280,flip_paths_per_channel:16,comparisons:280},profile},null,2));
