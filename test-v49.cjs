const assert=require('node:assert/strict'),fs=require('fs');
let t=fs.readFileSync(__dirname+'/template.html','utf8'),a=t.indexOf('function impactStyle'),b=t.indexOf('function paintImpact',a),f=new Function(t.slice(a,b)+';return impactStyle')();
for(let kind of ['guard','archer','giant','tower','cannon'])for(let ko of [true,false])for(let friend of [true,false]){let q=f(kind,ko,friend);assert(q.count<=7&&q.count>=3);assert(q.life>0&&q.life<=.72);assert(q.spread<=.8);if(ko&&friend)assert.equal(q.trail,'debris')}
assert.equal(f('cannon',false,false).trail,'smoke');assert.equal(f('giant',false,true).trail,'dust');assert.equal(f('archer',false,true).trail,'sparks');assert.equal(f('tower',false,false).trail,'sparks');assert.equal(f('guard',false,true).trail,'slash');
assert(t.includes("battle.rules===3&&['battle','defense'].includes(mode)"));assert(t.includes("else if(['battle','defense'].includes(mode))for(let e of battle.events||[])"));
console.log('PASS 20 impact styles; effects restricted to active combat, reduced motion retained');
