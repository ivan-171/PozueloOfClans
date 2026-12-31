const G=require('./engine.js'),assert=require('node:assert/strict'),fs=require('fs');let s=fs.readFileSync(__dirname+'/template.html','utf8'),i=s.indexOf('function goalBadgeCount'),j=s.indexOf('function updateGoalBadge',i);
let count=new Function('G',s.slice(i,j)+';return goalBadgeCount')(G);
let now=new Date(2027,0,1,12).getTime(),n=0;
for(let seed=0;seed<2000;seed++){let s=G.fresh(now);s.builds[0].lv=1+seed%6;s.wins=seed%2;s.cups=seed%700;if(seed%3===0)s.tech={guard:2};if(seed%7===0)s.conquests=[{id:'a'}];G.goals(s,now);if(seed%4===0)G.dailyWin(s,now);if(seed%5===0)G.goals(s,now+86400000);
 let g=s.goals;if(seed%9===0){for(let id in g.milestones)if(g.milestones[id]==='earned')g.milestones[id]='claimed';if(g.daily)g.daily.claimed=true}
 let before=JSON.stringify(s),a=count(s),clone=JSON.parse(before),rows=G.goalRows(clone,now+(seed%5===0?86400000:0));assert.equal(a,rows.filter(x=>x.status==='earned').length);assert.equal(JSON.stringify(s),before);n++;
}
assert.equal(count(G.fresh(now)),0);
console.log('PASS',n,'goal badge scenarios, no mutations or phantom rewards')
