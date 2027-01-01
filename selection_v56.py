from pathlib import Path
p=Path('candidate-v56/template.html');s=p.read_text()
a="function clampPan(){"
b="""function revealDelta(px,py,w,h){let mx=Math.min(76,w*.24),top=Math.min(100,h*.31),bottom=Math.min(86,h*.27),cx=w/2,cy=(top+h-bottom)/2;return {x:px<mx||px>w-mx?cx-px:0,y:py<top||py>h-bottom?cy-py:0}}
function focusSelectedBuilding(){if(mode!=='home'||!S||!W||!H)return;let b=s.builds.find(x=>x.id===sel);if(!b)return;let height=b.type==='hall'?(b.lv>=6?1.55:1.0):b.type==='tower'?1.1:b.type==='farm'||b.type==='wall'?.18:.65,p=project(b.x,b.y,height),q=revealDelta(p.x,p.y,W,H);if(q.x||q.y){pan.x+=q.x;pan.y+=q.y;clampPan()}}
function clampPan(){"""
assert a in s;s=s.replace(a,b,1)
a="case 'sel':sel=+p;moving=false;break;"
b="case 'sel':sel=+p;moving=false;focusSelectedBuilding();break;"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V55.0','V56.0');p.write_text(s)
