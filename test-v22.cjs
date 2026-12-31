const assert=require('node:assert/strict'),fs=require('fs'),G=require('./engine.js');
const template=fs.readFileSync(__dirname+'/template.html','utf8'),atlas=require('./sprites-v17.json');
const f=template.match(/function spriteFor\(b\)\{.*?\}\n/)[0],spriteFor=new Function(f+'; return spriteFor')();
const all=new Set();
for(let i=1;i<=2000;i++){
 let b={id:i,type:'house',x:3+i%18,y:3+(i*3)%18,lv:1},before=JSON.stringify(b);const s=spriteFor(b);assert.ok(atlas[s]);assert.equal(JSON.stringify(b),before);all.add(s);
 b.lv=2;assert.equal(spriteFor(b),s+'2');assert.ok(atlas[s+'2']);
 b.x+=1;b.y-=1;assert.equal(spriteFor(b),s+'2');
}
assert.equal(all.size,3);assert.equal(spriteFor({id:1,type:'store',lv:1}),'store_graner');
for(let type of Object.keys(G.DEF))for(let lv=1;lv<=6;lv++){let b={type,id:17,lv};assert.ok(atlas[spriteFor(b)],type+' '+lv)}
console.log('PASS 2,000 houses: visuals stable through location and upgrade; three silhouettes; all buildings have valid art')
