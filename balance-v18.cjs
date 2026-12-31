const G=require(process.argv[2]||'./engine.js'),offset=Number(process.argv[3]||0),A=require('node:assert/strict');
const profiles=[
 {name:'inicio',hall:1,cups:0,wins:0,army:{guard:5,archer:3,giant:1},tech:{}},
 {name:'inicio incompleto',hall:1,cups:50,wins:1,army:{guard:3,archer:1,giant:0},tech:{}},
 {name:'plata equilibrado',hall:2,cups:180,wins:5,army:{guard:7,archer:5,giant:2},tech:{guard:2,archer:1,giant:1}},
 {name:'plata rango',hall:2,cups:180,wins:5,army:{guard:4,archer:8,giant:2},tech:{guard:2,archer:1,giant:1}},
 {name:'oro equilibrado',hall:3,cups:460,wins:13,army:{guard:9,archer:6,giant:3},tech:{guard:3,archer:2,giant:2}},
 {name:'oro tanque',hall:3,cups:460,wins:13,army:{guard:6,archer:6,giant:6},tech:{guard:3,archer:2,giant:2}},
 {name:'corona veterano',hall:5,cups:1500,wins:35,army:{guard:12,archer:10,giant:6},tech:{guard:4,archer:3,giant:3}},
 {name:'leyenda veterano',hall:6,cups:2200,wins:60,army:{guard:15,archer:12,giant:7},tech:{guard:6,archer:5,giant:5}}
];
const results=[];
for(let p of profiles){let wins=0,three=0,stars=0,cups=0,tiers={},groups={};for(let i=0;i<160;i++){let s=G.fresh(0);s.builds[0].lv=p.hall;s.cups=p.cups;s.wins=p.wins;s.army={...p.army};s.tech={...p.tech};let e=G.scout(s,Math.imul(i+1+offset,2654435761)>>>0,i),b=G.begin(e,s.army,s.tech);let j=0,side=i%4;for(let k in b.reserve)while(b.reserve[k]){let c=4+j++%17,[x,y]=side===0?[3,c]:side===1?[21,c]:side===2?[c,3]:[c,21];G.deploy(b,k,x,y)}for(let t=0;t<480&&!b.finished;t++)G.step(b);A.ok(b.finished);let r=G.settle(s,b);A.ok(s.gold<=G.limit(s)&&s.grain<=G.limit(s));wins+=r.won;three+=r.stars===3;stars+=r.stars;cups+=r.delta;tiers[e.tier]=(tiers[e.tier]||0)+1;let g=groups[e.tier]||(groups[e.tier]={n:0,wins:0,three:0});g.n++;g.wins+=r.won;g.three+=r.stars===3;}results.push({name:p.name,army:G.armyPower(p.army,p.tech),n:160,winRate:wins/160,threeStarRate:three/160,meanStars:stars/160,meanCups:cups/160,tiers,groups})}
console.log(JSON.stringify({scenarios:1280,results},null,2))
