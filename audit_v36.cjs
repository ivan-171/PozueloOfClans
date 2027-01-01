const G=require(process.argv[2]||'./engine.js'),A=require('node:assert/strict');
const time0=Date.now(),profiles=['raid','balanced','builder'],res=[];
const offset=Number(process.argv[3]||0);for(let seed=0;seed<90;seed++){let rng=G.rng(seed+86631+offset),s=G.fresh(time0),now=time0,mode=profiles[seed%3],raids=0,win=0,three=0,claim=0,full=0,wait=0,first={hall2:null,silver:null,gold:null,roble:null,corona:null,legend:null,hall6:null};
function advance(secs){now+=Math.max(1,secs)*1000;G.tick(s,now);G.maybeDefense(s,now)}
function upgrade(type){let b=s.builds.find(x=>x.type===type);if(b&&!G.upgradeInfo(s,b.id).reason){let e=G.upgrade(s,b.id,now);A.ok(!e);return true}return false}
function raid(){let e=G.scout(s,Math.floor(rng()*2**32)>>>0,raids),b=G.begin(e,s.army,s.tech);let n=0;for(let t of Object.keys(b.reserve))while(b.reserve[t])G.deploy(b,t,3,7+n++%10);while(!b.finished)G.step(b);let rr=G.settle(s,b);A.ok(rr);raids++;win+=rr.won;three+=rr.stars===3;advance(Math.max(5,b.time)+12)}
let maxSteps=300;while(now-time0<3600000&&maxSteps--){G.tick(s,now);
 for(let g of G.goalRows(s,now))if(g.status==='earned'&&!(G.collectGoal(s,g.id,now)))claim++;
 let lv=G.lvl(s),c=s.cups;
 for(let [k,v] of Object.entries({hall2:lv>=2,silver:c>=140,gold:c>=420,roble:c>=840,corona:c>=1400,legend:c>=2100,hall6:lv>=6}))if(v&&first[k]===null)first[k]=(now-time0)/60000;
 full+=Number(s.gold>=G.limit(s)-1||s.grain>=G.limit(s)-1);
 // Three explicit simple strategies; no optimal play implied.
 if(mode!=='raid'){
  let order=mode==='builder'?['hall','store','well','farm','tower','barracks']:['hall','farm','well','store','barracks','tower'];
  for(let t of order){if(t!=='hall'&&s.builds.find(x=>x.type===t)?.lv>=Math.min(3,lv))continue;if(upgrade(t))break}
 }
 if(mode==='raid'&&s.gold>=G.upgradeCost(s.builds[0])+200&&lv<6)upgrade('hall');
 let total=Object.values(s.army).reduce((a,b)=>a+b,0),n=G.slots(s),target=mode==='raid'?9:Math.min(n,Math.max(9,lv*3+9));
 if(total>=Math.min(target,9+(lv-1)*2)&&(!s.queue.length||total>=target||mode==='raid')){raid();continue}
 let order=['guard','archer','giant'];let desired={guard:Math.ceil(.5*target),archer:Math.floor(.34*target),giant:Math.max(1,target-Math.ceil(.5*target)-Math.floor(.34*target))};let trained=false;for(let t of order){let c=s.army[t]+s.queue.filter(q=>q.type===t).length;while(c<desired[t]&&G.armyCount(s)<n&&!G.train(s,t,now)){c++;trained=true}}
 if(trained||s.queue.length){let t=Math.max(...s.queue.map(q=>q.ready),now+1000);advance(Math.min(60,(t-now)/1000));continue}
 if(total>=3){raid();continue}
 advance(60);wait++;
 }
 A.ok(s.gold>=0&&s.grain>=0&&s.gold<=G.limit(s)+1e-8&&s.grain<=G.limit(s)+1e-8);res.push({mode,raids,win,three,claim,full,wait,hall:G.lvl(s),cups:s.cups,first,originalClaimed:['hall2','firstWin','conquer','research','silver','gold'].filter(k=>s.goals?.milestones?.[k]==='claimed').length,lateClaimed:Object.keys(s.goals?.milestones||{}).filter(k=>!['hall2','firstWin','conquer','research','silver','gold'].includes(k)&&s.goals.milestones[k]==='claimed').length});
}
const median=a=>{a=a.slice().sort((x,y)=>x-y);return a[Math.floor(a.length/2)]};
console.log(JSON.stringify({profiles:profiles.map(mode=>{let r=res.filter(x=>x.mode===mode),keys=Object.keys(r[0].first);return {mode,n:r.length,raidMedian:median(r.map(x=>x.raids)),winRate:r.reduce((n,x)=>n+x.win,0)/r.reduce((n,x)=>n+x.raids,0),hallMedian:median(r.map(x=>x.hall)),cupsMedian:median(r.map(x=>x.cups)),waitMedian:median(r.map(x=>x.wait)),sixOrMoreTotalRewards:r.filter(x=>x.claim>=6).length,originalClaimedMedian:median(r.map(x=>x.originalClaimed)),lateClaimedMedian:median(r.map(x=>x.lateClaimed)),milestones:Object.fromEntries(keys.map(k=>[k,{reached:r.filter(x=>x.first[k]!==null).length,medianMinutes:median(r.map(x=>x.first[k]).filter(x=>x!==null))??null}]))}}),raw:res},null,2))
