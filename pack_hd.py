from pathlib import Path
import base64,json,io
from PIL import Image,ImageFilter
source=Path('sprites-v29.json')
old=json.loads(source.read_text())
assert len(old)==31
out={}
for name,uri in old.items():
 p=Path('assets-hd')/(name+'.png')
 assert p.exists(),name
 im=Image.open(p).convert('RGBA')
 ref=Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1])))
 # supersampled source, downsize to 320 for crisp detail in mobile zoom.
 im=im.resize((320,320),Image.Resampling.LANCZOS)
 b=io.BytesIO();im.save(b,format='WEBP',quality=90,method=6,alpha_quality=100)
 out[name]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
 print(name,ref.size,im.size,len(b.getvalue()))
for name in ['shrub','rock','flowers','woodpile','haycart']:
 im=Image.open(Path('assets-hd')/(name+'.png')).convert('RGBA').resize((320,320),Image.Resampling.LANCZOS)
 b=io.BytesIO();im.save(b,format='WEBP',quality=90,method=6,alpha_quality=100)
 out[name]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
Path('candidate-v30/sprites-v17.json').write_text(json.dumps(out,separators=(',',':')))
