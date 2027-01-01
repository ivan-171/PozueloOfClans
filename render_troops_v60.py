"""Experimental new miniature proportions and hand-cut clothing; original geometry."""
from pathlib import Path
src=Path('hd_render_troops.py').read_text()
exec(src[:src.index('def figure(kind):')])
OUT='assets-v60';Path(OUT).mkdir(exist_ok=True)
skin=mat('Piel cálida',(.74,.49,.30),.65)
skin_hi=mat('Luz de piel',(.85,.61,.41),.72)
linen=mat('Lino sin teñir',(.66,.53,.35),.95)
leather=mat('Cuero castaño',(.22,.105,.055),.78)
wool=mat('Lana granate',(.34,.075,.045),.93)
teal=mat('Lana azul petróleo',(.035,.21,.23),.9)
brass=mat('Latón envejecido',(.57,.33,.10),.55)
def ball(loc,r,m,scale=(1,1,1)):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=r,location=loc)
 o=bpy.context.object;o.scale=scale
 for poly in o.data.polygons:poly.use_smooth=True
 return finish(o,'Shrub',m,0)
def figure(kind):
 giant=kind=='giant'; archer=kind=='archer'; f=1.2 if giant else .9
 shirt=leather if giant else teal if archer else wool
 for x in [-.125,.125]:
  cube('Bota',(x,-.045,.105),(.18,.27,.21),dark,.045)
  cube('Pierna',(x,0,.33),(.165,.18,.42),linen,.035)
  cube('Vuelta de bota',(x,0,.23),(.19,.20,.10),leather,.023)
 cube('Túnica',(0,0,.66),(.45,.34,.49),shirt,.075)
 cube('Faldón',(0,0,.46),(.49,.36,.19),shirt,.035)
 cube('Cinturón',(0,0,.53),(.47,.36,.095),dark,.018)
 cube('Hebilla',(0,-.19,.53),(.09,.03,.075),brass,.012)
 for x in [-.28,.28]:
  cube('Manga',(x,0,.72),(.17,.21,.31),shirt,.065)
  cube('Puño',(x,-.01,.57),(.16,.18,.075),linen,.02)
  ball((x,-.01,.49),.083,skin)
 ball((0,-.025,1.05),.224,skin,(.89,.94,1.08))
 ball((0,-.229,1.045),.047,skin_hi,(.7,1,.75))
 for xx in [-.07,.07]:
  ball((xx,-.225,1.087),.019,dark,(1,.68,.85))
  cube('Ceja',(xx,-.220,1.117),(.06,.018,.012),dark,.004)
 if archer:
  ball((0,.055,1.09),.251,teal,(1,1,1.14))
  ball((0,-.165,1.045),.175,skin,(.91,.54,.93))
  for xx in [-.063,.063]:ball((xx,-.256,1.077),.018,dark)
  ball((0,-.252,1.04),.034,skin_hi,(.68,.7,.85))
  # contrasting hood edge and diagonal strap
  cube('Cuello',(0,0,.855),(.36,.34,.11),teal,.035)
  cube('Correa',(0,-.179,.72),(.055,.025,.32),leather,.008,(0,.38,0))
  cyl('Carcaj',(-.18,.19,.78),.075,.46,leather,12,(0,.18,0))
  cyl('Borde carcaj',(-.14,.19,1.00),.079,.055,brass,12,(0,.18,0))
  for i in range(9):
   t=-1.05+i*.2625;ball((.34+.13*cos(t),-.15,.67+.40*sin(t)),.028,wood)
  cube('Cuerda símbolo',(.405,-.15,.67),(.012,.012,.70),linen,.002)
 elif giant:
  ball((0,-.015,1.23),.214,dark,(1,.96,.35))
  ball((0,-.186,.965),.135,leather,(.95,.58,.64))
  cube('Chaleco',(0,-.18,.69),(.40,.045,.36),stone,.025)
  for xx in [-.16,.16]:cube('Hebilla peto',(xx,-.211,.74),(.045,.018,.15),brass,.01)
  cube('Peto',(0,-.211,.74),(.16,.04,.14),leather,.018)
 else:
  cyl('Boina',(0,-.015,1.225),.23,.09,wool,24)
  ball((0,-.018,1.263),.185,wool,(1,1,.28))
  cube('Pañuelo',(0,-.14,.86),(.26,.09,.13),linen,.035)
  cube('Escudo',(-.34,-.26,.70),(.31,.075,.40),wood,.035)
  for z in [.56,.84]:cube('Aro escudo',(-.34,-.307,z),(.26,.021,.028),iron,.007)
  cube('Emblema',(-.34,-.31,.70),(.07,.025,.25),gold,.012)
  cube('Emblema',(-.34,-.31,.70),(.21,.025,.065),gold,.012)
 for o in parts:o.location*=f;o.scale*=f
