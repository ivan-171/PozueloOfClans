from pathlib import Path
import base64,json,io
from PIL import Image
folder=Path('candidate-v48')
p=folder/'sprites-v17.json';d=json.loads(p.read_text());m=json.loads((folder/'hit-masks.json').read_text())
for name in ['ruin_adobe','ruin_stone','ruin_wall','ruin_well','ruin_field','ruin_cannon']:
 im=Image.open('assets-hd/'+name+'.png').convert('RGBA').resize((320,320),Image.Resampling.LANCZOS)
 o=io.BytesIO();im.save(o,'WEBP',quality=85,method=6);d[name]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX);m[name]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
p.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False))
(folder/'hit-masks.json').write_text(json.dumps(m,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a="function building(b,isHome){"
b="""function ruinArt(type){return type==='wall'?'ruin_wall':type==='well'?'ruin_well':type==='farm'?'ruin_field':type==='cannon'?'ruin_cannon':['hall','tower','chapel','barracks'].includes(type)?'ruin_stone':'ruin_adobe'}
function building(b,isHome){"""
assert a in s;s=s.replace(a,b,1)
a="if(dead){let r=G.rng("
b="if(dead){let k=ruinArt(type),art=sprites[k];if(art?.complete&&art.naturalWidth){let z=S*5.94*(type==='hall'?1.25:type==='tower'?1.05:1);ctx.drawImage(art,p.x-z*.5,p.y-z*.70,z,z);return}let r=G.rng("
assert a in s;s=s.replace(a,b,1)
s=s.replace('V47.0','V48.0');p.write_text(s)
