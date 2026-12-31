"""Generate compact hit masks from authored sprite transparency; UI-only."""
from pathlib import Path
import base64,json
from PIL import Image
from io import BytesIO
s=json.loads(Path('sprites-v17.json').read_text())
masks={}
for key,uri in s.items():
 im=Image.open(BytesIO(base64.b64decode(uri.split(',')[1]))).convert('RGBA')
 a=im.getchannel('A').resize((32,32),Image.Resampling.BOX)
 rows=[]
 for y in range(32):
  mask=sum(1<<x for x in range(32) if a.getpixel((x,y))>=65)
  rows.append(mask)
 masks[key]=rows
Path('hit-masks.json').write_text(json.dumps(masks,separators=(',',':')))
print(len(masks),'masks')
