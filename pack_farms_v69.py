from pathlib import Path
import json,re,base64,io
from PIL import Image,ImageDraw
folder=Path('candidate-v69')
data=json.loads((folder/'sprites-v17.json').read_text());masks=json.loads((folder/'hit-masks.json').read_text())
p=folder/'template.html';s=p.read_text();i=s.index('const MENU_ART_TRANSFORMS=')+len('const MENU_ART_TRANSFORMS=');j=s.index(';\nconst G=GAME',i);bounds=json.loads(s[i:j])
contact=Image.new('RGB',(960,640),'#9dac75')
for n,k in enumerate(['farm','farm2','farm4']):
 old=Image.open(io.BytesIO(base64.b64decode(data[k].split(',')[1]))).convert('RGBA')
 new=Image.open('assets-v69/'+k+'.png').convert('RGBA');assert new.size==(384,384)
 oldbbox=old.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox();newbbox=new.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox()
 assert abs(oldbbox[3]/old.height-newbbox[3]/new.height)<.04,(k,oldbbox,newbbox)
 for row,im in enumerate([old,new]):
  z=im.copy();z.thumbnail((300,300));contact.paste(z,(n*320+(320-z.width)//2,row*320),z)
  ImageDraw.Draw(contact).text((n*320+7,row*320+7),('Antes ' if not row else 'Ahora ')+k,fill='#38291d')
 im=new.resize((320,320),Image.Resampling.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=90,method=6,alpha_quality=100);data[k]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX);masks[k]=[sum(1<<x for x in range(32) if a.getpixel((x,y))>=65) for y in range(32)]
 x0,y0,x1,y1=im.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox();w,h=im.size
 scale=min(2.6,.88/max((x1-x0)/w,(y1-y0)/h));dx=(.5-(x1+x0)/2/w)*scale*100;dy=(.5-(y1+y0)/2/h)*scale*100
 bounds[k]=f'translate({dx:.2f}%,{dy:.2f}%) scale({scale:.3f})'
 print(k,oldbbox,newbbox,len(o.getvalue()))
contact.save('/tmp/poz-farms69b-contact.jpg',quality=96)
(folder/'sprites-v17.json').write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False));(folder/'hit-masks.json').write_text(json.dumps(masks,separators=(',',':')))
p.write_text((s[:i]+json.dumps(bounds,separators=(',',':'))+s[j:]).replace('V68.0','V69.0'))
