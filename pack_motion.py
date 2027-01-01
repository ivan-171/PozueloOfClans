from pathlib import Path
from PIL import Image
import json,io,base64
p=Path('candidate-v31/sprites-v17.json'); d=json.loads(Path('sprites-v30.json').read_text())
for typ in ['guard','archer','giant']:
 for pose in ['walk1','walk2','strike1','strike2']:
  k=typ+'_'+pose;im=Image.open('assets-hd/'+k+'.png').convert('RGBA').resize((192,192),Image.Resampling.LANCZOS)
  b=io.BytesIO();im.save(b,format='WEBP',quality=90,method=6,alpha_quality=100);d[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
p.write_text(json.dumps(d,separators=(',',':')))
