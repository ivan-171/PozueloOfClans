const assert=require('node:assert/strict'),fs=require('fs'),G=require('./engine.js');
const t=fs.readFileSync(__dirname+'/template.html','utf8'),a=t.indexOf('function ruinArt'),b=t.indexOf('function building',a),f=new Function(t.slice(a,b)+';return ruinArt')(),art=JSON.parse(fs.readFileSync(__dirname+'/sprites-v17.json')),m=JSON.parse(fs.readFileSync(__dirname+'/hit-masks.json'));
let distinct=new Set;
for(const k of Object.keys(G.DEF)){let v=f(k);assert(art[v].startsWith('data:image/webp;base64,'));assert(m[v].length===32&&m[v].some(Boolean));distinct.add(v)}
assert.equal(distinct.size,6);assert.equal(f('farm'),'ruin_field');assert.equal(f('well'),'ruin_well');assert.equal(f('cannon'),'ruin_cannon');assert.equal(f('wall'),'ruin_wall');assert.equal(f('tower'),'ruin_stone');assert.equal(f('house'),'ruin_adobe');console.log('PASS',Object.keys(G.DEF).length,'building types, six distinct ruin assets');
