from pathlib import Path
p=Path('candidate-v41/template.html');s=p.read_text()
a=s.index('const life=Array.from(');b=s.index('function scenicProp',a)
s=s[:a]+'''// Decorative residents use the actual road network, visit destinations and stop at either end.
function villageLife(roads,links,builds,scenery){
 const pts=[],adj=[],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),clear=p=>p[0]>=.45&&p[0]<=23.55&&p[1]>=.45&&p[1]<=23.55&&!builds.some(b=>Math.hypot(p[0]-b.x,p[1]-b.y)<(b.type==='wall'?.65:1.04))&&!scenery.some(o=>Math.hypot(p[0]-o.x,p[1]-o.y)<.64),
 edgeSafe=(a,b)=>{let n=Math.max(1,Math.ceil(dist(a,b)/.12));for(let i=0;i<=n;i++)if(!clear([a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n]))return false;return true};
 const node=p=>{let i=pts.findIndex(q=>dist(p,q)<.12&&edgeSafe(p,q));if(i<0){i=pts.length;pts.push(p);adj.push([])}return i};
 const add=(a,b)=>{if(a===b||!edgeSafe(pts[a],pts[b]))return;let d=dist(pts[a],pts[b]);if(d<=0||adj[a].some(e=>e.i===b))return;adj[a].push({i:b,d});adj[b].push({i:a,d})};
 const seg=[...roads.flatMap(r=>r.points.slice(1).map((b,i)=>({a:r.points[i],b}))),...links];
 for(let {a,b} of seg){let n=Math.max(1,Math.ceil(dist(a,b)/.37)),prev=-1;for(let i=0;i<=n;i++){let p=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n];if(!clear(p)){prev=-1;continue}let j=node(p);if(prev>=0)add(prev,j);prev=j}}
 // Short connectors only join road samples within the painted shoulder; never through a structure.
 for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)if(dist(pts[i],pts[j])<=.38)add(i,j);
 const groups=Array(pts.length).fill(-1);let component=0;for(let i=0;i<pts.length;i++){if(groups[i]>=0||!adj[i].length)continue;let stack=[i];groups[i]=component;while(stack.length){let u=stack.pop();for(let {i:j} of adj[u])if(groups[j]<0){groups[j]=component;stack.push(j)}}component++}
 const anchors=builds.filter(b=>b.type!=='wall').flatMap(b=>{let best=new Map();for(let i=0;i<pts.length;i++){if(groups[i]<0)continue;let d=dist(pts[i],[b.x,b.y]);if(d<=2.6&&(!best.has(groups[i])||d<best.get(groups[i]).d))best.set(groups[i],{id:b.id,type:b.type,near:i,d,component:groups[i]})}return [...best.values()].sort((a,b)=>a.d-b.d).slice(0,4)});

 const shortest=start=>{let D=Array(pts.length).fill(Infinity),prev=Array(pts.length).fill(-1),seen=new Set();D[start]=0;for(let k=0;k<pts.length;k++){let u=-1;for(let i=0;i<D.length;i++)if(!seen.has(i)&&isFinite(D[i])&&(u<0||D[i]<D[u]))u=i;if(u<0)break;seen.add(u);for(let {i,d} of adj[u])if(D[u]+d<D[i]){D[i]=D[u]+d;prev[i]=u}}return {D,prev}};
 const roles=[['house','farm'],['house','tavern'],['house','chapel'],['house','well'],['farm','store'],['barracks','hall'],['house','hall'],['house','tavern'],['store','farm']];
 const out=[],memo=new Map(),usedPairs=new Set();for(let [n,[from,to]] of roles.entries()){let candidates=[];for(let [i,start] of anchors.entries()){let m=memo.get(start.near);if(!m){m=shortest(start.near);memo.set(start.near,m)}for(let end of anchors){let d=m.D[end.near],pair=[start.id,end.id].sort().join(':');if(!isFinite(d)||d<2.5||start.id===end.id)continue;let score=(start.type===from?5:0)+(end.type===to?4:0)-(usedPairs.has(pair)?30:0)-d*.025-(start.d+end.d)*.45+((i+n)%Math.max(1,anchors.length))*.01;candidates.push({start,end,m,d,pair,score})}}candidates.sort((a,b)=>b.score-a.score);let best=candidates[0];if(!best)continue;let {start,end,m,pair}=best,ids=[],j=end.near;while(j>=0){ids.unshift(j);if(j===start.near)break;j=m.prev[j]}if(ids.length<2||ids[0]!==start.near)continue;usedPairs.add(pair);let route=ids.map(i=>pts[i]),cum=[0];for(let i=1;i<route.length;i++)cum.push(cum[i-1]+dist(route[i-1],route[i]));out.push({route,cum,length:cum.at(-1),type:n===8?'cart':n%2?'villager2':'villager',phase:n*.137,speed:n===8?.42:.64+(n%3)*.10,from:start.type,to:end.type})}
 return out
}
function residentPosition(o,time,reduced){let travel=o.length/o.speed,wait=1.6,period=2*(travel+wait),t=reduced?period*.23:(Math.max(0,time)+o.phase*period)%period,reverse=t>=travel+wait,local=reverse?t-travel-wait:t,pause=local>=travel,d=Math.min(o.length,local*o.speed);if(reverse)d=o.length-d;let k=1;while(k<o.cum.length-1&&o.cum[k]<d)k++;let a=o.route[k-1],b=o.route[k],f=(d-o.cum[k-1])/(o.cum[k]-o.cum[k-1]||1),dx=(b[0]-a[0])*(reverse?-1:1),dy=(b[1]-a[1])*(reverse?-1:1);return {x:a[0]+(b[0]-a[0])*f,y:a[1]+(b[1]-a[1])*f,type:o.type,flip:dx-dy<0,pose:reduced||pause||o.type==='cart'?o.type:o.type+'_walk'+(Math.floor(time*5+o.phase*13)%2+1),step:reduced||pause||o.type==='cart'?0:Math.sin(time*13+o.phase*17)*.026,from:o.from,to:o.to}}
let lifeKey='',lifeCache=[];
function villageResidents(bs){let key=bs.map(b=>b.id+':'+b.type+':'+b.x+':'+b.y).join('|');if(lifeKey!==key){lifeKey=key;lifeCache=villageLife(ROADS,G.landscapeLinks(ROADS,bs,scenery),bs,scenery)}let t=performance.now()/1000;return lifeCache.map(o=>residentPosition(o,t,reduced))}
function drawCitizen(o){let p=project(o.x,o.y),z=S*(o.type==='cart'?2.36:1.9),i=sprites[o.pose]?.complete&&sprites[o.pose].naturalWidth?sprites[o.pose]:sprites[o.type];if(i?.complete&&i.naturalWidth){ellipse(p,S*.19,S*.10,'#4d41283b');ctx.save();ctx.translate(p.x,p.y-Math.abs(o.step||0)*S);if(o.flip)ctx.scale(-1,1);ctx.drawImage(i,-z*.5,-z*.76,z,z);ctx.restore()}}
''' + s[b:]
s=s.replace('...life.map(villagerPosition)','...villageResidents(bs)').replace('V40.0','V41.0')
p.write_text(s)
