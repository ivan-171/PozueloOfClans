"""Original posed civilians in the same camera as the original miniatures."""
from pathlib import Path
src=Path('hd_render_village_life.py').read_text()
exec(src[:src.index("for kind in ['villager','villager2','cart']:")])
scene.render.resolution_x=256;scene.render.resolution_y=256;scene.cycles.samples=48
for kind in ['villager','villager2']:
 for n in [1,2]:
  for o in parts:bpy.data.objects.remove(o,do_unlink=True)
  parts.clear();citizen(kind)
  for o in parts:
   sign=-1 if o.location.x<0 else 1;phase=sign*(1 if n==1 else -1)
   if o.name.startswith(('Zapato','Pantalón')):
    o.location.y+=phase*.102;o.location.z+=max(0,phase)*.034;o.rotation_euler.x=phase*.22
   elif o.name.startswith('Manga') or (o.name.startswith('Shrub') and abs(o.location.x)>.17 and o.location.z<.48):
    o.location.y-=phase*.075;o.rotation_euler.x=-phase*.23
  scene.render.filepath=str(Path(OUT)/(kind+'_walk'+str(n)+'.png'));bpy.ops.render.render(write_still=True)
print('CITIZEN MOTION COMPLETE')
