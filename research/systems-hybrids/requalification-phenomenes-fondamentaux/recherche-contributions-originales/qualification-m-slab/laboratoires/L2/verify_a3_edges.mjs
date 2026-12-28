// Validate the adapted edge component against the pinned Research A3 source.
// Usage: node verify_a3_edges.mjs /path/to/A3-acquisition/laboratoire.mjs
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {edges,points} from './l2.mjs';
const raw=readFileSync(process.argv[2]);
const expected='caf76e119385e80bb7e028a221def5c3028888c6';
const hash=createHash('sha1').update(Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw])).digest('hex');
if(hash!==expected)throw Error('A3 source blob mismatch; refusing to load');
const s=raw.toString('utf8'),start=s.indexOf('function edges(c,p)'),end=s.indexOf('const satA=',start);
if(start<0||end<0)throw Error('A3 edge extraction anchors');
// Pinned exact source, known reviewed local function only; do not execute A3 campaign.
const original=new Function(s.slice(start,end)+'\nreturn edges;')();
let cases=0;
for(let K=2;K<=12;K++)for(const q of points(K))for(const fixed of [undefined,0,1])for(const upOnly of [false,true]){
 const c={K,fixed,upOnly}; if(JSON.stringify(original(c,q))!==JSON.stringify(edges(c,q)))throw Error('edge mismatch '+JSON.stringify({c,q}));cases++}
console.log(JSON.stringify({sourceGitBlob:hash,edgeComparisons:cases,divergences:0}));
