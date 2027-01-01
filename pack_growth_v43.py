from pathlib import Path
import json,re,base64,io
from PIL import Image,ImageDraw
folder=Path('candidate-v43');data=json.loads((folder/'sprites-v17.json').read_text())
kinds=['farm','well','store_graner','tavern','barracks','chapel','forge']
contact=Image.new('RGB',(3*150,7*145),'#e3d3ae');draw=ImageDraw.Draw(contact)
for row,kind in enumerate(kinds):
 for col,lv in enumerate(['','2','4']):
  key=kind+lv;im=Image.open('assets-hd/'+key+'.png').convert('RGBA')
  if lv:
   im=im.resize((320,320),Image.Resampling.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=85,method=6);data[key]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
  im.thumbnail((130,130));contact.paste(im,(col*150+10,row*145),im);draw.text((col*150+5,row*145+126),key,fill='#493c2a')
contact.save('/tmp/growth-v43-contact.png')
(folder/'sprites-v17.json').write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
masks={};bounds={}
for k,v in data.items():
 im=Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGBA')
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX)
 masks[k]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
 if k.endswith(('walk1','walk2','strike1','strike2')):continue
 x0,y0,x1,y1=im.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox();w,h=im.size
 scale=min(2.6,.88/max((x1-x0)/w,(y1-y0)/h));dx=(.5-(x1+x0)/2/w)*scale*100;dy=(.5-(y1+y0)/2/h)*scale*100
 bounds[k]=f'translate({dx:.2f}%,{dy:.2f}%) scale({scale:.3f})'
(folder/'hit-masks.json').write_text(json.dumps(masks,separators=(',',':')))
p=folder/'template.html';s=p.read_text()
a=s.index('const MENU_ART_TRANSFORMS=')+len('const MENU_ART_TRANSFORMS=');b=s.index(';\nconst G=GAME',a)
s=s[:a]+json.dumps(bounds,separators=(',',':'))+s[b:]
a="if(b.type==='store')return 'store_graner';"
b="if(['farm','well','store','tavern','barracks','chapel','forge'].includes(b.type)){let art=b.type==='store'?'store_graner':b.type;return art+(b.lv>=4?'4':b.lv>=2?'2':'')}"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V42.0','V43.0')
p.write_text(s)
