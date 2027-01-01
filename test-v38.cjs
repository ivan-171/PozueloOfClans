const assert=require('node:assert/strict'),G=require('./engine.js');
let count=0;for(let i=0;i<600;i++){
 let s=G.fresh(1000+i*10000);s.wins=1;s.cups=60+i;s.builds[0].lv=1+i%6;for(let b of s.builds)b.lv=b.id===1?b.lv:1+(i+b.id)%Math.min(6,s.builds[0].lv+1);s.gold=G.limit(s);s.grain=G.limit(s);s.shieldUntil=1000;
 let r=G.maybeDefense(s,2000+i*12345);assert(r&&G.validDefenseSnapshot(r));let saved=JSON.stringify(s),battle=G.defenseReplay(r);assert(battle&&battle.replay);for(let j=0;j<480&&!battle.finished;j++)G.step(battle);assert.equal(battle.pct,r.pct);assert.equal(battle.stars,r.stars);assert.equal(battle.time,r.time);assert.equal(battle.attacker,r.attacker);assert.deepEqual(battle.enemy.builds.filter(b=>b.hp<=0).map(b=>({id:b.id,type:b.type})),r.destroyed);assert.equal(JSON.stringify(s),saved);
 // Live village may change; replay must not.
 s.builds[0].lv=Math.min(6,s.builds[0].lv+1);let copy=G.defenseReplay(r);assert.equal(copy.enemy.builds[0].lv,r.buildings[0].lv);
 let imported=G.readVillage(G.exportVillage(s));assert(G.validDefenseSnapshot(imported.defenseReports[0]));let b2=G.defenseReplay(imported.defenseReports[0]);assert(b2);
 let old={...r};delete old.buildings;delete old.replayVersion;assert.equal(G.defenseReplay(old),null);assert(!G.validDefenseSnapshot({...r,buildings:[{id:1,type:'hall',x:1,y:13,lv:1}]}));
 count++
}
console.log('PASS',count,'identical defense replays, no resource mutation, legacy and malformed snapshots')
