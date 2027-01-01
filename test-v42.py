from fontTools.ttLib import TTFont
import io,base64,re
from pathlib import Path
s=(Path(__file__).parent/'template.html').read_text()
m=re.findall(r'@font-face\{font-family:"(.+?)";font-weight:(\d+);.*?base64,([^)]*)\)',s)
assert len(m)==3
required=set(ord(c) for c in 'ÁÉÍÓÚÜÑáéíóúüñ¡¿0123456789Pozuelo Liga Siguiente rival Construcción')
for name,weight,data in m:
 f=TTFont(io.BytesIO(base64.b64decode(data)))
 cmap=f.getBestCmap();assert required.issubset(cmap), (name,required-set(cmap))
 assert f['name'].getDebugName(1)==name
 assert f['name'].getDebugName(6).startswith(name.replace(' ',''))
 assert len(data)<50000, len(data)
 print(name,weight,len(data),'Spanish glyphs + renamed')
assert 'OFL' in (Path(__file__).parent/'OFL-Campos-Ledger.txt').read_text() or 'Open Font License' in (Path(__file__).parent/'OFL-Campos-Ledger.txt').read_text()
assert 'Open Font License' in (Path(__file__).parent/'OFL-Campos-Chronicle.txt').read_text()
print('PASS')
