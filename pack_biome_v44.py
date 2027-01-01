from pathlib import Path
import base64,json,io
from PIL import Image,ImageDraw
folder=Path('candidate-v44');data=json.loads((folder/'sprites-v17.json').read_text())
kinds=['tree','tree_oak','tree_poplar','tree_dry'];sheet=Image.new('RGB',(640,180),'#e3d3ae');draw=ImageDraw.Draw(sheet)
for i,k in enumerate(kinds):
 im=Image.open('assets-hd/'+k+'.png').convert('RGBA')
 if k!='tree':
  im=im.resize((320,320),Image.Resampling.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=84,method=6);data[k]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 im.thumbnail((150,150));sheet.paste(im,(i*160,0),im);draw.text((i*160+5,155),k,fill='#493c2a')
sheet.save('/tmp/v44-trees.png')
(folder/'sprites-v17.json').write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
masks={};bounds={}
for k,v in data.items():
 im=Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGBA');a=im.getchannel('A').resize((32,32),Image.Resampling.BOX)
 masks[k]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
 if k.endswith(('walk1','walk2','strike1','strike2')):continue
 x0,y0,x1,y1=im.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox();w,h=im.size
 scale=min(2.6,.88/max((x1-x0)/w,(y1-y0)/h));dx=(.5-(x1+x0)/2/w)*scale*100;dy=(.5-(y1+y0)/2/h)*scale*100
 bounds[k]=f'translate({dx:.2f}%,{dy:.2f}%) scale({scale:.3f})'
(folder/'hit-masks.json').write_text(json.dumps(masks,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a=s.index('const MENU_ART_TRANSFORMS=')+len('const MENU_ART_TRANSFORMS=');b=s.index(';\nconst G=GAME',a)
s=s[:a]+json.dumps(bounds,separators=(',',':'))+s[b:]
a="function tree(x,y,scale=1){let p=project(x,y);if(sprites.tree?.complete&&sprites.tree.naturalWidth){let z=S*5.94*scale;spriteShadow('tree',p,z);"
b="""function treeStyle(bi,x,y,z){let h=Math.imul(Math.round(x*1000),73856093)^Math.imul(Math.round(y*1000),19349663)^Math.round(z*7381),n=(h>>>0)%100;if(bi===1)return n<80?'tree_oak':n<95?'tree':'tree_poplar';if(bi===2)return n<77?'tree_dry':n<93?'tree_poplar':'tree_oak';return n<49?'tree':n<78?'tree_poplar':n<94?'tree_oak':'tree_dry'}
function tree(x,y,scale=1,art='tree'){let p=project(x,y),i=sprites[art]?.complete&&sprites[art].naturalWidth?sprites[art]:sprites.tree;if(i?.complete&&i.naturalWidth){let z=S*5.94*scale;spriteShadow(i===sprites[art]?art:'tree',p,z);"""
assert a in s;s=s.replace(a,b)
a="ctx.drawImage(sprites.tree,p.x-z*.5,p.y-z*.70,z,z);return}"
assert a in s;s=s.replace(a,"ctx.drawImage(i,p.x-z*.5,p.y-z*.70,z,z);return}",1)
a="landscape.planted.forEach(({x,y,z})=>tree(x,y,(.85+z*.82)*biome.treeScale))"
b="landscape.planted.forEach(({x,y,z})=>tree(x,y,(.85+z*.82)*biome.treeScale,treeStyle(bi,x,y,z)))"
assert a in s;s=s.replace(a,b,1)
a="['tree','shrub','flowers','rock','woodpile','haycart'].map(k=>Boolean(sprites[k]?.complete&&sprites[k].naturalWidth))"
b="['tree','tree_oak','tree_poplar','tree_dry','shrub','flowers','rock','woodpile','haycart'].map(k=>Boolean(sprites[k]?.complete&&sprites[k].naturalWidth))"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V43.0','V44.0')
p.write_text(s)
