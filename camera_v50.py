from pathlib import Path
p=Path('candidate-v50/template.html');s=p.read_text()
a=s.index('function cameraGoal(');b=s.index('function trackFight(',a)
s=s[:a]+"""function cameraSubjects(units,builds=[]){let living=units.filter(u=>u.hp>0);if(!living.length)return [];let targets=new Set();for(let u of living){let b=builds.find(b=>b.id===u.target&&b.hp>0);if(b&&Math.hypot(u.x-b.x,u.y-b.y)<=6)targets.add(b)}return [...living,...targets]}
function cameraGoal(units,w,h,builds=[]){let subjects=cameraSubjects(units,builds);if(!subjects.length)return null;let x=subjects.map(u=>u.x-u.y),y=subjects.map(u=>(u.x+u.y-24)*.49),loX=Math.min(...x),hiX=Math.max(...x),loY=Math.min(...y),hiY=Math.max(...y),base=Math.min(w/49,h/27);let maxZ=Math.min(w/(hiX-loX+10)/base,h/(hiY-loY+10)/base,2.6),z=[2.6,2.34,2.08,1.8,1.55,1.28].find(v=>v<=maxZ)||Math.max(.8,Math.floor(maxZ*10)/10);let scale=base*z;return {zoom:z,x:-(hiX+loX)*.5*scale,y:-(hiY+loY)*.5*scale}}
"""+s[b:]
a="followTarget=cameraGoal(battle.units,w,h);if(followTarget&&Math.abs(zoom-followTarget.zoom)>.2)zoom=followTarget.zoom}if(followTarget){let target=followTarget,dx=target.x-pan.x,dy=target.y-pan.y;"
b="followTarget=cameraGoal(battle.units,w,h,battle.enemy.builds);if(followTarget&&Math.abs(zoom-followTarget.zoom)>.20){zoom=followTarget.zoom}}if(followTarget){let target=followTarget,ratio=zoom/target.zoom,dx=target.x*ratio-pan.x,dy=target.y*ratio-pan.y;"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V49.0','V50.0');p.write_text(s)
