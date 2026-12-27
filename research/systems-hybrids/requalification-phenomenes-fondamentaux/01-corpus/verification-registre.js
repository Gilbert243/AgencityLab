#!/usr/bin/env node
// Vérification structurelle du registre, pas expérience scientifique.
const fs=require("node:fs"), p=require("node:path");
function qualify(observed, prospective, prior, report) {
  const idsOf = x => Array.from(x.matchAll(/^\| ([OFR]\d{2}) \|/gm), m => m[1]);
  const rows = [...report.matchAll(/^\| ([OFR]\d{2}) \| (G\d{2}) \| ([A-Z]+)\/([^|]+?) \| ([^|]+?) \|/gm)].map(m => ({id:m[1],group:m[2],oldClass:m[3],oldStatus:m[4],status:m[5]}));
  const original = [...idsOf(observed), ...idsOf(prospective)];
  const old = Object.fromEntries([...prior.matchAll(/^\| ([OFR]\d{2}) \| ([A-Z]+) \| ([^|]+?) \|/gm)].map(m=>[m[1],{oldClass:m[2],oldStatus:m[3]}]));
  const source = new Set(original);
  const counts = key => Object.fromEntries([...new Set(rows.map(r => r[key]))].sort().map(v => [v,rows.filter(r=>r[key]===v).length]));
  const ids=rows.map(r=>r.id);
  return {sources:source.size,observed:idsOf(observed).length,prospective:idsOf(prospective).length,historical_rows:Object.keys(old).length,alias:old.R01?"R01 = O33":"MISSING",rows:rows.length,unique:new Set(ids).size,missing:[...source].filter(x=>!ids.includes(x)),extra:ids.filter(x=>!source.has(x)),duplicates:ids.filter((x,i)=>ids.indexOf(x)!==i),historical_mismatch:rows.filter(r=>old[r.id]?.oldClass!==r.oldClass||old[r.id]?.oldStatus!==r.oldStatus).map(r=>r.id),historical_status:counts("oldStatus"),status:counts("status"),groups:counts("group")};
}
const root=p.resolve(__dirname,"../../recensement-phenomenes-2026-12-27"),read=(f)=>fs.readFileSync(p.join(root,f),"utf8");
const out=qualify(read("01-PHENOMENES-OBSERVES.md"),read("02-JERPAT-PHENOMENES-POSSIBLES.md"),read("03-CONTRE-EXPERTISE-REGISTRE.md"),fs.readFileSync(p.join(__dirname,"REGISTRE-65.md"),"utf8"));
console.log(JSON.stringify(out,null,2));
if(out.unique!==65||out.missing.length||out.extra.length||out.duplicates.length||out.historical_mismatch.length)process.exitCode=1;
