const assert=require('node:assert/strict'),fs=require('fs'),G=require('./engine.js');let s=fs.readFileSync(__dirname+'/template.html','utf8'),a=s.indexOf('function depthTreeOpacity'),b=s.indexOf('function treeGroundShadow',a),f=new Function(s.slice(a,b)+';return depthTreeOpacity')();
assert.equal(f({x:8,y:8},1,[{x:7,y:7}]),.38);assert.equal(f({x:6,y:6},1,[{x:7,y:7}]),1);assert.equal(f({x:20,y:2},1,[{x:7,y:7}]),1);assert.equal(f({x:8,y:8},1,[]),1);
let n=0;
for(let seed=0;seed<5000;seed++){let rng=G.rng(seed),t={x:rng()*24,y:rng()*24},scale=.8+rng()*1.1,subjects=Array.from({length:1+seed%25},()=>({x:rng()*24,y:rng()*24})),old=JSON.stringify([t,subjects]),v=f(t,scale,subjects);assert(v>=.38-1e-8&&v<=1);assert.equal(JSON.stringify([t,subjects]),old);let hit=subjects.some(u=>t.x+t.y>=u.x+u.y&&t.x+t.y-u.x-u.y<=5.2*scale&&Math.abs(t.x-t.y-u.x+u.y)<=1.65*scale+.4);assert.equal(v<1,hit);n++}
console.log('PASS',n,'depth occlusion traces with no changes to world or combat');
