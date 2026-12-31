const assert=require('node:assert/strict'),G=require('./engine.js');
const day=new Date(2026,11,30,12).getTime(),next=day+86400000;
let s=G.fresh(day);assert.equal(G.goalRows(s,day).filter(x=>x.status==='earned').length,0);
s.builds[0].lv=2;assert.equal(G.goalRows(s,day).find(x=>x.id==='hall2').status,'earned');
let old=s.gold;assert.equal(G.collectGoal(s,'hall2',day),'');assert.equal(s.gold,old+100);assert.ok(G.collectGoal(s,'hall2',day));assert.equal(s.gold,old+100);
G.dailyWin(s,day);let row=G.goalRows(s,day).find(x=>x.id.startsWith('daily@'));assert.equal(row.status,'earned');
s=JSON.parse(JSON.stringify(s));G.goals(s,next);assert.equal(G.goalRows(s,next).find(x=>x.id===row.id).status,'earned');let g=s.gold;s.gold=G.limit(s);assert.ok(G.collectGoal(s,row.id,next));assert.equal(s.gold,G.limit(s));s.gold=g;assert.equal(G.collectGoal(s,row.id,next),'');assert.ok(G.collectGoal(s,row.id,next));
G.dailyWin(s,day);assert.equal(G.goalRows(s,next).find(x=>x.id.startsWith('daily@')).status,'locked');G.dailyWin(s,next);assert.equal(G.goalRows(s,next).find(x=>x.id.startsWith('daily@')).status,'earned');
for(let i=0;i<1000;i++){let p=G.fresh(day),r=G.rng(i);p.wins=r()>.5?1:0;p.cups=Math.floor(r()*500);p.gold=Math.floor(r()*1000);let rows=G.goalRows(p,day);for(let x of rows){let before=p.gold,result=G.collectGoal(p,x.id,day);assert.equal(p.gold-before,result?0:x.gold);if(!result)assert.ok(G.collectGoal(p,x.id,day));assert.ok(p.gold<=G.limit(p))}}
console.log('V9: 1.000 escenarios, migración, cobro único, días pendientes, reloj atrás, almacén lleno PASS')
