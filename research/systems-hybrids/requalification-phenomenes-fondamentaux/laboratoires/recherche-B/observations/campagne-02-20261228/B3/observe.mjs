import fs from 'node:fs';import vm from 'node:vm';import zlib from 'node:zlib';import crypto from 'node:crypto';
const src=process.argv[2]||'../../recherche-B-campagne/source/B3-preservation-restauration/b3.mjs';
const source=fs.readFileSync(src,'utf8'), end='console.log(JSON.stringify(qualify(), null, 2));';
if(!source.trimEnd().endsWith(end))throw Error('source');
const ctx=vm.createContext({console});vm.runInContext(source.trimEnd().slice(0,-end.length)+'\nglobalThis.I={valid,key,transitions,functions,targets,disturb,pop};',ctx);
const I=ctx.I;
const funcs=['service','portA','portB','redundant'], levels=['service','joint_original','role_configuration','serial_configuration','full_state'];
let seed=994731;const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;},pick=a=>a[random()%a.length];
const states=[];for(let p=9;p<16;p++)for(let e=0;e<32;e++){let s={p,e,lock:0,free:0,stock:0,allowed:31,repl:0};if(I.valid(s)&&I.functions(s).includes('service'))states.push(s);}
const mask=s=>funcs.reduce((v,f,i)=>I.functions(s).includes(f)?v|1<<i:v,0);
const count=I.pop;
function frontier(start,H,C){
 let layer=new Map([[I.key(start),{s:start,h:0,c:0,path:[]}]]), all=[];
 for(let h=0;h<=H;h++){all.push(...layer.values());if(h===H)break;let next=new Map();
 for(const r of layer.values())for(const t of I.transitions(r.s)){let c=r.c+t.c;if(c>C)continue;let k=I.key(t.s);if(!next.has(k)||next.get(k).c>c)next.set(k,{s:t.s,h:h+1,c,path:[...r.path,t.a]});}
 layer=next;}
 // retain nondominated costs in (h,c) per exact state
 const by=new Map();for(const r of all){let k=I.key(r.s),old=by.get(k)||[];if(!old.some(q=>q.h<=r.h&&q.c<=r.c))by.set(k,[...old,r]);}return [...by.values()].flat();
}
function opts(s,H,C){let f=[null,null,null,null],joint={};for(const r of frontier(s,H,C)){let m=mask(r.s);for(let i=0;i<4;i++)if(m&(1<<i)){if(f[i]===null||r.c<f[i])f[i]=r.c;}for(let q=1;q<16;q++)if((q&m)===q&&(joint[q]===undefined||r.c<joint[q]))joint[q]=r.c;}return {f,joint,mask:f.reduce((v,c,i)=>c===null?v:v|1<<i,0)};}
function dom(a,b){ // same future-window accounting, compare current spend and immediate lost functions, future option cost for all 15 demands
 const x=[a.h,a.c],y=[b.h,b.c];let strict=false;for(let i=0;i<2;i++){if(x[i]>y[i])return false;if(x[i]<y[i])strict=true;}
 if((a.now|b.now)!==a.now)return false;if(a.now!==b.now)strict=true;
 for(let i=1;i<16;i++){const u=a.future.joint[i]??Infinity,v=b.future.joint[i]??Infinity;if(u>v)return false;if(u<v)strict=true;}return strict;
}
function one(id,corpus,s,event,H,C,Htot,Ctot,Hrenew,Crenew){
 const after=I.disturb(s,event),original=mask(s), candidates=[];
 for(const r of frontier(after,H,C)){if(!(mask(r.s)&1))continue;
 const tags=I.targets(r.s,s).filter(t=>levels.includes(t));if((mask(r.s)&original)===original)tags.push('joint_original');
 const future=opts(r.s,Htot-r.h,Ctot-r.c),renew=opts(r.s,Hrenew,Crenew);
 candidates.push({...r,now:mask(r.s),tags,future,renew,material:{installed:count(r.s.e),free:r.s.free,spares:count(r.s.stock),replacements:count(r.s.repl)}});
 }
 const pareto=candidates.filter(a=>!candidates.some(b=>dom(b,a)));
 const groups={};for(const l of levels){const a=candidates.filter(x=>x.tags.includes(l));const cost=a.length?Math.min(...a.map(x=>x.c)):null;
 groups[l]={n:a.length,minCost:cost,minStep:a.length?Math.min(...a.map(x=>x.h)):null,cheapest:a.filter(x=>x.c===cost).map(x=>candidates.indexOf(x)),pareto:pareto.filter(x=>x.tags.includes(l)).map(x=>candidates.indexOf(x))};}
 // Strict evidence that a less exact endpoint provides a future joint option unavailable to EVERY more exact endpoint under same total window.
 let witnesses={};for(const mode of ['future','renew'])for(const level of levels.slice(1)){let exact=candidates.filter(x=>x.tags.includes(level));if(!exact.length)continue;
 for(const partial of candidates){if(partial.tags.includes(level))continue;for(let q=1;q<16;q++)if(partial[mode].joint[q]!==undefined&&exact.every(x=>x[mode].joint[q]===undefined)){
 let key=mode+':'+level;if(!witnesses[key])witnesses[key]={partial:candidates.indexOf(partial),demand:q,exact_count:exact.length};}}
 }
 return {id,corpus,initial:s,event,after,H,C,Htot,Ctot,Hrenew,Crenew,original,candidates,groups,pareto:pareto.map(x=>candidates.indexOf(x)),witnesses};
}
const rows=[];
for(const [corpus,n] of [['development',400],['holdout',240]])for(let j=0;j<n;j++){
 const base=pick(states), s={...base,free:pick([0,1,2]),stock:pick([0,2,4,6]),lock:base.e&random(),repl:base.p&pick([0,2,4,6]),allowed:base.e|(random()&31)};
 const present=[1,2].filter(x=>s.p&(1<<x));const event={salvage:!!(random()&1),extra:pick([0,0,1]),sever:[random()%5],remove:[]};
 if(present.length&&(corpus==='holdout'||random()%3===0))event.remove=[pick(present)];
 if(corpus==='holdout')event.allowed=s.allowed&~(1<<(random()%5));
 const H=pick([3,4,5]),C=pick([3,4,6]),Htot=H+pick([1,2,3]),Ctot=C+pick([1,2,3]);const Hrenew=2,Crenew=2;
 rows.push(one(corpus+':'+j,corpus,s,event,H,C,Htot,Ctot,Hrenew,Crenew));
}
fs.writeFileSync('raw.jsonl.gz',zlib.gzipSync(rows.map(r=>JSON.stringify(r)).join('\n')+'\n',{level:9}));
const summary={source_sha256:crypto.createHash('sha256').update(source).digest('hex'),seed:994731,counts:{}};
for(const corpus of ['development','holdout']){let rs=rows.filter(r=>r.corpus===corpus);let m={rows:rs.length,candidates:rs.reduce((a,r)=>a+r.candidates.length,0),pareto:rs.reduce((a,r)=>a+r.pareto.length,0),initial_loss:rs.filter(r=>!(mask(r.after)&1)).length,restorable:rs.filter(r=>r.candidates.length).length,levels:{},strict_witnesses:{},gap:{},counterexamples:{}};
 for(const l of levels){m.levels[l]=rs.filter(r=>r.groups[l].n).length;m.gap[l]=rs.filter(r=>r.groups[l].n&&r.groups.service.minCost<r.groups[l].minCost).length;}
 for(const mode of ['future','renew'])for(const l of levels.slice(1)){let k=mode+':'+l,hit=rs.filter(r=>r.witnesses[k]);m.strict_witnesses[k]={count:hit.length,first:hit[0]?.id??null};}
 for(const l of levels.slice(1)){let hit=rs.filter(r=>r.groups[l].n&&r.candidates.some(x=>!x.tags.includes(l))&&!r.witnesses['future:'+l]);m.counterexamples[l]={count:hit.length,first:hit[0]?.id??null};}
 summary.counts[corpus]=m;}
fs.writeFileSync('resultats.json',JSON.stringify(summary,null,2)+'\n');console.log(JSON.stringify(summary,null,2));
