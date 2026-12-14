import assert from 'node:assert/strict';
import fs from 'node:fs';
import {summarize,endpoint,cellBounds} from './site/math.mjs';
const data=JSON.parse(fs.readFileSync('site/data.json'));
assert.deepEqual(data.datasets,JSON.parse(fs.readFileSync('analysis/results.json')).datasets);
let checked=0;
for(const transition of data.transitions){
 const s=summarize(transition.matrix),d=data.datasets[transition.threat];
 assert.equal(s.n,transition.participants);
 const cell=network=>d.cells.find(c=>c.network===network&&c.transaction===transition.transaction&&c.password===transition.password&&c.timer===transition.timer);
 for(const [counts,c] of [[s.reference,cell('EmpNetwork')],[s.target,cell(transition.target)]])assert.deepEqual(counts,[c.inadequate,c.adequate,c.excessive,c.unknown]);
 for(const name of ['lower','upper']){
  const m=endpoint(transition.matrix,name);let n=0,num=0;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){n+=m[i][j];num+=m[i][j]*((j===0?1:0)-(i===0?1:0));}
  assert.equal(n,s.n);if(n)assert.equal(num/n,s[name]);
 }
 checked++;
}
for(const [threat,d] of Object.entries(data.datasets))for(const c of d.contrasts){
 const rows=data.transitions.filter(t=>t.threat===threat&&t.target===c.network).map(t=>summarize(t.matrix));
 const n=rows.reduce((a,s)=>a+s.n,0);
 for(const name of ['lower','upper'])assert.ok(Math.abs(rows.reduce((a,s)=>a+s[name]*s.n,0)/n-c.inadequacy[name])<1e-12);
}
assert.equal(summarize(Array.from({length:4},()=>[0,0,0,0])).lower,null);
assert.equal(cellBounds({total:0}),null);
console.log(`${checked} matched matrices, all64cell margins, all12 aggregate bound endpoints and empty-cell guards passed.`);
