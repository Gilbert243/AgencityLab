function run(){
// Observational-equivalence control: CTMC two visible macrostates, three hidden cycle states.
// V8, deterministic seed. Coupled sample path: exact same macro and hidden-event timestamps.
let seed=20261227;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
const c=.5, rates=[1,3], eps=[.5,.25,.1,.01,.001,.000001],steps=200000;
let t=0,macro=0,states=eps.map(()=>0),entropy=eps.map(()=>0),cws=eps.map(()=>[0,0]),ccws=eps.map(()=>[0,0]),events=[0,0],dwells=[0,0],macroChanges=0;let h=2166136261;
const hash=v=>{h=Math.imul((h^v)>>>0,16777619)>>>0};
for(let i=0;i<steps;i++){
 let r=rates[macro],dt=-Math.log(rnd())/(r+c);t+=dt;dwells[macro]+=dt;
 let uniform=rnd(),flip=uniform<c/(r+c);hash(macro);hash(flip?1:0);hash(Math.round(dt*1e6));
 if(flip){macro=1-macro;macroChanges++;}
 else{events[macro]++;let u=rnd();for(let j=0;j<eps.length;j++){let e=eps[j],cw=u>=e;states[j]=(states[j]+(cw?1:2))%3;entropy[j]+=(cw?1:-1)*Math.log((1-e)/e);(cw?cws:ccws)[j][macro]++;}}
}
const rows=eps.map((e,j)=>({eps:e,stationaryEntropyRate:.5*rates.reduce((sum,r)=>sum+r*(1-2*e)*Math.log((1-e)/e),0),empiricalEntropyRate:entropy[j]/t,clockwise:cws[j],counterclockwise:ccws[j],sameObservationHash:h}));
return {config:{c,rates,eps,steps,seedInitial:20261227},time:t,macroChanges,events,dwells,rows,note:"Coupling exact by construction; hash illustrative, not an independence test. Simulated jump process, not physical measurement."};
}
console.log(JSON.stringify(run(),null,2));
