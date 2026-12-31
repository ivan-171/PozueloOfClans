const G=require('./engine.js'),A=require('node:assert/strict');
let results=[];
for(let tier=1;tier<=6;tier++){let wins=0,three=0,stars=0;for(let i=0;i<200;i++){let p=G.fresh(0),b=G.begin(G.rival(p,Math.imul(i+tier*1000,2654435761)>>>0,tier),p.army);let j=0;for(let k in b.reserve)while(b.reserve[k])G.deploy(b,k,3,7+j++%10);for(let t=0;t<480&&!b.finished;t++){G.step(b);for(let u of b.units)A.ok(u.hp>=0);for(let u of b.enemy.builds)A.ok(u.hp>=0)}A.ok(b.finished);let r=G.settle(p,b);wins+=r.won;three+=r.stars===3;stars+=r.stars;A.equal(G.settle(p,b),null);A.ok(p.gold<=G.limit(p)&&p.grain<=G.limit(p));A.deepEqual(G.readVillage(G.exportVillage(p)),p)}results.push({tier,raids:200,winRate:wins/200,threeStarRate:three/200,meanStars:stars/200})}
let elapsed=0;
for(let i=0;i<2000;i++){let r=G.rng(i),p=G.fresh(0);p.gold=900;p.grain=0;G.upgrade(p,4,0);G.upgrade(p,5,0);let q=JSON.parse(JSON.stringify(p)),t=Math.floor(r()*7200000);G.tick(p,t);while(elapsed<t){elapsed=Math.min(t,elapsed+17411);G.tick(q,elapsed)}elapsed=0;A.ok(Math.abs(p.gold-q.gold)<1e-6&&Math.abs(p.grain-q.grain)<1e-6);A.deepEqual(p.builds,q.builds)}
console.log(JSON.stringify({scenarios:1200,economyPairs:2000,results},null,2))
