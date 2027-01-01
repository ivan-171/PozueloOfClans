from PIL import Image
from pathlib import Path
import base64,io,json
d=json.loads(Path('sprites-v17.json').read_text())
for kind in ['guard','archer','giant']:
 for pose in ['', '_walk1','_walk2','_strike1','_strike2']:
  k=kind+pose;im=Image.open('assets-v60/'+k+'.png').convert('RGBA')
  assert im.size==(256,256);alpha=im.getchannel('A');box=alpha.getbbox()
  assert box and min(box[0],box[1],256-box[2],256-box[3])>=10,(k,box)
  assert box[3]/256>.70 and box[3]/256<.87,(k,box)
  im=im.resize((192,192),Image.Resampling.LANCZOS);b=io.BytesIO();im.save(b,format='WEBP',quality=92,method=6,alpha_quality=100)
  d[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
  print(k,box,len(b.getvalue()))
Path('candidate-v60/sprites-v17.json').write_text(json.dumps(d,separators=(',',':')))
