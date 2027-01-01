from pathlib import Path
from PIL import Image
import json,base64,io
f=Path('candidate-v63');d=json.loads((f/'sprites-v17.json').read_text());m=json.loads((f/'hit-masks.json').read_text());p=f/'template.html';s=p.read_text()
a=s.index('const MENU_ART_TRANSFORMS=')+len('const MENU_ART_TRANSFORMS=');b=s.index(';\nconst G=GAME',a);transforms=json.loads(s[a:b]);tops={}
for k in ['house4','house_lime4','house_adobe4']:
 im=Image.open('assets-v63/'+k+'.png').convert('RGBA');box=im.getchannel('A').point(lambda a:255 if a>35 else 0).getbbox();print(k,box);assert min(box[0],box[1],384-box[2],384-box[3])>=10
 im=im.resize((320,320),Image.Resampling.LANCZOS);o=io.BytesIO();im.save(o,'WEBP',quality=90,method=6,alpha_quality=100);d[k]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
 alpha=im.getchannel('A');small=alpha.resize((32,32),Image.Resampling.BOX);m[k]=[sum(1<<x for x in range(32) if small.getpixel((x,y))>=65) for y in range(32)]
 x0,y0,x1,y1=alpha.point(lambda q:255 if q>35 else 0).getbbox();w,h=im.size
 q=min(2.6,.88/max((x1-x0)/w,(y1-y0)/h));dx=(.5-(x1+x0)/2/w)*q*100;dy=(.5-(y1+y0)/2/h)*q*100
 transforms[k]=f'translate({dx:.2f}%,{dy:.2f}%) scale({q:.3f})';tops[k]=y0/h
(f/'sprites-v17.json').write_text(json.dumps(d,separators=(',',':')));(f/'hit-masks.json').write_text(json.dumps(m,separators=(',',':')))
s=s[:a]+json.dumps(transforms,separators=(',',':'))+s[b:];s=s.replace("return variant+(b.lv>=2?'2':'')","return variant+(b.lv>=4?'4':b.lv>=2?'2':'')",1)
s=s.replace('function building(b,isHome)', 'const houseTopV63='+json.dumps(tops,separators=(',',':'))+';\nfunction building(b,isHome)',1)
a='let artName=spriteFor(b),frame=artFrame(artName),art=sprites[artName]||sprites[type];'
b=a+'if(houseTopV63[artName]!==undefined)h=Math.max(h,frame.scale*(frame.anchor-houseTopV63[artName])-.45);'
assert a in s;s=s.replace(a,b,1)
s=s.replace('V62.0','V63.0')
p.write_text(s)
