"""Visual milestones: progressively more imposing homes and defensive towers.
Existing footprints, camera, balance and save identifiers remain unchanged."""
from pathlib import Path
src=Path('hd_render_sprites.py').read_text()
exec(src[:src.index("for kind in ['hall'")])
def flag(x,y,z,color=red):
 cyl('Asta',(x,y,z+.30),.022,.70,iron);cube('Pendón',(x+.18,y,z+.44),(.36,.036,.27),color,.012)
def hall_feature(kind):
 house('hall')
 lvl=int(kind[-1])
 cube('Escalinata',(0,-1.23,.14),(.95,.60,.28),stone,.025)
 for xx in [-.96,.96]:
  cube('Zócalo de pilar',(xx,-.97,.24),(.22,.23,.48),stone)
  cube('Pilar de piedra',(xx,-.97,.91),(.14,.16,1.22),cream)
  cube('Capitel',(xx,-.97,1.54),(.24,.24,.15),stone)
  flower(xx,-1.18,.23)
 if lvl>=3:
  cube('Torre municipal',(-.74,.34,2.14),(.65,.68,1.36),stone)
  win(-.74,-.02,2.45,.19,.33)
  roof(-.74,.34,2.80,.69,.70,.25,True);flag(-.74,.34,3.02,blue)
 if lvl==4:
  cube('Balconada de piedra',(0,-1.15,1.18),(1.05,.40,.16),stone)
  for xx in [-.46,-.23,0,.23,.46]:cube('Balaustre municipal',(xx,-1.29,1.39),(.055,.055,.32),cream,.009)
  cube('Pasamanos trabajado',(0,-1.29,1.56),(1.03,.08,.07),stone)
  cube('Paño azul',(0,-1.32,1.14),(.40,.04,.48),blue,.01)
 if lvl>=5:
  for xx in [-.99,.99]:
   cube('Torreón', (xx,.36,1.63),(.64,.74,2.72),stone)
   cube('Cornisa torreón',(xx,.36,3.01),(.80,.88,.17),cream)
   for dx in [-.27,.27]:
    for dy in [-.28,.28]:cube('Merlón',(xx+dx,.36+dy,3.20),(.20,.20,.27),stone,.025)
   win(xx,-.04,2.42,.16,.42)
  cube('Peto de balcón',(0,-1.21,1.10),(.82,.10,.32),stone)
  for xx in [-.70,.70]:cube('Bandera heráldica',(xx,-.96,1.75),(.28,.04,.57),red if lvl==5 else blue,.02)
 if lvl>=6:
  # Raised carved coat of arms and stone gate; stronger silhouette without larger base.
  cube('Portada de sillería',(0,-.96,.56),(.75,.16,1.03),stone,.04)
  door(0,-1.08,.50,.46,.88)
  cube('Blasón',(0,-1.11,1.46),(.31,.09,.38),gold,.03)
  for xx in [-.99,.99]:flag(xx,.36,3.27,blue)
def tower_feature(kind):
 lvl=int(kind[-1]);other('tower')
 for x in [-.77,.77]:
  for z in [.45,.94,1.42]:cube('Hilada refuerzo',(x,0,z),(.14,1.25,.12),stone,.015)
 if lvl>=4:
  for xx in [-.68,.68]:cube('Contrafuerte',(xx,-.60,.78),(.20,.33,1.34),stone)
  cube('Almena alta',(0,0,2.10),(.84,.84,.24),stone)
  for x in [-.37,.37]:
   for y in [-.37,.37]:cube('Merlón alto',(x,y,2.38),(.23,.23,.34),cream)
  flag(0,.27,2.65,blue)
 if lvl>=6:
  for x in [-.61,.61]:cube('Paño de color',(x,-.69,1.36),(.24,.05,.79),blue)
  cube('Torre superior',(0,0,2.49),(.61,.61,.58),stone)
  roof(0,0,2.78,.66,.66,.34,True);flag(0,0,3.06,red)
for kind in ['hall3','hall4','hall5','hall6','tower2','tower4','tower6']:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
 if kind.startswith('hall'):hall_feature(kind)
 else:tower_feature(kind)
 cam.data.ortho_scale=5.9 if kind=='hall6' else 5.3
 cam.rotation_euler=(Vector((0,0,1.55 if kind=='hall6' else 1.35))-cam.location).to_track_quat('-Z','Y').to_euler()
 bpy.context.view_layer.update()
 from bpy_extras.object_utils import world_to_camera_view
 p=world_to_camera_view(scene,cam,Vector((0,0,0)))
 print('ANCHOR',kind,p.x,1-p.y)
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('LANDMARKS COMPLETE')
