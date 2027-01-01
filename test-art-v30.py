from pathlib import Path
import base64,io,json
from PIL import Image
root=Path(__file__).parent
EXPECTED={'engine.js': '796f1fceb8e71f5a7dd0acf5522c7dd793b62668d73fe4cbfa09e827251f78f9', 'roads.json': 'be7c6e84dc87fbec9b61a91abce2acc63c274bd57bee28801b1001f09f685e51', 'footprints-v2.json': '2d124565ddf129c97be3d795645d9af26e09d1adfa32b70e54252f6c07c2fc54'}
before=json.loads((root/'sprites-v29.json').read_text())
after=json.loads((root/'sprites-v17.json').read_text())
assert set(before).issubset(after) and len(after)==36
n=0
for k,b in before.items():
 old=Image.open(io.BytesIO(base64.b64decode(b.split(',')[1]))).convert('RGBA')
 new=Image.open(io.BytesIO(base64.b64decode(after[k].split(',')[1]))).convert('RGBA')
 assert new.size==(320,320) and new.getchannel('A').getbbox()
 # preserve central anchor and no cropped foreground; a few deliberately tall models can approach top.
 ob=old.getchannel('A').point(lambda a:255 if a>65 else 0).getbbox()
 nb=new.getchannel('A').point(lambda a:255 if a>65 else 0).getbbox()
 od=[a/old.width for a in ob];nd=[a/new.width for a in nb]
 # New tree expanded crown intentionally; feet/base remain aligned.
 assert abs(od[3]-nd[3])<.07,(k,od,nd)
 if k!='tree':assert max(abs(a-b) for a,b in zip(od,nd))<.08,(k,od,nd)
 n+=1
import hashlib
for filename,expected in EXPECTED.items(): assert hashlib.sha256((root/filename).read_bytes()).hexdigest()==expected,(filename,expected)
print('PASS',n,'original miniatures; alpha anchors, engine, roads, geometry unchanged')
