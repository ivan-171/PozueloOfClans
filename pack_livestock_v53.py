from pathlib import Path
import base64,json,io
from PIL import Image
folder=Path('candidate-v53')
p=folder/'sprites-v17.json';d=json.loads(p.read_text());m=json.loads((folder/'hit-masks.json').read_text())
for name in ['sheep','hen','goat']:
 im=Image.open('assets-hd/'+name+'.png').convert('RGBA').resize((320,320),Image.Resampling.LANCZOS)
 o=io.BytesIO();im.save(o,'WEBP',quality=84,method=6);d[name]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX);m[name]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
p.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False));(folder/'hit-masks.json').write_text(json.dumps(m,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a="function drawNaturalDetails(layout){for(let d of layout.details){"
b="""function livestockPlan(layout,bs){let out=[],used=new Set();for(let [type,owner] of [['sheep','farm'],['goat','farm'],['hen','house'],['hen','house']]){let buildings=bs.filter(b=>b.type===owner);if(!buildings.length)continue;let choices=layout.details.map((d,i)=>({d,i,score:Math.min(...buildings.map(b=>Math.hypot(d.x-b.x,d.y-b.y)))})).filter(q=>!used.has(q.i)&&q.score>=1.85&&q.score<=7&&out.every(a=>Math.hypot(q.d.x-a.x,q.d.y-a.y)>=1.25)).sort((a,b)=>a.score-b.score||a.i-b.i);if(!choices.length)continue;let q=choices[0];used.add(q.i);out.push({x:q.d.x,y:q.d.y,type,index:q.i,phase:(q.i*17%23)/23})}return out}
function livestockPosition(a,t,reduce=false){if(reduce)return {...a,animal:true};let ang=(t/16+a.phase)*Math.PI*2;return {...a,x:a.x+.19*Math.sin(ang),y:a.y+.16*Math.cos(ang),flip:Math.cos(ang)<0,animal:true}}
const livestockCache=new WeakMap();function getLivestock(layout,bs){let p=livestockCache.get(layout);if(!p){p=livestockPlan(layout,bs);livestockCache.set(layout,p)}return p}
function drawAnimal(o){let p=project(o.x,o.y),i=sprites[o.type],z=S*(o.type==='hen'?7.9:6.25);if(!i?.complete||!i.naturalWidth)return;ellipse({x:p.x+S*.04,y:p.y+S*.03},S*(o.type==='hen'?.13:.26),S*.10,'#4c472e60');ctx.save();ctx.translate(p.x,p.y);if(o.flip)ctx.scale(-1,1);ctx.drawImage(i,-z*.5,-z*.70,z,z);ctx.restore()}
function drawNaturalDetails(layout,omit=[]){let skipped=new Set(omit);for(let [idx,d] of layout.details.entries()){if(skipped.has(idx))continue;"""
assert a in s;s=s.replace(a,b,1)
a="drawNaturalDetails(landscape);landscape.planted"
b="drawNaturalDetails(landscape,mode==='home'?getLivestock(landscape,terrainBuildings).map(a=>a.index):[]);landscape.planted"
assert a in s;s=s.replace(a,b,1)
a="let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true})),...depthTrees];"
b="let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true})),...depthTrees,...getLivestock(getLandscape(bs,ownTerrain,biome,bi),bs).map(a=>livestockPosition(a,performance.now()/1000,reduced))];"
assert a in s;s=s.replace(a,b,1)
a="o.tree?drawDepthTree(o,subjects,bi,biome):o.b?building(o.b,true):o.decor?scenicProp(o):drawCitizen(o)"
b="o.tree?drawDepthTree(o,subjects,bi,biome):o.b?building(o.b,true):o.decor?scenicProp(o):o.animal?drawAnimal(o):drawCitizen(o)"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V52.0','V53.0');p.write_text(s)
