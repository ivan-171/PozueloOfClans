"""Generate/test CSS transforms from original sprite transparency.
The compact menu uses the same encoded images as the map, not a second asset pack."""
import json,re,base64,io
from pathlib import Path
from PIL import Image
root=Path(__file__).parent
import sys
folder=Path(sys.argv[1]) if len(sys.argv)>1 else root
data=json.loads((folder/'sprites-v17.json').read_text())
m={}
for k,v in data.items():
 if k.endswith(('walk1','walk2','strike1','strike2')):continue
 im=Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGBA')
 x0,y0,x1,y1=im.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox()
 w,h=im.size
 scale=min(2.6,.88/max((x1-x0)/w,(y1-y0)/h))
 dx=(.5-(x1+x0)/2/w)*scale*100;dy=(.5-(y1+y0)/2/h)*scale*100
 t=f'translate({dx:.2f}%,{dy:.2f}%) scale({scale:.3f})'
 tx,ty,z=map(float,re.findall(r'[-+]?[0-9]+(?:\.[0-9]+)?',t));a=[.5+(x0/w-.5)*z+tx/100,.5+(y0/h-.5)*z+ty/100,.5+(x1/w-.5)*z+tx/100,.5+(y1/h-.5)*z+ty/100]
 assert min(a)>=.04 and max(a)<=.96,(k,a)
 m[k]=t
s=(folder/'template.html').read_text();i=s.index('const MENU_ART_TRANSFORMS=')+len('const MENU_ART_TRANSFORMS=');j=s.index(';\nconst G=GAME',i);assert json.loads(s[i:j])==m,'template transforms differ'
print('PASS',len(m),'menu crops stay within icon box; source images reused')
