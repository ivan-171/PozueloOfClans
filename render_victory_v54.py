"""Three original civic monuments, visible campaign progression."""
from pathlib import Path
src=Path('hd_render_landscape.py').read_text();exec(src[:src.index("for kind in ['palomar','heno','crucero']:")]);scene.cycles.samples=48
blue2=mat('Indigo cloth',(.045,.15,.25));cream2=mat('Limestone',(.83,.72,.54));bronze=mat('Bronze cast',(.38,.22,.07),.45)
def clear():
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
def banner(x,y,h):
 cyl('Flagstaff',(x,y,h/2),.045,h,wood,12);ball((x,y,h+.03),.065,bronze)
 # Draped cloth with a small swallowtail and embroidered stripe.
 verts=[(x+.035,y,h-.05),(x+.65,y+.06,h-.05),(x+.65,y+.025,h-.58),(x+.36,y,h-.43),(x+.035,y,h-.58)]
 mesh('Town pennant',verts,[(0,1,2,3,4)],blue2)
 cube('Gold stripe',(x+.21,y-.012,h-.29),(.045,.025,.40),gold,.004)
for kind in ['victory_pennant','victory_stone','victory_monument']:
 clear()
 if kind=='victory_pennant':
  cube('Stone foot',(0,0,.08),(.62,.62,.16),stone,.03);banner(0,0,1.35)
 elif kind=='victory_stone':
  cube('Base',(0,0,.09),(1.05,.82,.18),stone,.04)
  cube('Step',(0,0,.22),(.68,.53,.12),cream2,.02);cube('Marker',(0,0,.48),(.46,.39,.45),cream2,.035)
  cube('Plaque',(0,-.213,.48),(.29,.035,.23),bronze,.019);banner(-.4,.15,1.50);banner(.32,.23,1.25)
 else:
  cube('Broad foundation',(0,0,.08),(1.28,1.0,.16),stone,.045);cube('Pedestal',(0,0,.21),(.90,.70,.14),cream2,.03)
  cube('Victory plinth',(0,0,.61),(.59,.53,.67),cream2,.045);cube('Cornice',(0,0,.98),(.72,.67,.12),stone,.025)
  cube('Inscription',(0,-.285,.62),(.4,.045,.30),bronze,.015)
  cyl('Cup base',(0,0,1.09),.18,.16,bronze);cyl('Cup stem',(0,0,1.29),.055,.27,bronze)
  cyl('Cup bowl',(0,0,1.51),.21,.22,gold,16);ball((0,0,1.40),.20,bronze,(1,1,.75))
  for side in [-1,1]:
   bpy.ops.mesh.primitive_torus_add(major_radius=.14,minor_radius=.025,major_segments=16,minor_segments=6,location=(side*.21,0,1.50),rotation=(pi/2,0,0));finish(bpy.context.object,'Cup handle',gold,0)
  banner(-.52,.23,1.38);banner(.34,.32,1.44)
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('VICTORY ART COMPLETE')
