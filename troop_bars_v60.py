from pathlib import Path
from PIL import Image
import json
p=Path('candidate-v60/template.html');s=p.read_text()
top={f.stem:Image.open(f).getchannel('A').getbbox()[1]/256 for f in Path('assets-v60').glob('*.png')}
fn="""const troopTopV60=TOPS;
function troopMetrics(type,art,scale,bob=0){let z=scale*(type==='giant'?3.9:3.45),t=troopTopV60[art]??troopTopV60[type]??.22;return {z,barY:z*(t-.78)+bob-Math.max(4,scale*.21)}}
""".replace('TOPS',json.dumps(top,separators=(',',':')))
s=s.replace('function troopPose(',fn+'function troopPose(',1)
s=s.replace("z=S*(u.type==='giant'?3.9:3.45),sprite=", "z=troopMetrics(u.type,art,S,bob).z,sprite=",1)
a="let q=project(x,y,u.type==='giant'?1.55:1.24),bw=Math.max(14,S*.91);"
b="let moved=Math.hypot(u.x-(u.prevX??u.x),u.y-(u.prevY??u.y))>.001,bob=!reduced&&moved?Math.sin(et*18+u.id)*S*.045:0,art=troopPose(u,battle,et,moved,reduced),m=troopMetrics(u.type,art,S,bob),q=project(x,y),bw=Math.max(14,S*.91);q.y+=m.barY;"
assert a in s;s=s.replace(a,b,1)
p.write_text(s)
