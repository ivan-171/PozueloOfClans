const GAME = (() => {
const cap=(n,lo,hi)=>Math.max(lo,Math.min(hi,n));
const DEF={
 hall:{name:'Ayuntamiento',cost:280,hp:470,kind:'hall',sec:30},
 chapel:{name:'Ermita de Santa Ana',cost:200,hp:260,kind:'chapel',sec:25},
 tavern:{name:'Bar de la plaza',cost:180,hp:220,kind:'tavern',sec:20},
 farm:{name:'Era de cereal',cost:130,hp:130,kind:'farm',rate:30,sec:12},
 well:{name:'Pozo',cost:120,hp:140,kind:'well',rate:24,sec:12},
 store:{name:'Pósito',cost:150,hp:230,kind:'store',sec:18},
 tower:{name:'Torre de guardia',cost:200,hp:220,kind:'tower',damage:15,range:5,sec:20},
 cannon:{name:'Trabuco',cost:160,hp:160,kind:'cannon',damage:23,range:3.3,sec:18},
 barracks:{name:'Cuartel',cost:180,hp:210,kind:'barracks',sec:18},
 forge:{name:'Fragua',cost:220,hp:245,kind:'forge',sec:24},
 house:{name:'Casa de vecinos',cost:100,hp:140,kind:'house',sec:10},
 wall:{name:'Tapia',cost:35,hp:200,kind:'wall',sec:4}
};
const TROOP={guard:{name:'Mozo',cost:35,hp:95,damage:14,range:1.35,speed:1.8,sec:3},archer:{name:'Arquera',cost:45,hp:55,damage:17,range:3.4,speed:1.65,sec:4},giant:{name:'Fortachón',cost:90,hp:235,damage:26,range:1.3,speed:1.15,sec:6}};
const starter=[['hall',12,14],['chapel',13,21],['tavern',15,11],['farm',5,9],['well',17,12],['store',10,10],['tower',10,16],['cannon',15,16],['barracks',8,13],['house',6,16],['house',17,17],['house',8,6]];
function rng(seed){let z=seed>>>0;return ()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296}}
function fresh(now=Date.now()){return {schema:1,gold:700,grain:450,cups:0,builds:starter.map(([type,x,y],i)=>({id:i+1,type,x,y,lv:1,ready:0})),nextId:13,army:{guard:5,archer:3,giant:1},queue:[],last:now,searches:0,wins:0,losses:0,record:[],aliases:{}}}
const lvl=s=>s.builds.find(x=>x.type==='hall').lv;
const limit=s=>500+400*s.builds.filter(b=>b.type==='store').reduce((n,b)=>n+b.lv,0)+300*lvl(s);
const slots=s=>10+4*lvl(s)+2*s.builds.filter(b=>b.type==='barracks').reduce((n,b)=>n+Math.max(0,b.lv-1),0);
const armyCount=s=>Object.values(s.army).reduce((a,b)=>a+b,0)+s.queue.length;
const upgradeCost=b=>DEF[b.type].cost*b.lv;
const upgradeDuration=b=>DEF[b.type].sec*[1,3,7,15,30][Math.min(4,Math.max(0,b.lv-1))];
const rates=s=>s.builds.reduce((out,b)=>{if(DEF[b.type].rate)out[b.type==='farm'?'grain':'gold']+=DEF[b.type].rate*b.lv;return out},{gold:0,grain:0});
function credit(s,k,value){let lim=limit(s);if(s[k]<lim)s[k]+=Math.min(Math.max(0,value),lim-s[k])}
function tick(s,now=Date.now()){
 if(now<s.last)return s;
 let at=Math.max(s.last,now-8*3600000);
 const complete=t=>{for(const b of s.builds)if(b.ready&&b.ready<=t){b.lv++;b.ready=0;delete b.started;delete b.duration}};
 const earn=ms=>{if(ms<=0)return;let r=rates(s);credit(s,'gold',r.gold*ms/60000);credit(s,'grain',r.grain*ms/60000)};
 complete(at);
 let boundaries=s.builds.filter(b=>b.ready>at&&b.ready<=now).map(b=>b.ready).sort((a,b)=>a-b);
 for(let t of boundaries){earn(t-at);at=t;complete(t)}
 earn(now-at);
 s.queue=s.queue.filter(q=>{if(q.ready<=now){s.army[q.type]++;return false}return true});if(s.research&&s.research.ready<=now){s.tech=s.tech||{};s.tech[s.research.type]=s.research.to;s.research=null}s.last=now;return s
}
// A return report records actual passive gains and completed work, not new rewards.
function returnSummary(s,now=Date.now()){
 let elapsed=Math.max(0,now-s.last),gold=Math.floor(s.gold),grain=Math.floor(s.grain),levels=s.builds.reduce((n,b)=>n+b.lv,0),queued=s.queue.length,study=!!s.research;tick(s,now);
 return {elapsed,gold:Math.max(0,Math.floor(s.gold)-gold),grain:Math.max(0,Math.floor(s.grain)-grain),works:s.builds.reduce((n,b)=>n+b.lv,0)-levels,troops:queued-s.queue.length,research:study&&!s.research}
}
function upgradeInfo(s,id){
 let b=s.builds.find(x=>x.id===id);if(!b)return null;let d=DEF[b.type],max=b.lv>=6;
 let reason=max?'Nivel máximo':b.ready?'En obras':b.type!=='hall'&&b.lv>=lvl(s)+1?'Mejora Ayuntamiento':s.builds.filter(b=>b.ready).length>=2?'Constructores ocupados':s.gold<upgradeCost(b)?'Faltan '+Math.ceil(upgradeCost(b)-s.gold)+' monedas':'';
 let q={...s,builds:s.builds.map(x=>x.id===id?{...x,lv:Math.min(6,x.lv+1)}:x)};
 let effects=[];const add=(name,from,to,unit='')=>{if(to!==from)effects.push({name,from,to,unit})};
 if(d.rate)add('Producción',d.rate*b.lv,d.rate*Math.min(6,b.lv+1),b.type==='farm'?' cereal/min':' monedas/min');
 if(b.type==='hall'||b.type==='store')add('Capacidad de almacén',limit(s),limit(q),'');
 if(b.type==='hall'||b.type==='barracks')add('Capacidad de ejército',slots(s),slots(q),' tropas');
 if(b.type==='hall')add('Edificios permitidos',16+lvl(s)*5,16+lvl(q)*5,'');
 if(d.damage)add('Daño',d.damage*b.lv,d.damage*Math.min(6,b.lv+1),'');
 if(b.type==='forge'||b.type==='hall'){let a=researchInfo(s,'guard').max,z=researchInfo(q,'guard').max;add('Nivel de tropas investigable',a,z,'')}
 if(!effects.length||d.damage)add('Resistencia',d.hp*b.lv,d.hp*Math.min(6,b.lv+1),' PS');
 return {cost:upgradeCost(b),sec:upgradeDuration(b),reason,max,effects}
}
function upgrade(s,id,now=Date.now()){
 let b=s.builds.find(b=>b.id===id);if(!b||b.ready||b.lv>=6||b.type!=='hall'&&b.lv>=lvl(s)+1)return 'No disponible';if(s.builds.filter(b=>b.ready).length>=2)return 'Los dos constructores están ocupados';let c=upgradeCost(b);if(s.gold<c)return 'Faltan monedas';s.gold-=c;b.duration=upgradeDuration(b)*1000;b.started=now;b.ready=now+b.duration;return ''
}
function train(s,type,now=Date.now()){let d=TROOP[type];if(!d||armyCount(s)>=slots(s)||s.grain<d.cost)return 'No hay espacio o cereal suficiente';s.grain-=d.cost;s.queue.push({type,ready:Math.max(now,...s.queue.map(q=>q.ready))+d.sec*1000});return ''}
function refillPlan(s){
 let demand=s.lastArmy&&Object.values(s.lastArmy).some(Boolean)?s.lastArmy:{guard:5,archer:3,giant:1},types=[],spaces=slots(s)-armyCount(s),cost=0;
 for(let k of Object.keys(TROOP)){let existing=(s.army[k]||0)+s.queue.filter(q=>q.type===k).length;for(let i=existing;i<demand[k]&&spaces>0;i++){types.push(k);cost+=TROOP[k].cost;spaces--}}
 return {types,cost,sec:types.reduce((a,k)=>a+TROOP[k].sec,0)}
}
function refill(s,now=Date.now()){let p=refillPlan(s);if(!p.types.length)return 'La formación ya está lista o no hay espacio';if(s.grain<p.cost)return 'Faltan cereales para completar la formación';for(let k of p.types){let error=train(s,k,now);if(error)throw new Error(error)}return ''}
function add(s,type,x,y){let d=DEF[type];if(type==='forge'&&(lvl(s)<2||s.builds.some(b=>b.type==='forge')))return 'Fragua única · requiere Ayuntamiento 2';if(!Number.isInteger(x)||!Number.isInteger(y)||!d||type==='hall'||type==='chapel'||type==='tavern'||x<2||y<2||x>21||y>21||s.builds.some(b=>Math.hypot(b.x-x,b.y-y)<(type==='wall'?1:1.7)))return 'Busca una parcela libre';if(s.gold<d.cost)return 'Faltan monedas';if(s.builds.length>=16+lvl(s)*5)return 'Mejora el Ayuntamiento para ampliar el pueblo';s.gold-=d.cost;s.builds.push({id:s.nextId++,type,x,y,lv:1,ready:0});return ''}
function troopLevel(s,type){return cap(s.tech?.[type]||1,1,6)}
function troopStats(type,level=1){let d=TROOP[type];level=cap(level,1,6);return {...d,level,hp:Math.round(d.hp*(1+.12*(level-1))),damage:Math.round(d.damage*(1+.14*(level-1)))}}
function researchInfo(s,type){
 let level=troopLevel(s,type),forge=s.builds.find(b=>b.type==='forge'),max=forge?Math.min(lvl(s),forge.lv+1,6):1;
 let cost=Math.round(TROOP[type].cost*4*level),sec=[45,120,300,600,1200][Math.min(4,level-1)];
 return {level,max,cost,sec,now:troopStats(type,level),next:troopStats(type,level+1),forge:!!forge}
}
function research(s,type,now=Date.now()){
 if(!TROOP[type])return 'Tropa no disponible';if(s.research)return 'La fragua está investigando';
 let info=researchInfo(s,type);if(!info.forge)return 'Construye la Fragua';
 if(info.level>=info.max)return 'Mejora Ayuntamiento y Fragua para investigar más';
 if(s.grain<info.cost)return 'Faltan cereales';s.grain-=info.cost;s.research={type,to:info.level+1,started:now,ready:now+info.sec*1000};return ''
}
function move(s,id,x,y){let b=s.builds.find(q=>q.id===id);if(!b)return 'Edificio no encontrado';if(!Number.isInteger(x)||!Number.isInteger(y)||x<2||y<2||x>21||y>21)return 'Elige una parcela dentro de la aldea';if(s.builds.some(q=>q.id!==id&&Math.hypot(q.x-x,q.y-y)<(b.type==='wall'?1:1.7)))return 'La parcela está ocupada';b.x=x;b.y=y;return ''}
function rename(s,id,name){let b=s.builds.find(q=>q.id===id);if(!b||b.type!=='house')return 'Solo se pueden renombrar las casas ficticias';name=String(name).trim().slice(0,40);s.aliases=s.aliases||{};if(name)s.aliases[id]=name;else delete s.aliases[id];return ''}
const NAMES=['Las Eras','Valdecuervo','La Atalaya','Llanos del Alba','Castilviejo','Tierra del Olmo','La Loma Dorada','Peñasol'];
function rival(s,seed,override){const r=rng(seed),tier=cap(Number.isInteger(override)?override:1+Math.floor(s.cups/140),1,6),n=8+tier*2,builds=[],types=['hall','store','farm','well','tower','cannon','house','barracks','wall','tower','cannon'];while(builds.length<n){let x=5+Math.floor(r()*14),y=5+Math.floor(r()*14);if(builds.some(b=>Math.hypot(b.x-x,b.y-y)<2.05))continue;let type=types[builds.length%types.length];if(builds.length&&type==='hall')type='house';const lv=Math.max(1,tier-(r()<.4?1:0));builds.push({id:builds.length+1,type,x,y,lv,hp:DEF[type].hp*lv,max:DEF[type].hp*lv,next:0})}return {name:NAMES[Math.floor(r()*NAMES.length)],tier,seed,gold:Math.floor(230+tier*180+r()*180),grain:Math.floor(150+tier*110+r()*140),cups:18+tier*2,builds}}
// Procedural opponents are fictional, identified by seed; no other human accounts.
const EPITHETS=['Trigal','Alameda','Campana','Juncal','Encina','Palomar','Cerro','Albor','Fuente','Pinar','Rastrojo','Veguilla'];
const LEAGUES=[['Bronce',0],['Plata',140],['Oro',420],['Roble',840],['Corona',1400],['Leyenda',2100]];
function league(s){let i=0;while(i+1<LEAGUES.length&&s.cups>=LEAGUES[i+1][1])i++;return {name:LEAGUES[i][0],min:LEAGUES[i][1],next:LEAGUES[i+1]?.[1]??null,nextName:LEAGUES[i+1]?.[0]??null,rank:i+1}}
function armyPower(army,tech){return Object.keys(TROOP).reduce((n,k)=>n+(army[k]||0)*(k==='giant'?2.4:k==='archer'?1.15:1)*(1+.13*(cap(tech?.[k]||1,1,6)-1)),0)}
const LAYOUTS=['Anillo defensivo','Núcleo fortificado','Graneros protegidos','Aldea abierta'];
function setRivalLayout(e,seed){
 let mode=(seed>>>0)%LAYOUTS.length,bs=e.builds,positions=bs.map(b=>({x:b.x,y:b.y})),center={x:12,y:12},d=(p,q)=>Math.hypot(p.x-q.x,p.y-q.y),pick=(score)=>{positions.sort((a,b)=>score(a)-score(b)||a.x-b.x||a.y-b.y);return positions.shift()};
 if(mode===3){e.layout=LAYOUTS[mode];return e}
 let town=bs.find(b=>b.type==='hall'),h=pick(p=>d(p,center));Object.assign(town,h);
 let defenses=bs.filter(b=>DEF[b.type].damage),stores=bs.filter(b=>b.type==='store'||b.type==='farm'||b.type==='well'),others=bs.filter(b=>b!==town&&!defenses.includes(b)&&!stores.includes(b));
 if(mode===2){for(let b of stores)Object.assign(b,pick(p=>d(p,h)));let core=stores.length?stores[0]:town;for(let b of defenses)Object.assign(b,pick(p=>Math.abs(d(p,core)-4)));}
 else{for(let b of defenses)Object.assign(b,pick(p=>mode===0?Math.abs(d(p,h)-6):d(p,h)));for(let b of stores)Object.assign(b,pick(p=>mode===0?d(p,h):-d(p,h)))}
 for(let b of others)Object.assign(b,positions.shift());
 e.layout=LAYOUTS[mode];return e
}
function rivalRoads(buildings){
 let bs=buildings.filter(b=>b.type!=='wall');if(!bs.length)return [];
 let remaining=bs.slice(),done=[remaining.splice(Math.max(0,remaining.findIndex(b=>b.type==='hall')),1)[0]],links=[];
 while(remaining.length){let best=null;for(let a of done)for(let b of remaining){let dist=Math.hypot(a.x-b.x,a.y-b.y);if(!best||dist<best.dist)best={a,b,dist}}links.push({a:[best.a.x,best.a.y],b:[best.b.x,best.b.y]});remaining.splice(remaining.indexOf(best.b),1);done.push(best.b)}
 // Two approach roads go from the edge to a real building, not to an arbitrary point.
 for(let edge of [-5,29]){let b=bs.slice().sort((x,y)=>Math.abs(x.x-edge)-Math.abs(y.x-edge)||x.id-y.id)[0];links.push({a:[edge,b.y],b:[b.x,b.y]})}
 return links
}
function scout(s,seed,cycle){
 const p=armyPower(s.army,s.tech),rnd=rng(seed^0x293d),cupTier=cap(1+Math.floor(s.cups/140),1,6),armyTier=cap(Math.floor(p/7)+1,1,6);
 let maxTier=Math.min(6,armyTier+1,lvl(s)+2);if(s.wins<2&&s.cups<140)maxTier=Math.min(maxTier,2);if(p<5)maxTier=1;
 const middle=cap(Math.round((cupTier+armyTier)/2),1,Math.max(1,maxTier-1));
 // A short rotation creates variety instead of always drawing harder opponents with a skip.
 const rotation=[0,-1,1,0,-1,0,1],shift=rotation[Math.abs(cycle??s.searches??0)%rotation.length];
 let tier=cap(middle+shift,1,maxTier);
 // Veteran offers use additional fortifications, not inflated invisible stats.
 if(s.cups>=2100&&lvl(s)>=5&&p>=45)tier=shift<0?5:6;
 let e=rival(s,seed,tier);
 if(s.cups>=1400&&lvl(s)>=5&&p>=40&&tier>=5){
  const rr=rng(seed^0xbc35e2ab),extra=tier===6?(p>=65?8:5):(p>=65?4:2),types=['tower','cannon','tower','cannon','store','tower','cannon','wall'];
  for(let i=0;i<extra;i++){let pos=null;for(let tries=0;tries<350&&!pos;tries++){let x=4+Math.floor(rr()*17),y=4+Math.floor(rr()*17);if(!e.builds.some(b=>Math.hypot(b.x-x,b.y-y)<1.9))pos={x,y}}if(!pos)break;let type=types[i],lv=tier;let d=DEF[type];e.builds.push({id:e.builds.length+1,type,...pos,lv,hp:d.hp*lv,max:d.hp*lv,next:0})}
  e.gold=Math.round(e.gold*1.12);e.grain=Math.round(e.grain*1.12);e.fortified=true;
 }
 if(s.wins>=2&&tier>=2){if(((seed>>>8)&1)===0)setRivalLayout(e,seed);else e.layout='Aldea abierta';e.scoutRules=3}else e.scoutRules=2;let unique=(seed>>>0).toString(36).toUpperCase().slice(-5);
 e.clanId='clan-'+(seed>>>0);e.name=e.name+' · '+EPITHETS[Math.floor(rnd()*EPITHETS.length)]+' '+unique;
 e.matchStyle=e.fortified?'Fortaleza veterana':tier<middle?'Accesible':tier>middle?'Desafío':'Equilibrio';
 if(p<5)e.matchStyle='Ejército incompleto';
 e.cups=cap(Math.round(12+4*tier+(tier-middle)*3),10,42);
 e.defenses=e.builds.filter(b=>DEF[b.type].damage).length;
 e.rewardClass=tier>middle?'Botín mayor':tier<middle?'Botín menor':'Botín normal';
 return e
}
// A scout report only estimates the maximum available storage and shows visible defenses.
// Decorative, fictional approach lanes: connect playable buildings and landmarks to public street traces.
function landscapeLinks(roads,builds,scenery=[]){
 const segments=[];for(let i=0;i<roads.length;i++){let p=roads[i].points;for(let j=1;j<p.length;j++)segments.push({a:p[j-1],b:p[j],road:i})}
 const projection=(p,e)=>{let dx=e.b[0]-e.a[0],dy=e.b[1]-e.a[1],den=dx*dx+dy*dy,t=den?cap(((p[0]-e.a[0])*dx+(p[1]-e.a[1])*dy)/den,0,1):0;let q=[e.a[0]+t*dx,e.a[1]+t*dy];return {q,d:Math.hypot(p[0]-q[0],p[1]-q[1])}}
 function nearest(p,predicate=()=>true){let best=null;for(let e of segments){if(!predicate(e))continue;let r=projection(p,e);if(!best||r.d<best.d)best=r}return best}
 const links=[],nodes=new Set(),places=[...builds.filter(b=>b.type!=='wall').map(b=>({x:b.x,y:b.y,type:b.type,id:b.id})),...scenery];
 function push(a,b,kind,id){if(!a.every(Number.isFinite)||!b.every(Number.isFinite)||Math.hypot(a[0]-b[0],a[1]-b[1])<.24)return;let k=[a,b].map(p=>p.map(x=>Math.round(x*4)).join(',')).sort().join('|');if(nodes.has(k))return;nodes.add(k);links.push({a,b,kind,id})}
 for(let b of places){let a=[b.x,b.y],r=nearest(a);if(r&&r.d>.52)push(a,r.q,'approach',b.id??b.type)}
 for(let i=0;i<roads.length;i++){let ps=roads[i].points;for(let a of [ps[0],ps[ps.length-1]]){if(a.some(n=>n<0||n>24))continue;let near=nearest(a,e=>e.road!==i);if(near&&near.d<=.55)continue;let to=places.map(b=>({q:[b.x,b.y],d:Math.hypot(b.x-a[0],b.y-a[1])})).sort((a,b)=>a.d-b.d)[0];if(to?.d<1.6){push(a,to.q,'destination');continue}
  let border=[{d:a[0],q:[-.7,a[1]]},{d:24-a[0],q:[24.7,a[1]]},{d:a[1],q:[a[0],-.7]},{d:24-a[1],q:[a[0],24.7]}].sort((a,b)=>a.d-b.d)[0];
  if(border.d<2.8)push(a,border.q,'exit');else if(near&&near.d<3.6)push(a,near.q,'junction');else if(to&&to.d<5)push(a,to.q,'destination');else push(a,border.q,'exit')
 }}
 return links
}
function scoutReport(s,e){let freeGold=Math.max(0,limit(s)-Math.floor(s.gold)),freeGrain=Math.max(0,limit(s)-Math.floor(s.grain));let towers=0,cannons=0;for(let b of e.builds){if(b.type==='tower')towers++;if(b.type==='cannon')cannons++}return {gold:e.gold,grain:e.grain,keepGold:Math.min(e.gold,freeGold),keepGrain:Math.min(e.grain,freeGrain),towers,cannons,maxCups:e.cups*3}}
function conquests(s){return s.conquests||[]}
function claim(s,b){
 if(b.stars!==3||!b.enemy.clanId)return false;s.conquests=s.conquests||[];
 if(s.conquests.some(x=>x.id===b.enemy.clanId))return false;
 s.conquests.unshift({id:b.enemy.clanId,name:b.enemy.name,tier:b.enemy.tier,seed:b.enemy.seed,at:Date.now()});return true
}
function begin(enemy,army,tech={}){return {rules:3,tech:{...tech},pending:[],impacts:[],enemy:JSON.parse(JSON.stringify(enemy)),reserve:{...army},units:[],time:0,last:0,events:[],finished:false,spent:{guard:0,archer:0,giant:0},stars:0,pct:0}}
function deploy(b,type,x,y){if(b.finished||!TROOP[type]||!Number.isFinite(x)||!Number.isFinite(y)||!b.reserve[type]||x<0||y<0||x>24||y>24||!(x<=3||x>=21||y<=3||y>=21))return false;b.reserve[type]--;b.spent[type]++;let stats=troopStats(type,b.rules===3?b.tech?.[type]||1:1);b.units.push({id:b.units.length+1,type,x,y,hp:stats.hp,max:stats.hp,power:stats.damage,lv:stats.level,next:0});return true}
function status(b){let rows=b.enemy.builds,dead=rows.filter(q=>q.hp<=0).length;b.pct=Math.floor(dead/rows.length*100);b.stars=Number(rows.some(q=>q.type==='hall'&&q.hp<=0))+Number(b.pct>=50)+Number(b.pct===100);return b}
function legacyStep(b,dt=.25){if(b.finished)return;dt=cap(dt,0,.25);b.time+=dt;b.events=b.events.filter(e=>b.time-e.time<.4);let dist=(p,q)=>Math.hypot(p.x-q.x,p.y-q.y);
for(let u of b.units){if(u.hp<=0)continue;let d=TROOP[u.type],live=b.enemy.builds.filter(q=>q.hp>0);if(!live.length)break;let t=live.sort((a,c)=>dist(u,a)-dist(u,c)||a.id-c.id)[0],dd=dist(u,t);if(dd<=d.range){if(u.next<=b.time){t.hp=Math.max(0,t.hp-d.damage);u.next=b.time+.9;b.events.push({a:{x:u.x,y:u.y},z:{x:t.x,y:t.y},time:b.time,friend:true})}}else{let v=Math.min(dd-d.range,d.speed*dt);u.x+=(t.x-u.x)*v/dd;u.y+=(t.y-u.y)*v/dd}}
for(let t of b.enemy.builds){if(t.hp<=0||!DEF[t.type].damage||t.next>b.time)continue;let d=DEF[t.type],u=b.units.filter(x=>x.hp>0&&dist(x,t)<=d.range).sort((a,c)=>dist(a,t)-dist(c,t))[0];if(u){u.hp=Math.max(0,u.hp-d.damage*t.lv);t.next=b.time+1.15;b.events.push({a:{x:t.x,y:t.y},z:{x:u.x,y:u.y},time:b.time,friend:false})}}
status(b);if(b.pct===100||b.time>=120||!b.units.some(x=>x.hp>0)&&!Object.values(b.reserve).some(Boolean)&&b.units.length)b.finished=true}
// Fictional board geometry. An obstacle is the footprint of an intact game building.
const distance=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
const radius=b=>b.type==='wall'?.47:b.type==='hall'?.85:.70;
function segmentClear(a,z,live,ignore=0){
 const dx=z.x-a.x,dy=z.y-a.y,den=dx*dx+dy*dy;
 for(const o of live){if(o.id===ignore)continue;let r=radius(o)+.12;
  let t=den?cap(((o.x-a.x)*dx+(o.y-a.y)*dy)/den,0,1):0;
  if(Math.hypot(a.x+dx*t-o.x,a.y+dy*t-o.y)<r)return false;
 }return true
}
function approach(u,t,live,d){
 let dd=distance(u,t),v=Math.max(0,dd-d.range+.04),goal={x:u.x+(t.x-u.x)*v/(dd||1),y:u.y+(t.y-u.y)*v/(dd||1)};
 if(segmentClear(u,goal,live,t.id))return goal;
 // Fixed half-tile graph, searched only when direct motion is obstructed.
 const size=49,unit=.5,idx=(x,y)=>y*size+x,coord=j=>({x:(j%size)*unit,y:Math.floor(j/size)*unit});
 const seen=new Int32Array(size*size).fill(-2),q=[];let sx=Math.round(u.x/unit),sy=Math.round(u.y/unit),start=idx(sx,sy);seen[start]=-1;q.push(start);
 const blocked=p=>live.some(o=>distance(p,o)<radius(o)+.12);
 let found=-1;
 for(let h=0;h<q.length;h++){let j=q[h],p=coord(j);if(distance(p,t)<=d.range-.02&&!blocked(p)){found=j;break}
 let x=j%size,y=Math.floor(j/size);
 for(let [dx,dy] of [[1,0],[0,1],[-1,0],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){let a=x+dx,c=y+dy;if(a<0||a>=size||c<0||c>=size)continue;let k=idx(a,c);if(seen[k]!==-2)continue;let z=coord(k);if(blocked(z)||!segmentClear(p,z,live))continue;seen[k]=j;q.push(k)}
 }
 if(found<0)return null;
 let path=[];for(let j=found;j!==start&&j>=0;j=seen[j])path.unshift(coord(j));
 // Take the farthest visible waypoint rather than following grid corners.
 for(let k=path.length-1;k>=0;k--)if(segmentClear(u,path[k],live))return path[k];
 return null
}
function launch(b,source,target,friend,damage,kind){
 const delay=kind==='archer'||kind==='tower'? .5: .25;
 b.pending.push({source:source.id,target:target.id,friend,damage,kind,time:b.time,hit:b.time+delay,a:{x:source.x,y:source.y},z:{x:target.x,y:target.y}})
}
function step(b,dt=.25){
 if(b.rules!==3)return legacyStep(b,dt);
 if(b.finished)return;dt=cap(dt,0,.25);b.time=Math.min(120,b.time+dt);b.pending=b.pending||[];b.impacts=(b.impacts||[]).filter(e=>b.time-e.time<.72);b.events=[];
 let buildings=b.enemy.builds,units=b.units;
 // At contact, verify both participants still exist and are alive; no post-KO damage.
 const waiting=[];for(const e of b.pending){
  let a=(e.friend?units:buildings).find(x=>x.id===e.source),z=(e.friend?buildings:units).find(x=>x.id===e.target);
  if(!a||!z||a.hp<=0||z.hp<=0)continue;
  if(e.hit>b.time+1e-8){waiting.push(e);continue}
  let before=z.hp;z.hp=Math.max(0,z.hp-e.damage);
  b.impacts.push({...e,z:{x:z.x,y:z.y},time:b.time,loss:before-z.hp,ko:z.hp===0});
 }b.pending=waiting.filter(e=>(e.friend?units:buildings).some(x=>x.id===e.source&&x.hp>0)&&(e.friend?buildings:units).some(x=>x.id===e.target&&x.hp>0));
 if(b.time>=120){status(b);b.finished=true;b.pending=[];return;}
 for(const u of units){u.prevX=u.x;u.prevY=u.y;if(u.hp<=0)continue;let d=TROOP[u.type],live=buildings.filter(q=>q.hp>0);if(!live.length)break;
  let targets=u.type==='giant'&&live.some(q=>DEF[q.type].damage)?live.filter(q=>DEF[q.type].damage):live;
  let t=targets.find(q=>q.id===u.target);if(!t){t=targets.slice().sort((a,c)=>distance(u,a)-distance(u,c)||a.id-c.id)[0];u.target=t.id;u.way=null}
  let dd=distance(u,t);
  if(dd<=d.range){u.way=null;if(u.next<=b.time){u.next=b.time+.9;launch(b,u,t,true,u.power??d.damage,u.type)}}else{
   if(!u.way||distance(u,u.way)<.045||!segmentClear(u,u.way,live,t.id)){u.way=approach(u,t,live,d);if(!u.way){ // If a wall actually blocks every path, attack the closest wall.
     let reachable=live.filter(o=>o.type==='wall'&&distance(u,o)<=d.range+.08).sort((a,c)=>distance(u,a)-distance(u,c));if(reachable.length&&u.next<=b.time){u.next=b.time+.9;launch(b,u,reachable[0],true,u.power??d.damage,u.type)}continue}}
   let wd=distance(u,u.way);if(wd>1e-8){let v=Math.min(wd,d.speed*dt);u.x+=(u.way.x-u.x)*v/wd;u.y+=(u.way.y-u.y)*v/wd}
  }
 }
 for(const t of buildings){if(t.hp<=0||!DEF[t.type].damage||t.next>b.time)continue;let d=DEF[t.type],u=units.filter(x=>x.hp>0&&distance(x,t)<=d.range).sort((a,c)=>distance(a,t)-distance(c,t)||a.id-c.id)[0];if(u){t.next=b.time+1.15;launch(b,t,u,false,d.damage*t.lv,t.type)}}
 status(b);if(b.pct===100||b.time>=120||!units.some(x=>x.hp>0)&&!Object.values(b.reserve).some(Boolean)&&units.length){b.finished=true;b.pending=[]}
}
// Defensive raids use only the fictional tactical grid. No real players or addresses.
const SHIELD_START=30*60*1000,SHIELD_AFTER=60*60*1000;
function defenseBattle(s,seed=1){
 const r=rng(seed),level=lvl(s),attacker=NAMES[Math.floor(r()*NAMES.length)]+' · '+EPITHETS[Math.floor(r()*EPITHETS.length)];
 let buildings=s.builds.map(q=>({id:q.id,type:q.type,x:q.x,y:q.y,lv:q.lv,hp:DEF[q.type].hp*q.lv,max:DEF[q.type].hp*q.lv,next:0}));
 let army={guard:1+Math.ceil(level/2)+(r()<.3?1:0),archer:1+Math.floor(level/3),giant:level>=3?Math.floor(level/3):0};
 let b=begin({name:'Pozuelo · defensa simulada',tier:level,seed,gold:0,grain:0,cups:0,builds:buildings},army);
 b.attacker=attacker;b.defense=true;let edge=Math.floor(r()*4),n=0;
 for(let k of ['giant','guard','archer'])while(b.reserve[k]){let c=4+(Math.floor(r()*5)+n++*2)%17;let [x,y]=edge===0?[0,c]:edge===1?[24,c]:edge===2?[c,0]:[c,24];deploy(b,k,x,y)}
 return b
}
function simulateDefense(s,seed){
 let b=defenseBattle(s,seed);for(let i=0;i<480&&!b.finished;i++)step(b);
 return {attacker:b.attacker,pct:b.pct,stars:b.stars,time:b.time,seed,remaining:b.units.filter(u=>u.hp>0).length,total:b.units.length,destroyed:b.enemy.builds.filter(q=>q.hp<=0).map(q=>({id:q.id,type:q.type})),won:b.stars===0}
}
function validDefenseSnapshot(r){if(!r||!Number.isInteger(r.seed)||r.seed<0||r.seed>0xffffffff||r.replayVersion!==1||!Array.isArray(r.buildings)||!r.buildings.length||r.buildings.length>400)return false;let ids=new Set(),tiles=new Set(),hall=0;for(let b of r.buildings){if(!b||!Object.hasOwn(DEF,b.type)||!Number.isInteger(b.id)||b.id<1||ids.has(b.id)||!Number.isInteger(b.x)||!Number.isInteger(b.y)||b.x<2||b.x>21||b.y<2||b.y>21||tiles.has(b.x+','+b.y)||!Number.isInteger(b.lv)||b.lv<1||b.lv>6)return false;ids.add(b.id);tiles.add(b.x+','+b.y);hall+=b.type==='hall'}return hall===1}
function defenseReplay(r){if(!validDefenseSnapshot(r))return null;let b=defenseBattle({builds:r.buildings},r.seed);if(b.attacker!==r.attacker)return null;b.replay=true;b.reportId=r.id;return b}
function maybeDefense(s,now=Date.now()){
 if(s.wins<1)return null;
 if(!Number.isFinite(s.shieldUntil)){s.shieldUntil=now+SHIELD_START;return null}
 if(now<s.shieldUntil||s.active&&!s.active.settled)return null;
 let seq=(s.defenseSeq||0)+1,seed=(Math.floor(now/1000)+seq*2654435761)>>>0,r=simulateDefense(s,seed);
 let gold=r.stars?Math.min(Math.floor(s.gold),100,Math.floor(s.gold*.06*r.pct/100)):0,grain=r.stars?Math.min(Math.floor(s.grain),80,Math.floor(s.grain*.06*r.pct/100)):0,cups=r.stars?Math.min(s.cups,8):0;
 s.gold-=gold;s.grain-=grain;s.cups-=cups;s.defenseSeq=seq;s.shieldUntil=now+SHIELD_AFTER;
 let report={...r,id:seq,at:now,gold,grain,cups,replayVersion:1,buildings:s.builds.map(({id,type,x,y,lv})=>({id,type,x,y,lv}))};s.defenseReports=s.defenseReports||[];s.defenseReports.unshift(report);s.defenseReports=s.defenseReports.slice(0,30);
 return report
}
const GOALS=[
 {id:'hall2',name:'Un pueblo en marcha',hint:'Ayuntamiento nivel 2',gold:100,grain:60,done:s=>lvl(s)>=2},
 {id:'firstWin',name:'El primer estandarte',hint:'Gana una incursión',gold:120,grain:70,done:s=>s.wins>=1},
 {id:'conquer',name:'Una aldea conquistada',hint:'Consigue tres estrellas',gold:150,grain:100,done:s=>conquests(s).length>0},
 {id:'research',name:'Manos de maestro',hint:'Investiga una mejora de tropa',gold:120,grain:100,done:s=>Object.keys(TROOP).some(k=>troopLevel(s,k)>1)},
 {id:'silver',name:'Entre los mejores',hint:'Asciende a Liga Plata',gold:180,grain:120,done:s=>s.cups>=140},
 {id:'gold',name:'Señor de Tierra de Campos',hint:'Alcanza Liga Oro',gold:250,grain:170,done:s=>s.cups>=420},
 {id:'hall3',name:'Villa en expansión',hint:'Ayuntamiento nivel 3',gold:100,grain:70,done:s=>lvl(s)>=3},
 {id:'fiveVillages',name:'Cinco estandartes',hint:'Conquista cinco aldeas diferentes',gold:120,grain:80,done:s=>conquests(s).length>=5},
 {id:'hall4',name:'La casa consistorial',hint:'Ayuntamiento nivel 4',gold:140,grain:90,done:s=>lvl(s)>=4},
 {id:'oak',name:'Señor del Roble',hint:'Alcanza Liga Roble',gold:180,grain:120,done:s=>s.cups>=840},
 {id:'fifteenVillages',name:'El señorío',hint:'Conquista quince aldeas diferentes',gold:180,grain:120,done:s=>conquests(s).length>=15},
 {id:'hall6',name:'La fortaleza de Pozuelo',hint:'Ayuntamiento nivel 6',gold:200,grain:140,done:s=>lvl(s)>=6},
 {id:'crown',name:'La Corona de Campos',hint:'Alcanza Liga Corona',gold:240,grain:160,done:s=>s.cups>=1400},
 {id:'legend',name:'Leyenda de la Orden',hint:'Alcanza Liga Leyenda',gold:300,grain:200,done:s=>s.cups>=2100}
];
function localDay(now){let d=new Date(now);return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')}
function goals(s,now=Date.now()){
 let day=localDay(now),g=s.goals||(s.goals={milestones:{},day:'',daily:null,pending:[]});
 g.milestones=g.milestones||{};g.pending=g.pending||[];
 if(!g.day||day>g.day){if(g.daily?.earned&&!g.daily.claimed)g.pending.push(g.daily.day);g.day=day;g.daily={day,earned:false,claimed:false};}
 for(let d of GOALS)if(!g.milestones[d.id]&&d.done(s))g.milestones[d.id]='earned';
 return g
}
function dailyWin(s,now=Date.now()){let g=goals(s,now);if(g.daily&&g.daily.day===localDay(now)&&!g.daily.claimed)g.daily.earned=true}
function goalRows(s,now=Date.now()){let g=goals(s,now);let rows=GOALS.map(({done,...r})=>({...r,status:g.milestones[r.id]||'locked'}));if(g.daily)rows.unshift({id:'daily@'+g.daily.day,name:'Incursión del día',hint:'Gana una incursión hoy. Opcional, sin rachas.',gold:80,grain:50,status:g.daily.claimed?'claimed':g.daily.earned?'earned':'locked'});for(let day of g.pending)rows.unshift({id:'daily@'+day,name:'Recompensa pendiente',hint:day,gold:80,grain:50,status:'earned'});return rows}
function collectGoal(s,id,now=Date.now()){let g=goals(s,now),row=goalRows(s,now).find(r=>r.id===id);if(!row||row.status!=='earned')return 'Recompensa no disponible';if(s.gold+row.gold>limit(s)||s.grain+row.grain>limit(s))return 'Haz sitio en el Pósito para recogerla íntegra';s.gold+=row.gold;s.grain+=row.grain;if(id.startsWith('daily@')){let day=id.slice(6);if(day===g.daily?.day)g.daily.claimed=true;else g.pending=g.pending.filter(d=>d!==day)}else g.milestones[id]='claimed';return ''}
// Portable saves accept whole home-state snapshots only. No silent replacement.
function exportVillage(s){if(s.active&&!s.active.settled)throw Error('Termina la incursión antes de copiar tu aldea');let state=JSON.parse(JSON.stringify(s));delete state.active;delete state.scouting;return JSON.stringify({game:'PozueloOfClans',format:1,state})}
const isObj=o=>!!o&&typeof o==='object'&&!Array.isArray(o);
const num=(v,min=0,max=1e15)=>typeof v==='number'&&Number.isFinite(v)&&v>=min&&v<=max;
const int=(v,min=0,max=1e9)=>Number.isInteger(v)&&v>=min&&v<=max;
const str=(v,max=120)=>typeof v==='string'&&v.length<=max;
const arr=(v,max)=>Array.isArray(v)&&v.length<=max;
const troops=(v,min=0,max=100)=>isObj(v)&&Object.keys(v).every(k=>Object.hasOwn(TROOP,k)&&int(v[k],min,max));
function readVillage(code){
 if(typeof code!=='string'||code.length>1500000)throw Error('Copia demasiado grande o no válida');
 let e=JSON.parse(code),v=e?.state;if(e?.game!=='PozueloOfClans'||e.format!==1||!isObj(v)||v.schema!==1)throw Error('No es una copia de Pozuelo');
 let need=(b)=>{if(!b)throw Error('La copia contiene datos incoherentes')};
 for(let k of ['gold','grain','last'])need(num(v[k]));
 for(let k of ['cups','wins','losses','nextId','searches'])need(int(v[k],k==='nextId'?1:0));
 need(arr(v.builds,400)&&v.builds.length>0&&v.builds.filter(b=>b?.type==='hall').length===1);
 let ids=new Set(),tiles=new Set();for(let b of v.builds){need(isObj(b)&&Object.hasOwn(DEF,b.type)&&int(b.id,1)&&int(b.x,2,21)&&int(b.y,2,21)&&int(b.lv,1,6)&&num(b.ready)&&!ids.has(b.id)&&!tiles.has(b.x+','+b.y));ids.add(b.id);tiles.add(b.x+','+b.y);for(let k of ['started','duration'])if(b[k]!=null)need(num(b[k]));}
 need(v.nextId>Math.max(...ids)&&v.builds.filter(b=>b.ready).length<=2&&v.gold<=limit(v)+1e-6&&v.grain<=limit(v)+1e-6);
 need(troops(v.army)&&Object.keys(TROOP).every(k=>int(v.army[k],0,100))&&arr(v.queue,100));for(let q of v.queue)need(isObj(q)&&Object.hasOwn(TROOP,q.type)&&num(q.ready));need(armyCount(v)<=slots(v));
 for(let k of ['lastArmy','tech'])if(v[k]!=null)need(troops(v[k],k==='tech'?1:0,k==='tech'?6:100));
 if(v.research!=null){let r=v.research;need(isObj(r)&&Object.hasOwn(TROOP,r.type)&&int(r.to,2,6)&&num(r.started)&&num(r.ready,r.started));}
 need(isObj(v.aliases)&&Object.entries(v.aliases).every(([k,n])=>v.builds.some(b=>String(b.id)===k&&b.type==='house')&&str(n,40)));
 need(arr(v.record,40)&&v.record.every(r=>isObj(r)&&str(r.name)&&int(r.pct,0,100)&&int(r.stars,0,3)&&typeof r.won==='boolean'&&int(r.delta,-1000,1000)));
 if(v.conquests!=null)need(arr(v.conquests,20000)&&v.conquests.every(r=>isObj(r)&&str(r.id)&&str(r.name)&&int(r.tier,1,6)&&num(r.at)));
 if(v.defenseReports!=null)need(arr(v.defenseReports,30)&&v.defenseReports.every(r=>isObj(r)&&str(r.attacker)&&int(r.pct,0,100)&&int(r.stars,0,3)&&num(r.gold,0,100)&&num(r.grain,0,80)&&int(r.cups,0,8)&&(r.replayVersion==null&&r.buildings==null||validDefenseSnapshot(r))));
 if(v.shieldUntil!=null)need(num(v.shieldUntil));if(v.defenseSeq!=null)need(int(v.defenseSeq));
 if(v.goals!=null){let g=v.goals,day=x=>str(x,10)&&/^\d{4}-\d{2}-\d{2}$/.test(x);need(isObj(g)&&day(g.day)&&isObj(g.milestones)&&Object.entries(g.milestones).every(([k,z])=>GOALS.some(q=>q.id===k)&&['earned','claimed'].includes(z))&&arr(g.pending,20000)&&g.pending.every(day)&&new Set(g.pending).size===g.pending.length&&isObj(g.daily)&&g.daily.day===g.day&&typeof g.daily.earned==='boolean'&&typeof g.daily.claimed==='boolean')}
 need(!v.active||v.active.settled===true);
 // A scouted offer is transient: it can be generated again. Avoid importing unvalidated enemy state.
 delete v.active;delete v.scouting;return v
}
function settle(s,b){if(b.settled)return null;b.settled=true;b.finished=true;status(b);for(let t in b.spent)s.army[t]=Math.max(0,s.army[t]-b.spent[t]);if(Object.values(b.spent).some(Boolean))s.lastArmy={...b.spent};let won=b.stars>0,loot=Math.floor(b.enemy.gold*b.pct/100),food=Math.floor(b.enemy.grain*b.pct/100),delta=won?b.enemy.cups*b.stars: -12;let bg=Math.floor(s.gold),bf=Math.floor(s.grain);credit(s,'gold',loot);credit(s,'grain',food);let lootReceived=Math.floor(s.gold)-bg,foodReceived=Math.floor(s.grain)-bf;let before=s.cups;s.cups=Math.max(0,s.cups+delta);s[won?'wins':'losses']++;let conquered=claim(s,b);let result={name:b.enemy.name,conquered,rivalTier:b.enemy.tier,fortified:!!b.enemy.fortified,layout:b.enemy.layout||null,scoutRules:b.enemy.scoutRules||1,clanId:b.enemy.clanId||null,pct:b.pct,stars:b.stars,loot,food,lootReceived,foodReceived,delta:s.cups-before,won};s.record.unshift(result);s.record=s.record.slice(0,40);if(won)dailyWin(s);goals(s);return result}
return {returnSummary,LAYOUTS,setRivalLayout,rivalRoads,landscapeLinks,upgradeInfo,scoutReport,exportVillage,readVillage,GOALS,goals,goalRows,collectGoal,dailyWin,DEF,TROOP,cap,fresh,tick,lvl,limit,slots,armyCount,upgrade,upgradeCost,upgradeDuration,rates,refillPlan,refill,train,add,troopLevel,troopStats,researchInfo,research,move,rename,rival,scout,league,armyPower,conquests,defenseBattle,simulateDefense,defenseReplay,validDefenseSnapshot,maybeDefense,SHIELD_START,SHIELD_AFTER,begin,deploy,step,status,settle,rng,segmentClear,radius}
})(); if(typeof module!=='undefined')module.exports=GAME;
