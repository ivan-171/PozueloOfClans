const assert=require('node:assert/strict'),G=require('./engine.js');
const rnd=G.rng(482309);let cases=0,summary=[];
for(const [hall,cups,army,wins] of [[1,0,{guard:5,archer:3,giant:1},0],[1,200,{guard:5,archer:3,giant:1},4],[2,350,{guard:7,archer:6,giant:3},8],[3,650,{guard:10,archer:7,giant:5},16],[5,1400,{guard:15,archer:10,giant:5},30],[6,2200,{guard:18,archer:14,giant:8},48],[2,350,{guard:1,archer:0,giant:0},8]]){
 let stats={},id=new Set();for(let i=1;i<=200;i++){let s=G.fresh(0);s.cups=cups;s.wins=wins;s.builds[0].lv=hall;s.army={...army};if(hall===6)s.builds.find(x=>x.type==='barracks').lv=4;
 let seed=Math.floor(rnd()*4294967296),e=G.scout(s,seed,i);assert.ok(e.clanId&&!id.has(e.clanId));id.add(e.clanId);assert.ok(e.tier>=1&&e.tier<=Math.min(6,hall+2));if(wins<2)assert.ok(e.tier<=2);if(G.armyPower(army)<5)assert.equal(e.tier,1);assert.deepEqual(G.scout(s,seed,i),e);assert.ok(e.cups>0&&e.gold>0&&e.defenses>=1);
 let b=G.begin(e,army),j=0;for(let k in b.reserve)while(b.reserve[k])assert.ok(G.deploy(b,k,3,7+j++%10));for(let n=0;n<480&&!b.finished;n++)G.step(b);assert.ok(b.finished);let res=G.settle(s,b);assert.equal(res.conquered,res.stars===3);assert.equal(G.conquests(s).length,res.stars===3?1:0);assert.equal(G.settle(s,b),null);assert.equal(G.conquests(s).length,res.stars===3?1:0);assert.equal(G.conquests(JSON.parse(JSON.stringify(s))).length,G.conquests(s).length);
 let q=stats[e.matchStyle+' '+e.tier]??={n:0,won:0,three:0};q.n++;q.won+=+res.won;q.three+=+(res.stars===3);cases++;
 }summary.push({hall,cups,stats});
}
let s=G.fresh(0);for(let [cups,name] of [[0,'Bronce'],[139,'Bronce'],[140,'Plata'],[419,'Plata'],[420,'Oro'],[840,'Roble'],[1400,'Corona'],[2100,'Leyenda']]){s.cups=cups;assert.equal(G.league(s).name,name)}
let e=G.scout(s,1234,1),b=G.begin(e,s.army);b.enemy.builds.forEach(q=>q.hp=0);assert.ok(G.settle(s,b).conquered);let c=G.begin(e,s.army);c.enemy.builds.forEach(q=>q.hp=0);assert.equal(G.settle(s,c).conquered,false);assert.equal(G.conquests(s).length,1);
console.log(JSON.stringify({cases,summary,league:'PASS',distinctConquest:'PASS'},null,2));
let full=G.fresh(0);full.gold=G.limit(full)-10;full.grain=G.limit(full);let raid=G.begin(G.scout(full,4567,1),full.army);raid.enemy.builds.forEach(q=>q.hp=0);let result=G.settle(full,raid);assert.equal(result.lootReceived,10);assert.equal(result.foodReceived,0);assert.ok(result.loot>result.lootReceived);assert.equal(full.gold,G.limit(full));console.log('PASS actual loot credit and full storage')
