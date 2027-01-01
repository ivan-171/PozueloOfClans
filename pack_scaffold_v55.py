from pathlib import Path
import base64,json,io
from PIL import Image
folder=Path('candidate-v55')
p=folder/'sprites-v17.json';d=json.loads(p.read_text());m=json.loads((folder/'hit-masks.json').read_text())
for name in ['scaffold_small','scaffold_standard','scaffold_tall']:
 im=Image.open('assets-hd/'+name+'.png').convert('RGBA').resize((320,320),Image.Resampling.LANCZOS)
 o=io.BytesIO();im.save(o,'WEBP',quality=84,method=6);d[name]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX);m[name]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
p.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False));(folder/'hit-masks.json').write_text(json.dumps(m,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a="function building(b,isHome){"
b="""function workArt(type,lv){if(type==='farm')return {art:'haycart',scale:3.1,anchor:.70,offset:true};if(type==='wall'||type==='well'||type==='cannon')return {art:'scaffold_small',scale:5.94*(type==='wall'?1:type==='well'?1.32:1.26),anchor:.70};if(type==='tower'||(type==='hall'&&lv>=3))return {art:'scaffold_tall',scale:5.94*5.3/4.2*(type==='hall'&&lv>=6?1.12:1),anchor:.731442};return {art:'scaffold_standard',scale:5.94,anchor:.70}}
function drawWorksite(b){let f=workArt(b.type,b.lv),sprite=sprites[f.art];if(!sprite?.complete||!sprite.naturalWidth)return false;let p=f.offset?project(b.x+.6,b.y+.68):project(b.x,b.y),z=S*f.scale;ctx.save();ctx.globalAlpha=.95;ctx.drawImage(sprite,p.x-z*.5,p.y-z*f.anchor,z,z);ctx.restore();return true}
function building(b,isHome){"""
assert a in s;s=s.replace(a,b,1)
a="if(isHome&&b.ready){let sc=type==='wall'?.56:1.04;"
b="if(isHome&&b.ready){if(!drawWorksite(b)){let sc=type==='wall'?.56:1.04;"
assert a in s;s=s.replace(a,b,1)
a="for(let z of [.40,h*.65])for(let k of [-sc,sc]){line([project(x-sc,y+k,z),project(x+sc,y+k,z)],'#ba8d55',Math.max(1,S*.07));line([project(x+k,y-sc,z),project(x+k,y+sc,z)],'#ba8d55',Math.max(1,S*.07))}\n let p="
b="for(let z of [.40,h*.65])for(let k of [-sc,sc]){line([project(x-sc,y+k,z),project(x+sc,y+k,z)],'#ba8d55',Math.max(1,S*.07));line([project(x+k,y-sc,z),project(x+k,y+sc,z)],'#ba8d55',Math.max(1,S*.07))}}\n let p="
assert a in s;s=s.replace(a,b,1)
s=s.replace('V54.0','V55.0');p.write_text(s)
