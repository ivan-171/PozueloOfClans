"""Original posed 3D miniatures; no external assets, no rule changes."""
from pathlib import Path
src=Path('hd_render_troops.py').read_text()
exec(src[:src.index("for kind in ['guard','archer','giant']")])
scene.render.resolution_x=256;scene.render.resolution_y=256;scene.cycles.samples=64
for kind in ['guard','archer','giant']:
 for pose in ['walk1','walk2','strike1','strike2']:
  for o in parts:bpy.data.objects.remove(o,do_unlink=True)
  parts.clear();figure(kind)
  f=1.2 if kind=='giant' else .9
  if pose.startswith('walk'):
   phase=1 if pose=='walk1' else -1
   for o in parts:
    side=-1 if o.location.x<0 else 1
    if o.name.startswith(('Bota','Pierna')):
     shift=side*phase
     o.location.y+=shift*.13*f;o.location.z+=max(0,shift)*.045*f;o.rotation_euler.x=shift*.23
    if o.name.startswith(('Manga','Escudo','Emblema','Cuerda símbolo')) or (o.name.startswith('Shrub') and abs(o.location.x)>.27*f and o.location.z<.85*f):
     o.location.y-=side*phase*.08*f;o.rotation_euler.x=-side*phase*.20
  else:
   follow=pose=='strike2'
   # torso lean and reach keyed to the existing attack, before and at visual contact.
   for o in parts:
    if o.location.z>.45*f and not o.name.startswith(('Bota','Pierna')):
     o.location.y+=(-.10 if follow else .045)*f
    if o.name.startswith('Manga') or (o.name.startswith('Shrub') and abs(o.location.x)>.27*f and o.location.z<.85*f):
     sign=1 if o.location.x>0 else -1
     if kind=='archer':
      o.location.y-=.15*f
      o.location.z+=.13*f
      o.rotation_euler.x=.85
     elif kind=='giant':
      o.location.y-=.19*f if follow else -.07*f
      o.location.z+=.05*f if follow else .30*f
      o.rotation_euler.x=.95 if follow else -.65
     elif sign>0:
      o.location.y-=.20*f if follow else -.10*f
      o.location.z+=.11*f
      o.rotation_euler.x=.9 if follow else -.45
    if kind=='archer' and (o.name.startswith('Cuerda símbolo') or (o.name.startswith('Shrub') and o.location.x>.38*f)):
     o.location.z+=.13*f;o.location.y-=.15*f
   if kind=='guard':
    cube('Bastón estilizado',(.38*f,-.34*f if follow else -.02*f,.70*f),(.09*f,.09*f,.56*f),wood,.035,(pi*.36 if follow else -pi*.16,0,0))
  scene.render.filepath=str(Path(OUT)/(kind+'_'+pose+'.png'));bpy.ops.render.render(write_still=True)
print('MOTION COMPLETE')
