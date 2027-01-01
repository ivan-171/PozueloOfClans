# Authored small environmental props, same camera/materials as V30.
from pathlib import Path
src=Path('hd_render_sprites.py').read_text()
exec(src[:src.index("for kind in ['hall'")])
for kind in ['shrub','rock','flowers','woodpile','haycart']:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
 if kind=='shrub':
  for x,y,z,r in [(0,0,.32,.38),(-.32,.08,.28,.30),(.28,.11,.29,.28),(.10,-.23,.26,.24),(-.20,-.26,.24,.25)]:
   ball((x,y,z),r,green if x>0 else leaf,(1.24,1,.75))
 elif kind=='rock':
  for x,y,z,r in [(-.16,0,.16,.34),(.26,.08,.13,.24),(-.34,.08,.12,.17)]:
   ball((x,y,z),r,stone,(1.3,1,.66))
 elif kind=='flowers':
  for j in range(9):
   x=math.sin(j*2.39)*.40;y=math.cos(j*2.39)*.28;z=.26+(j%3)*.07
   cyl('Stem',(x,y,z/2),.019,z,green,5);ball((x,y,z),.075,white if j%3==0 else gold if j%3==1 else red,(1.1,1.1,.65))
 elif kind=='woodpile':
  for j in range(3):
   for i in range(4-j):
    x=(i-(3-j)/2)*.22;z=.12+j*.19
    cyl('Logs',(x,0,z),.105,.62,wood,10,(pi/2,0,0))
    cyl('End grain',(x,-.319,z),.08,.015,cream,10,(pi/2,0,0))
 elif kind=='haycart':
  cube('Cart bed',(0,0,.28),(.76,1.12,.13),wood)
  for x in [-.48,.48]:
   cyl('Wheel',(x,0,.23),.25,.075,dark,14,(0,pi/2,0))
   cyl('Hub',(x,0,.23),.085,.095,stone,10,(0,pi/2,0))
  for x in [-.22,.22]:
   for y in [-.28,.25]:
    cube('Straw bale',(x,y,.52),(.36,.43,.33),gold,.09)
  for x in [-.23,.23]:cube('Shaft',(x,-.77,.33),(.055,.65,.055),dark)
 scene.render.filepath=os.path.join(OUT,kind+'.png');bpy.ops.render.render(write_still=True)
print('Decor complete')
