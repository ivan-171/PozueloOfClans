"""Original 3D animals in the project's miniature palette and camera."""
from pathlib import Path
src=Path('hd_render_landscape.py').read_text();exec(src[:src.index("for kind in ['palomar','heno','crucero']:")]);scene.cycles.samples=48
fleece=mat('Wool cream',(.85,.78,.62));fleece2=mat('Wool soft shade',(.70,.65,.53));face=mat('Dark sheep face',(.14,.11,.08));eye=mat('Animal eye',(.045,.037,.026),.3);comb=mat('Comb rust',(.59,.13,.06));feather=mat('Hen ivory',(.93,.86,.72));beak=mat('Beak ochre',(.80,.44,.08))
def clear():
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
for kind in ['sheep','hen','goat']:
 clear()
 if kind=='sheep':
  for x in [-.30,.30]:
   for y in [-.19,.19]:cyl('Leg',(x,y,.17),.045,.34,face,8)
  for i in range(7):
   t=i*2*pi/7;ball((.23*cos(t),.16*sin(t),.47),.24,fleece if i%2 else fleece2,(1.28,1,.95))
  ball((0,0,.50),.36,fleece,(1.26,.78,.75));ball((.43,0,.47),.18,face,(1.22,.72,.95));ball((.54,0,.39),.11,face,(1.3,1,.7))
  for side in [-1,1]:
   ball((.40,side*.17,.53),.09,face,(.75,1.3,.46));ball((.49,side*.105,.51),.031,eye)
 elif kind=='hen':
  for x in [-.10,.10]:
   cyl('Leg',(x,0,.09),.022,.18,beak,8)
   for y in [-.035,.035]:cube('Claw',(x+.036,y,.015),(.11,.025,.02),beak,.005)
  ball((0,0,.26),.21,feather,(1.18,.76,.9));ball((.19,0,.39),.12,feather,(.9,.8,1.15))
  for side in [-1,1]:
   ball((-.02,side*.128,.27),.15,fleece2,(1.22,.30,.64));ball((.22,side*.075,.42),.023,eye)
  cube('Beak',(.30,0,.38),(.10,.065,.05),beak,.01)
  for j in range(3):ball((.15+j*.045,0,.51+j*.012),.035,comb,(.7,.6,1.5))
  for j in range(3):ball((-.22,-.06+j*.06,.35),.10,feather,(.53,.39,1.27))
 else:
  for x in [-.27,.28]:
   for y in [-.15,.15]:cyl('Leg',(x,y,.19),.04,.38,wood,8)
  ball((0,0,.46),.30,fleece2,(1.30,.70,.70));ball((.34,0,.52),.145,fleece,(1.10,.75,1.25));ball((.43,0,.42),.10,fleece2,(1.35,.8,.8))
  for side in [-1,1]:
   ball((.35,side*.10,.57),.027,eye);ball((.26,side*.135,.54),.075,fleece2,(.70,1.5,.4));cyl('Horn',(.28,side*.07,.69),.033,.22,wood,8,(side*.28,-.35,0))
  ball((.45,0,.34),.07,wood,(.43,.55,1.28));ball((-.35,0,.57),.09,fleece,(.55,.55,1.3))
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('LIVESTOCK COMPLETE')
