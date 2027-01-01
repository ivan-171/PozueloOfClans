"""Original vegetation variations based on the Castilian landscape, same isometric view."""
from pathlib import Path
src=Path('hd_render_landscape.py').read_text()
exec(src[:src.index("for kind in ['palomar','heno','crucero']:")])
scene.render.resolution_x=384;scene.render.resolution_y=384;scene.cycles.samples=64
oak=mat('Encina · hoja oscura',(.12,.25,.085));oak_l=mat('Encina · hoja al sol',(.23,.36,.13));pop=mat('Chopo · hoja fresca',(.32,.44,.12));pop_l=mat('Chopo · copa joven',(.48,.57,.17));dry=mat('Secano · copa oliva',(.31,.34,.15));dry_l=mat('Secano · soleado',(.48,.43,.20))
def branch(a,b,r):
 u=Vector(a);v=Vector(b);d=v-u;o=cyl('Rama',(u+v)*.5,r,d.length,wood,10);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
for kind in ['tree_oak','tree_poplar','tree_dry']:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
 if kind=='tree_oak':
  cyl('Tronco encina',(0,0,.49),.115,.98,wood,11)
  for a in range(5):
   t=a*2*pi/5+.3;x=.38*cos(t);y=.38*sin(t);branch((0,0,.56),(x,y,1.08),.055)
   ball((x,y,1.28+.07*(a%2)),.49,oak if a%2 else oak_l,(1.13,1.01,.71))
  ball((0,0,1.54),.62,oak_l,(1.11,1.0,.62));ball((.25,-.2,1.4),.37,oak,(1.1,1,.75))
 elif kind=='tree_poplar':
  cyl('Tronco chopo',(0,0,1.04),.073,2.08,wood,10)
  for a in range(5):
   t=a*2*pi/5+.2;z=1.0+.17*a;branch((0,0,z-.2),(.18*cos(t),.18*sin(t),z+.23),.032)
   ball((.16*cos(t),.16*sin(t),z+.19),.30,pop if a%2 else pop_l,(.86,.79,1.65))
  ball((0,0,2.05),.28,pop_l,(.70,.70,1.55))
 else:
  cyl('Tronco secano',(0,0,.48),.087,.96,wood,10)
  for a in range(4):
   t=a*2*pi/4+.48;v=(.36*cos(t),.36*sin(t),.98+.10*(a%2));branch((0,0,.45),v,.046)
   ball((v[0],v[1],v[2]+.16),.32,dry if a%2 else dry_l,(1.08,.88,.79))
  ball((.03,.01,1.32),.39,dry_l,(1.16,.90,.70))
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('BIOME TREES COMPLETE')
