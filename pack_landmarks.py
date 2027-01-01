from pathlib import Path
from PIL import Image
import json,io,base64
p=Path('candidate-v32/sprites-v17.json'); d=json.loads(Path('sprites-v31.json').read_text())
for k in ['hall3','hall4','hall5','hall6','tower2','tower4','tower6']:
 src=Image.open('assets-hd/'+k+'.png').convert('RGBA')
 bounds=src.getchannel('A').getbbox()
 assert bounds[0]>2 and bounds[1]>2 and bounds[2]<382 and bounds[3]<382,(k,bounds)
 im=src.resize((320,320),Image.Resampling.LANCZOS)
 b=io.BytesIO();im.save(b,format='WEBP',quality=90,method=6,alpha_quality=100);d[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
p.write_text(json.dumps(d,separators=(',',':')))
