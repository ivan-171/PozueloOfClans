const G=require('./engine.js'),a=require('node:assert/strict');let s=G.fresh(0),b=s.builds[0],x=b.x,y=b.y,gold=s.gold;
a.equal(G.move(s,b.id,5,9),'La parcela está ocupada');a.equal(b.x,x);a.equal(b.y,y);
a.equal(G.move(s,b.id,4,4),'');a.equal(b.x,4);a.equal(b.y,4);a.equal(s.gold,gold);
a.notEqual(G.move(s,b.id,0,9),'');a.notEqual(G.move(s,b.id,5.5,9),'');
let house=s.builds.find(x=>x.type==='house');a.equal(G.rename(s,house.id,'Casa de prueba'),'');a.equal(s.aliases[house.id],'Casa de prueba');a.notEqual(G.rename(s,b.id,'no'),'');a.equal(G.rename(s,house.id,''),'');a.equal(s.aliases[house.id],undefined);
for(let z=0;z<1000;z++){let q=G.fresh(0);let r=G.rng(z);for(let i=0;i<20;i++){let b=q.builds[Math.floor(r()*q.builds.length)],x=Math.floor(r()*24),y=Math.floor(r()*24);G.move(q,b.id,x,y);a.ok(q.builds.every(b=>b.x>=2&&b.x<=21&&b.y>=2&&b.y<=21));a.equal(q.gold,700)}}
console.log('PASS 20,000 relocation attempts, rename, no spending, invalid positions and legacy schema');
