const assert=require('node:assert/strict'),G=require('./engine.js');
const enemy=(rows)=>({name:'Prueba',tier:1,gold:100,grain:100,cups:20,builds:rows.map(([type,x,y],i)=>({id:i+1,type,x,y,lv:1,hp:G.DEF[type].hp,max:G.DEF[type].hp,next:0}))});
let b=G.begin(enemy([['house',4,4],['tower',10,10]]),{guard:1,archer:1,giant:1});
assert.ok(G.deploy(b,'guard',3,4));assert.ok(G.deploy(b,'archer',3,5));assert.ok(G.deploy(b,'giant',3,6));let before=b.enemy.builds[0].hp;G.step(b);assert.equal(b.enemy.builds[0].hp,before,'launch before contact');assert.ok(b.pending.length>=2);assert.equal(b.units[2].target,2,'giant prioritizes defenses');G.step(b);assert.ok(b.enemy.builds[0].hp<before,'damage at contact');assert.ok(b.impacts.some(e=>e.loss>0));
let c=G.begin(enemy([['house',4,4]]),{guard:1,archer:0,giant:0});G.deploy(c,'guard',3,4);G.step(c);c.units[0].hp=0;let hp=c.enemy.builds[0].hp;G.step(c);assert.equal(c.enemy.builds[0].hp,hp,'no damage after source KO');
let d=G.begin(enemy([['house',4,4]]),{guard:1,archer:0,giant:0});G.deploy(d,'guard',3,4);G.step(d);d.enemy.builds[0].hp=0;G.step(d);assert.equal(d.impacts.length,0,'no damage to dead target');
let e=G.begin(enemy([['wall',5,9],['wall',5,10],['wall',5,11],['tower',8,10]]),{guard:0,archer:0,giant:1});G.deploy(e,'giant',3,10);for(let i=0;i<80;i++){G.step(e);let u=e.units[0];for(let q of e.enemy.builds.filter(q=>q.hp>0))assert.ok(Math.hypot(u.x-q.x,u.y-q.y)>=G.radius(q)-.01,'path collision');}assert.ok(e.enemy.builds[3].hp<e.enemy.builds[3].max,'giant routes around wall');
const summary=[];let impacts=0,pending=0;for(let tier=1;tier<=6;tier++){let wins=0,all=0,ticks=0;for(let seed=1;seed<=200;seed++){
 let s=G.fresh(0);s.cups=(tier-1)*140;let r=G.rival(s,seed+10000*tier),a=G.begin(r,s.army);let j=0;for(let k in a.reserve)while(a.reserve[k])G.deploy(a,k,3,7+j++%10);
 for(let t=0;t<480&&!a.finished;t++){
 let old=new Map([...a.enemy.builds.map(q=>['b'+q.id,q.hp]),...a.units.map(q=>['u'+q.id,q.hp])]);G.step(a);ticks++;
 let hits=a.impacts.filter(q=>Math.abs(q.time-a.time)<1e-8);let map=new Map();for(let x of hits){impacts++;assert.ok(x.loss>0);let k=(x.friend?'b':'u')+x.target;map.set(k,(map.get(k)||0)+x.loss);assert.ok(old.get(k)>0);}
 for(let q of a.units){assert.ok(Number.isFinite(q.x)&&Number.isFinite(q.y)&&q.hp>=0&&q.hp<=q.max);assert.equal(old.get('u'+q.id)-q.hp,map.get('u'+q.id)||0)}
 for(let q of a.enemy.builds){assert.ok(q.hp>=0&&q.hp<=q.max);assert.equal(old.get('b'+q.id)-q.hp,map.get('b'+q.id)||0)}
 for(let x of a.pending){pending++;assert.ok(x.hit>a.time-1e-8);let src=(x.friend?a.units:a.enemy.builds).find(q=>q.id===x.source),dst=(x.friend?a.enemy.builds:a.units).find(q=>q.id===x.target);assert.ok(src.hp>0&&dst.hp>0)}
 }
 assert.ok(a.finished);let res=G.settle(s,a);assert.ok(res);assert.equal(G.settle(s,a),null);wins+=Number(res.won);all+=Number(res.stars===3);
 }summary.push({tier,wins,all,ticks})}
let legacy=G.begin(enemy([['house',4,4]]),{guard:1,archer:0,giant:0});delete legacy.rules;G.deploy(legacy,'guard',3,4);G.step(legacy);assert.equal(legacy.enemy.builds[0].hp,G.DEF.house.hp-G.TROOP.guard.damage);
console.log({battles:1200,impacts,pending,summary,legacy:'PASS'});
