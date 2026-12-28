// Usage: node mutations-a4.mjs < ../../dot/A4-information-memoire/a4-causal-oracle.mjs
// Mutates the real historical source in memory, no repository mutation.
import {readFileSync} from 'node:fs';
const src=readFileSync(0,'utf8');
const specs=[
  [
    "AND-to-OR",
    "if(child===null){ok=false;break;}",
    "if(child===null){continue;}"
  ],
  [
    "budget-free",
    "action.cost>abstractBudget||",
    "false||"
  ],
  [
    "history-code-identity",
    "w.h%(2**settings.historyBits)+observeInitial(w)",
    "w.h+observeInitial(w)"
  ],
  [
    "chance-renormalized",
    "denominator:initial.length,visits",
    "denominator:Math.max(1,optimize(initial,settings.steps,settings.abstractBudget,settings.historyReads,settings.materialReads)),visits"
  ],
  [
    "cutoff-to-NO",
    "if(visits>=maxVisits)return 'UNKNOWN';",
    "if(visits>=maxVisits)return 'NO';"
  ],
  [
    "continuous-ignored",
    "if(settings.continuous&&!admissible(model,next))return null;",
    "if(false)return null;"
  ],
  [
    "material-precision-ignored",
    "obs:'p:'+(world.p%(2**settings.sensorBits))",
    "obs:'p:'+world.p"
  ],
  [
    "movement-observation-leak",
    "obs:settings.visibleQ?'q:'+q:'move'",
    "obs:'q:'+q"
  ],
  [
    "stop-ignores-old",
    "return admissible(model,world)&&model.goal[world.p][world.q];",
    "return model.goal[world.p][world.q];"
  ]
];
let baseline=0;
new Function('console',src)({log:()=>{baseline++;}});
if(baseline!==1)throw Error('baseline did not finish');
const result=[];
for(const [name,from,to] of specs){
 if(!src.includes(from))throw Error('mutation target missing '+name);
 let caught=null;
 try{new Function('console',src.replace(from,to))({log:()=>{}});}
 catch(e){caught=String(e.message||e);}
 if(caught===null)throw Error('undetected mutation '+name);
 // Do not count syntax errors as evidence that semantic control detects mutation.
 if(!/mismatch|divergence|replay failed/.test(caught))throw Error('unexpected mutation failure '+name+' '+caught);
 result.push({name,caught});
}
console.log(JSON.stringify({baseline:'PASS',n:specs.length,result},null,2));
