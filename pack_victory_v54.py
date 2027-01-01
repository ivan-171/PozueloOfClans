from pathlib import Path
import base64,json,io
from PIL import Image
folder=Path('candidate-v54')
p=folder/'sprites-v17.json';d=json.loads(p.read_text());m=json.loads((folder/'hit-masks.json').read_text())
for name in ['victory_pennant','victory_stone','victory_monument']:
 im=Image.open('assets-hd/'+name+'.png').convert('RGBA').resize((320,320),Image.Resampling.LANCZOS)
 o=io.BytesIO();im.save(o,'WEBP',quality=84,method=6);d[name]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX);m[name]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
p.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False));(folder/'hit-masks.json').write_text(json.dumps(m,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a="function drawAnimal(o){"
b="""function victoryNote(count){return count===1?'Nuevo pendón de victoria en la plaza':count===5?'Nuevo monumento de piedra en la plaza':count===15?'Nueva copa de conquistas en la plaza':''}
function victoryArt(count){return count>=15?'victory_monument':count>=5?'victory_stone':count>=1?'victory_pennant':null}
function victoryCivic(layout,bs,animals,count){let art=victoryArt(count),hall=bs.find(b=>b.type==='hall');if(!art||!hall)return null;let occupied=new Set(animals.map(a=>a.index)),q=layout.details.map((d,i)=>({d,i,distance:Math.hypot(d.x-hall.x,d.y-hall.y)})).filter(a=>!occupied.has(a.i)&&a.distance>=1.85&&a.distance<=8&&animals.every(p=>Math.hypot(p.x-a.d.x,p.y-a.d.y)>=1.25)).sort((a,b)=>a.distance-b.distance||a.i-b.i)[0];return q?{x:q.d.x,y:q.d.y,index:q.i,art,civic:true}:null}
const civicCache=new WeakMap();function getVictoryCivic(layout,bs,animals,count){let art=victoryArt(count),q=civicCache.get(layout);if(!q||q.art!==art){q={art,value:victoryCivic(layout,bs,animals,count)};civicCache.set(layout,q)}return q.value}
function drawCivic(o){let p=project(o.x,o.y),z=S*5.94,i=sprites[o.art];if(!i?.complete||!i.naturalWidth)return;spriteShadow(o.art,p,z);ctx.drawImage(i,p.x-z*.5,p.y-z*.70,z,z)}
function drawAnimal(o){"""
assert a in s;s=s.replace(a,b,1)
a="drawNaturalDetails(landscape,mode==='home'?getLivestock(landscape,terrainBuildings).map(a=>a.index):[]);"
b="let animals=mode==='home'?getLivestock(landscape,terrainBuildings):[],civic=mode==='home'?getVictoryCivic(landscape,terrainBuildings,animals,(s.conquests||[]).length):null;drawNaturalDetails(landscape,[...animals.map(a=>a.index),...(civic?[civic.index]:[])]);"
assert a in s;s=s.replace(a,b,1)
a="if(mode==='home'){let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true})),...depthTrees,...getLivestock(getLandscape(bs,ownTerrain,biome,bi),bs).map(a=>livestockPosition(a,performance.now()/1000,reduced))];"
b="if(mode==='home'){let land=getLandscape(bs,ownTerrain,biome,bi),animals=getLivestock(land,bs),civic=getVictoryCivic(land,bs,animals,(s.conquests||[]).length);let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true})),...depthTrees,...animals.map(a=>livestockPosition(a,performance.now()/1000,reduced)),...(civic?[civic]:[])];"
assert a in s;s=s.replace(a,b,1)
a="o.tree?drawDepthTree(o,subjects,bi,biome):o.b?building(o.b,true):o.decor?scenicProp(o):o.animal?drawAnimal(o):drawCitizen(o)"
b="o.tree?drawDepthTree(o,subjects,bi,biome):o.b?building(o.b,true):o.decor?scenicProp(o):o.animal?drawAnimal(o):o.civic?drawCivic(o):drawCitizen(o)"
assert a in s;s=s.replace(a,b,1)
a="moving,buildType,Boolean(surfaceImage.complete"
b="moving,buildType,mode==='home'?victoryArt((s.conquests||[]).length):null,Boolean(surfaceImage.complete"
assert a in s;s=s.replace(a,b,1)
a='(r.conquered?\'<p class="conquest-win">⚑ Nueva aldea conquistada · registrada en Liga</p>\':\'\')+((q.lostGold'
b='(r.conquered?\'<p class="conquest-win">⚑ Nueva aldea conquistada · registrada en Liga</p>\':\'\')+(r.conquered&&victoryNote((s.conquests||[]).length)?\'<p class="conquest-win">\'+victoryNote((s.conquests||[]).length)+\'</p>\':\'\')+((q.lostGold'
assert a in s;s=s.replace(a,b,1)
s=s.replace('V53.0','V54.0');p.write_text(s)
