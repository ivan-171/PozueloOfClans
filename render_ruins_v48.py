"""Original 3D ruins in the shared Castilian miniature camera/materials."""
from pathlib import Path
src=Path('hd_render_landscape.py').read_text()
exec(src[:src.index("for kind in ['palomar','heno','crucero']:")])
scene.cycles.samples=48
ash=mat('Charred oak',(.075,.052,.034));chalk=mat('Broken lime masonry',(.71,.61,.43));earth=mat('Raked soil',(.34,.245,.115))
def clear():
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
def rubble(r,kind,n,extent):
 for i in range(n):
  a=r.uniform(0,2*pi);d=extent*r.random()**.7;x=cos(a)*d;y=sin(a)*d*.78;w=r.uniform(.12,.32);h=r.uniform(.10,.29)
  m=r.choice([stone,chalk,adobe] if kind=='stone' else [adobe,cream,tile,stone])
  cube('Loose fragment',(x,y,h*.44),(w,w*r.uniform(.65,1.3),h),m,.014,(r.uniform(-.35,.35),r.uniform(-.45,.45),r.uniform(0,pi)))
def beam(r,x,y,z,length):
 cube('Broken beam',(x,y,z),(length,.12,.12),ash,.014,(.10,r.uniform(-.12,.12),r.uniform(0,pi)))
for kind in ['ruin_adobe','ruin_stone','ruin_wall','ruin_well','ruin_field','ruin_cannon']:
 clear();r=random.Random(kind)
 if kind in ['ruin_adobe','ruin_stone','ruin_wall']:
  big=kind!='ruin_wall';w=1.6 if big else .85;d=1.25 if big else .45;m=adobe if kind=='ruin_adobe' else stone
  cube('Foundation',(0,0,.065),(w,d,.13),stone,.02)
  for i in range(5 if big else 3):
   for j in range(2 if i%2==0 else 1):
    x=-w*.43+i*w*(.83/(4 if big else 2));z=.14+j*.18
    cube('Broken wall',(x,d*.37,z),(.30 if big else .25,.18,.18),m,.014,(0,0,r.uniform(-.12,.12)))
  if big:
   for j in range(3):cube('Corner remnant',(-.68,.31-j*.18,.22),(.19,.28,.40-r.random()*.16),chalk if kind=='ruin_stone' else m,.02)
   for i in range(4):beam(r,r.uniform(-.6,.6),r.uniform(-.5,.4),.15,r.uniform(.36,1.0))
   if kind=='ruin_adobe':
    for i in range(11):cube('Broken terracotta tile',(r.uniform(-.65,.65),r.uniform(-.52,.5),r.uniform(.12,.20)),(.12,.32,.045),tile if i%3 else tile2,.012,(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,pi)))
  rubble(r,'stone' if kind!='ruin_adobe' else 'adobe',24 if big else 10,.94 if big else .54)
 elif kind=='ruin_well':
  cyl('Well base',(0,0,.055),.68,.11,stone,16)
  for i in range(13):
   a=i*2*pi/16
   cube('Broken rim',(cos(a)*.47,sin(a)*.47,.16),(.23,.22,.21),cream,.025,(0,0,a))
  cyl('Dark water',(0,0,.125),.32,.045,water,16);beam(r,.25,-.22,.13,1.0);rubble(r,'stone',12,.78)
 elif kind=='ruin_field':
  cube('Ruined tilth',(0,0,.025),(1.8,1.3,.05),earth,.02)
  for i in range(5):
   for j in range(3):
    x=-.65+i*.32;y=-.4+j*.38
    cyl('Broken stalk',(x,y,.11),.027,.19,ash,7,(r.uniform(-.9,.9),r.uniform(-.9,.9),0))
    if (i+j)%3==0:ball((x+.08,y+.03,.07),.13,gold,(1.2,.7,.35))
  for i in range(4):beam(r,r.uniform(-.6,.6),r.uniform(-.4,.4),.08,.32)
 else:
  cube('Crumpled cannon base',(0,0,.10),(1.25,.84,.20),stone,.025)
  cyl('Broken barrel',(.13,.01,.23),.16,.65,iron,14,(0,pi/2,.27))
  cyl('Broken wheel',(-.46,.25,.19),.25,.09,wood,12,(0,pi/2,.4))
  beam(r,-.20,-.26,.15,.55);rubble(r,'stone',16,.72)
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('RUINS COMPLETE')
