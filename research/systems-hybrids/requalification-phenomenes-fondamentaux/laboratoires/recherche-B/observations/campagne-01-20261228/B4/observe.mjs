import fs from 'node:fs';
import vm from 'node:vm';
import crypto from 'node:crypto';
const BASE = process.argv[2] || '../source/B4-predictibilite-information/b4.mjs';
const source=fs.readFileSync(BASE,'utf8');
const ending='console.log(JSON.stringify(qualify(), null, 2));';
if(!source.trimEnd().endsWith(ending)) throw Error('qualified source changed');
// Load the qualified functions verbatim; omit only its historical output entry point.
const context=vm.createContext({});
vm.runInContext(source.slice(0, source.lastIndexOf(ending)) +
'\nglobalThis.engine={robust,offline,checkCertificate,predict,initialActions,observation,obsCost};',context);
const e=context.engine;
const P=JSON.parse(fs.readFileSync('PROTOCOLE.json','utf8'));
const out=fs.openSync('raw.jsonl','w');
let n=0;
let failures=0;
for(const context of P.contexts) for(const resource of P.resources)
for(const known of P.known) for(const reversible of P.reversible) for(const wait of P.wait)
for(const [kind,width] of P.sensors) for(const O of P.O){
 const c={worlds:context.worlds,demands:context.demands,...resource,known,reversible,wait,O};
 const f=e.robust(c,kind,width), off=e.offline(c), cert=e.checkCertificate(c,kind,width,f);
 let predictions=[],unknown=null;
 if(f.status!=='OBSERVATION_INADMISSIBLE'){
   for(const a of e.initialActions(c)){
    const r=e.predict(c,kind,width,a);
    const cells=r.rows.map(t=>[t.observation,t.d,t.certified,t.naive]);
    predictions.push({a,cells,claims:r.claims,abstentions:r.abstentions,naiveFalse:r.naiveFalse,falseCertificates:r.falseCertificates});
    if(r.falseCertificates) failures++;
   }
   if(f.checks>0) {
    const lim=e.robust(c,kind,width,Math.floor(f.checks/2));
    unknown=lim.status;
    if(unknown!=='UNKNOWN') failures++;
   }
 }
 if(cert?.fail || (cert&&!off.uniform)) failures++;
 const row={id:n++,ctx:context.id,resource,known,reversible,wait,kind,width,O,status:f.status,off:off.uniform,checks:f.checks,cost:f.cost,cert:f.certificate,certReplay:cert,predictions,unknown};
 fs.writeSync(out,JSON.stringify(row)+'\n');
}
fs.closeSync(out);
console.log(JSON.stringify({rows:n,failures,engineSHA256:crypto.createHash('sha256').update(source).digest('hex')}));
