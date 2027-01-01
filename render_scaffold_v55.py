"""Three original hand-built scaffold overlays with empty central volume."""
from pathlib import Path
src=Path('hd_render_landscape.py').read_text();exec(src[:src.index("for kind in ['palomar','heno','crucero']:")]);scene.cycles.samples=48
pine=mat('Pale timber',(.56,.36,.15));rope=mat('Hemp rope',(.44,.33,.15))
def clear():
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
def beam(a,b,m,r=.075):
 va=Vector(a);vb=Vector(b);delta=vb-va;o=cube('Timber scaffold',(va+vb)*.5,(r,r,delta.length),m,.008);o.rotation_euler=delta.to_track_quat('Z','Y').to_euler()
for kind,w,d,h,levels,ortho in [('scaffold_small',.60,.60,.83,[.34],4.2),('scaffold_standard',1.25,1.04,1.75,[.55,1.15],4.2),('scaffold_tall',1.48,1.26,2.80,[.62,1.38,2.12],5.3)]:
 clear();cam.data.ortho_scale=ortho
 for x in [-w,w]:
  for y in [-d,d]:
   cyl('Vertical post',(x,y,h*.5),.045,h,pine,8)
   cube('Foot plate',(x,y,.04),(.19,.19,.075),wood,.015)
   for z in levels:cyl('Lashing',(x,y,z),.055,.052,rope,10)
 for z in levels:
  # Narrow external catwalk, never a solid panel over the building.
  for x in [-w,w]:
   for i in range(3):cube('Side plank',(x+(i-1)*.075,0,z),(.068,d*2.08,.04),pine,.008)
  for y in [-d,d]:
   for i in range(3):cube('Front plank',(0,y+(i-1)*.073,z),(w*2.08,.068,.04),wood,.008)
  for x in [-w,w]:
   beam((x,-d,z+.26),(x,d,z+.26),pine,.05)
  for y in [-d,d]:
   beam((-w,y,z+.26),(w,y,z+.26),pine,.05)
 for x in [-w,w]:beam((x,-d,.14),(x,d,h-.12),wood,.045)
 for y in [-d,d]:beam((-w,y,.14),(w,y,h-.12),wood,.045)
 # Ladder leans on one visible side.
 ztop=levels[-1]+.28;xx=w+.18
 for sy in [-.11,.11]:beam((xx+.14,-d+sy,.03),(xx,-d+sy,ztop),pine,.055)
 for i in range(1,max(2,int(ztop/.16))):
  z=i*.16;beam((xx+.14*(1-z/ztop),-d-.11,z),(xx+.14*(1-z/ztop),-d+.11,z),wood,.045)
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('SCAFFOLD COMPLETE')