scene.view_settings.exposure=-.65
cam.data.ortho_scale=2.3
cam.location=(6,-6,5.25);cam.rotation_euler=(Vector((0,0,.64))-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.resolution_x=256;scene.render.resolution_y=256;scene.cycles.samples=112;scene.cycles.use_denoising=False
def pose_figure(kind,pose):
 f=1.2 if kind=='giant' else .9
 if pose.startswith('walk'):
  phase=1 if pose=='walk1' else -1
  for o in parts:
   side=-1 if o.location.x<0 else 1
   if o.name.startswith(('Bota','Pierna','Vuelta de bota')):
    shift=side*phase
    o.location.y+=shift*.13*f;o.location.z+=max(0,shift)*.045*f;o.rotation_euler.x=shift*.23
   if o.name.startswith(('Manga','Puño','Escudo','Aro escudo','Emblema','Cuerda símbolo')) or (o.name.startswith('Shrub') and abs(o.location.x)>.25*f and o.location.z<.85*f):
    o.location.y-=side*phase*.08*f;o.rotation_euler.x=-side*phase*.20
 elif pose.startswith('strike'):
  follow=pose=='strike2'
  for o in parts:
   if o.location.z>.45*f and not o.name.startswith(('Bota','Pierna','Vuelta de bota')):o.location.y+=(-.10 if follow else .045)*f
   if o.name.startswith(('Manga','Puño')) or (o.name.startswith('Shrub') and abs(o.location.x)>.25*f and o.location.z<.85*f):
    sign=1 if o.location.x>0 else -1
    if kind=='archer':o.location.y-=.15*f;o.location.z+=.13*f;o.rotation_euler.x=.85
    elif kind=='giant':o.location.y-=.19*f if follow else -.07*f;o.location.z+=.05*f if follow else .30*f;o.rotation_euler.x=.95 if follow else -.65
    elif sign>0:o.location.y-=.20*f if follow else -.10*f;o.location.z+=.11*f;o.rotation_euler.x=.9 if follow else -.45
   if kind=='archer' and (o.name.startswith('Cuerda símbolo') or (o.name.startswith('Shrub') and o.location.x>.34*f)):
    o.location.z+=.13*f;o.location.y-=.15*f
  if kind=='guard':cube('Bastón estilizado',(.34*f,-.34*f if follow else -.02*f,.70*f),(.09*f,.09*f,.56*f),wood,.035,(pi*.36 if follow else -pi*.16,0,0))
for kind in ['guard','archer','giant']:
 for pose in ['idle','walk1','walk2','strike1','strike2']:
  for o in parts:bpy.data.objects.remove(o,do_unlink=True)
  parts.clear();figure(kind);pose_figure(kind,pose)
  scene.render.filepath=str(Path(OUT)/(kind+('' if pose=='idle' else '_'+pose)+'.png'))
  bpy.ops.render.render(write_still=True)
print('V60 15 FIGURES COMPLETE')
