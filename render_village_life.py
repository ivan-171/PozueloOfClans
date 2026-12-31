# Original low-poly miniatures inspired by Tierra de Campos. No third-party meshes.
import bpy, math, sys, os, random
from mathutils import Vector
from math import sin,cos,pi
OUT=os.path.join(os.getcwd(),'assets');os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,rgb,rough=.8):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;return m
adobe=mat('Adobe dorado',(.67,.44,.25));cream=mat('Cal encalada',(.88,.77,.55));stone=mat('Piedra de Campos',(.54,.44,.31));brick=mat('Ladrillo cocido',(.48,.19,.09));tile=mat('Teja castellana',(.55,.23,.095));tile2=mat('Teja vieja',(.42,.135,.06));dark=mat('Madera de nogal',(.16,.075,.035));wood=mat('Madera de roble',(.38,.21,.08));iron=mat('Hierro',(.10,.12,.12),.45);window=mat('Cristal oscuro',(.055,.105,.12),.3);green=mat('Encina',(.19,.34,.11));leaf=mat('Hoja iluminada',(.36,.52,.15));red=mat('Pañuelo carmesí',(.56,.10,.045));blue=mat('Azul añil',(.075,.20,.30));gold=mat('Trigo',(.82,.56,.14));white=mat('Marfil',(.93,.86,.70));ground=mat('Suelo arcilloso',(.47,.37,.22));water=mat('Agua',(.10,.37,.42),.2)
parts=[]
def finish(o,name,m,bevel=.035):
 o.name=name;o.data.materials.append(m);parts.append(o)
 if bevel:
  mod=o.modifiers.new('Rounded cut stone','BEVEL');mod.width=bevel;mod.segments=2
  mod=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def cube(name,loc,scale,m,bevel=.035,rot=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.dimensions=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if rot:o.rotation_euler=rot
 return finish(o,name,m,bevel)
def cyl(name,loc,r,depth,m,verts=12,rot=None):
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc);o=bpy.context.object
 if rot:o.rotation_euler=rot
 return finish(o,name,m,.02)
def ball(loc,r,m,scale=(1,1,1)):
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=loc);o=bpy.context.object;o.scale=scale;return finish(o,'Shrub',m,0)
def mesh(name,verts,faces,m):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return finish(o,name,m,.018)
def roof(x,y,z,w,d,r,hip=False):
 # Ridge along X, with individually modeled barrel tile ridges.
 w+=.19;d+=.22
 if hip:
  vs=[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),(x-w*.25,y,z+r),(x+w*.25,y,z+r)]
  mesh('Hipped terracotta roof',vs,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,3,2,1)],tile)
 else:
  vs=[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),(x-w/2,y,z+r),(x+w/2,y,z+r)]
  mesh('Tiled gable',vs,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,3,2,1)],tile)
  a=math.atan2(r,d/2);length=math.hypot(r,d/2)
  for i in range(max(4,int(w/.155))):
   xx=x-w/2+.075+i*.155
   for side in (-1,1):
    cube('Canal de teja',(xx,y+side*d/4,z+r/2+.025),(.075,length,.052),tile2 if i%4==0 else tile,.024,(-side*a,0,0))
 cube('Ridge',(x,y,z+r+.02),(w*(.55 if hip else 1),.115,.11),tile2,.04)
def body(x,y,w,d,h,plaster=adobe):
 cube('Mampostería',(x,y,.11),(w+.09,d+.09,.22),stone)
 cube('Casa',(x,y,h/2+.12),(w,d,h),plaster)
 cube('Cornisa',(x,y,h+.12),(w+.07,d+.07,.11),cream)
 for xx in [-w/2+.08,w/2-.08]:
  for yy in [-d/2+.08,d/2-.08]:
   for i in range(1, max(2,int(h/.22))):
    cube('Esquina de ladrillo',(x+xx,y+yy,.12+i*.22),(.19,.20,.10),brick,.009)
 return h+.18
def door(x,y,z=.44,w=.38,height=.76):
 cube('Marco',(x,y,z),(w+.13,.103,height+.14),stone)
 cube('Puerta',(x,y-.061,z),(w,.085,height),dark,.024)
 for i in [-.11,.02,.14]:cube('Tabla',(x+i,y-.108,z),(.012,.017,height*.97),wood,.001)
 ball((x+w*.27,y-.133,z-.03),.029,gold)
def win(x,y,z,w=.28,h=.36):
 cube('Alféizar',(x,y,z-h/2), (w+.15,.18,.075),cream)
 cube('Receso',(x,y-.035,z),(w+.10,.09,h+.08),stone)
 cube('Ventana',(x,y-.093,z),(w,.043,h),window)
 for dx in [-w*.69,w*.69]:cube('Contraventana',(x+dx,y-.10,z),(w*.30,.055,h),wood,.012)
 cube('Traviesa',(x,y-.12,z),(w,.025,.039),wood,.006)
def flower(x,y,z=.23):
 cyl('Maceta',(x,y,z*.45),.10,z*.9,brick,10);ball((x,y,z),.13,green);ball((x+.05,y,z+.08),.05,red)
def house(kind):
 if kind=='hall':
  h=body(0,0,2.4,1.75,1.73,cream);roof(0,0,h,2.4,1.75,.65)
  door(0,-.90,.51,.47,.86)
  for xx in [-.77,.77]:win(xx,-.9,.65,.31,.43)
  for xx in [-.77,0,.77]:win(xx,-.9,1.47,.31,.45)
  cube('Balcón',(0,-1.02,1.20),(.85,.42,.12),stone)
  for xx in [-.37,-.18,0,.18,.37]:cube('Barandilla',(xx,-1.20,1.36),(.04,.04,.32),iron,.009)
  cube('Pasamanos',(0,-1.20,1.53),(.82,.055,.05),iron)
  cyl('Asta',(.7,-.85,2.54),.027,1.04,iron)
  cube('Bandera',(.94,-.85,2.89),(.48,.04,.23),red,.01)
 elif kind=='chapel':
  h=body(-.18,.15,2.15,1.42,1.26,adobe);roof(-.18,.15,h,2.15,1.42,.51,True)
  cube('Pórtico',(-.18,-.9,.06),(2.25,.78,.12),stone)
  for xx in [-1.12,-.75,-.37,.02,.4,.77]:
   cyl('Columna toscana',(xx,-1.14,.55),.055,1.04,cream,12)
   cube('Capitel',(xx,-1.14,1.09),(.17,.17,.08),stone)
  roof(-.18,-.9,1.17,2.28,.75,.22)
  cube('Espadaña',(.92,.10,1.62),(.53,.37,1.15),brick)
  cube('Vano de campana',(.92,-.10,1.89),(.25,.07,.45),dark)
  cyl('Campana',(.92,-.15,1.86),.105,.18,gold)
  roof(.92,.10,2.23,.57,.45,.21)
  cyl('Cruz',(.92,.10,2.62),.025,.39,iron);cube('Cruz travesaño',(.92,.10,2.66),(.26,.045,.045),iron)
  door(-.38,-.58,.48,.42,.82)
 elif kind=='tavern':
  h=body(0,.1,2.0,1.48,1.25,cream);roof(0,.1,h,2,1.48,.61)
  door(.26,-.66,.48,.42,.78);win(-.56,-.66,.68,.37,.41)
  cube('Letrero',(.1,-.79,1.24),(.89,.11,.24),dark)
  for i in range(7):cube('Toldo',(-.83+i*.26,-.90,1.07),(.26,.49,.055),red if i%2 else cream,.015,(.12,0,0))
  for x in [-.66,.63]:cyl('Tonel',(x,-1.12,.28),.19,.47,wood,12);cyl('Aro',(x,-1.12,.37),.195,.045,iron)
  flower(-1.05,-.8)
 elif kind=='barracks':
  h=body(0,0,2.15,1.4,1.1,stone);roof(0,0,h,2.15,1.4,.48)
  door(0,-.71,.48,.58,.82)
  for x in [-.67,.67]:win(x,-.71,.72,.24,.31)
  cube('Estandarte',(.70,-.83,1.22),(.3,.04,.50),blue)
  for x in [-1.0,1.0]:cyl('Poste',(x,-.96,.47),.06,.92,wood)
 elif kind=='store':
  h=body(0,0,1.75,1.53,1.17,adobe);roof(0,0,h,1.75,1.53,.48)
  door(0,-.77,.46,.54,.75)
  for x in [-.61,.61]:win(x,-.77,1.02,.18,.24)
  for x in [-.63,.65]:ball((x,-1.04,.20),.22,gold,(.75,.70,1.05))
 else:
  h=body(0,0,1.72,1.33,1.17,adobe);roof(0,0,h,1.72,1.33,.53)
  door(.31,-.68,.46,.35,.74);win(-.37,-.68,.69,.32,.38)
  cube('Chimenea',(-.55,.29,1.77),(.23,.23,.58),brick);cube('Boca',(-.55,.29,2.08),(.30,.30,.09),stone)
  flower(-.67,-.87);flower(-.38,-.88)
def other(kind):
 if kind=='farm':
  cube('Era',(0,0,.09),(2.3,1.83,.18),ground)
  for i in range(7):
   for j in range(5):
    x=-.94+i*.30;y=-.68+j*.33
    cyl('Tallo',(x,y,.29),.025,.37,gold,6);ball((x,y,.46),.065,gold,(.65,.65,1.8))
 elif kind=='well':
  cyl('Brocal',(0,0,.24),.61,.48,stone,16);cyl('Espejo del pozo',(0,0,.485),.44,.015,water,24)
  for xx in [-.58,.58]:cube('Pilar',(xx,0,.91),(.11,.12,1.70),wood)
  roof(0,0,1.67,1.48,.83,.44);cyl('Cubeta',(0,-.30,.64),.14,.20,wood,10)
 elif kind=='tower':
  cube('Zócalo',(0,0,.12),(1.60,1.60,.24),stone);cube('Torre',(0,0,1.0),(1.25,1.25,1.85),adobe)
  for z in [.38,.75,1.12,1.50]:
   for x in [-.56,.56]:
    for y in [-.56,.56]:cube('Sillar',(x,y,z),(.24,.24,.16),stone,.012)
  cube('Galería',(0,0,1.97),(1.67,1.67,.20),stone)
  for x in [-.66,0,.66]:
   for y in [-.66,.66]:cube('Almena',(x,y,2.26),(.30,.30,.42),cream)
  for y in [-.17,.17]: 
   for x in [-.66,.66]:cube('Almena',(x,y,2.26),(.30,.30,.42),cream)
  door(0,-.64,.42,.37,.72);win(.05,-.64,1.25,.15,.35)
 elif kind=='cannon':
  cube('Plataforma',(0,0,.10),(1.45,1.35,.20),stone)
  for x in [-.43,.43]:cyl('Rueda decorativa',(x,0,.36),.31,.14,wood,12,(0,pi/2,0));cyl('Centro rueda',(x,0,.36),.12,.17,iron,10,(0,pi/2,0))
  cube('Soporte',(0,0,.31),(.72,.74,.25),dark)
  cyl('Pieza de defensa',(0,.05,.67),.18,1.05,iron,16,(pi/2-.22,0,0));cyl('Boca decorativa',(0,-.49,.78),.22,.13,iron,16,(pi/2-.22,0,0))
 elif kind=='wall':
  cube('Tapia',(0,0,.44),(1.0,.62,.88),adobe)
  cube('Base',(0,0,.08),(1.06,.68,.16),stone)
  roof(0,0,.88,1.0,.62,.15)
 elif kind=='tree':
  cyl('Tronco',(0,0,.62),.085,1.24,wood,12)
  for x,y,z,r in [(0,0,1.58,.53),(.21,.02,1.32,.42),(-.17,.16,1.31,.41),(.02,-.20,1.39,.42)]:ball((x,y,z),r,green if x>.05 else leaf,(1,1,.95))
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=40;scene.cycles.use_denoising=False
scene.render.resolution_x=280;scene.render.resolution_y=280;scene.render.resolution_percentage=100;scene.render.film_transparent=True
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast';scene.view_settings.exposure=-.85
scene.world.color=(.32,.32,.32)
bpy.ops.object.camera_add(location=(6,-6,5.25));cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,.95))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=4.2;scene.camera=cam
for loc,power,size in [((-3,-4,7),1100,5),((4,2,5),750,4),((1,-4,2),150,3)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,.8))-o.location).to_track_quat('-Z','Y').to_euler()
def figure(kind):
 giant=kind=='giant'; archer=kind=='archer'; f=1.2 if giant else .9
 shirt=wood if giant else blue if archer else red
 # Chunky stylized figures with boots, tunic, sleeves, hood or cap.
 for x in [-.15,.15]:
  cube('Bota',(x,-.035,.10),(.19,.28,.20),dark,.06)
  cube('Pierna',(x,0,.32),(.19,.19,.41),adobe,.035)
 cube('Túnica',(0,0,.66),(.52,.38,.50),shirt,.09)
 cube('Cinturón',(0,0,.53),(.54,.40,.09),dark,.025)
 cube('Hebilla',(0,-.22,.53),(.11,.04,.08),gold,.014)
 for x in [-.32,.32]:
  cube('Manga',(x,0,.72),(.18,.24,.31),shirt,.07)
  ball((x,-.01,.50),.105,cream)
 ball((0,-.015,1.10),.28,cream,(.89,.94,1.07))
 for xx in [-.09,.09]:ball((xx,-.248,1.12),.027,dark)
 if archer:
  ball((0,.05,1.16),.29,blue,(1,1,1.11))
  ball((0,-.19,1.09),.20,cream,(.86,.42,.90))
  for xx in [-.07,.07]:ball((xx,-.28,1.10),.025,dark)
  # Abstract archer icon: curved ornamental bow.
  for i in range(9):
   t=-1.05+i*.2625;ball((.39+.13*cos(t),-.15,.67+.45*sin(t)),.035,wood)
  cube('Cuerda símbolo',(.452,-.15,.67),(.012,.012,.79),cream,.002)
 elif giant:
  ball((0,-.015,1.29),.255,dark,(1,.93,.35))
  cube('Chaleco',(0,-.20,.69),(.46,.045,.36),stone,.025)
  cube('Peto',(0,-.23,.74),(.22,.04,.22),gold,.03)
 else:
  cyl('Boina', (0,0,1.29),.28,.10,red,16)
  cube('Escudo',(-.37,-.29,.70),(.35,.07,.45),wood,.06)
  cube('Emblema',(-.37,-.34,.70),(.07,.025,.30),gold,.02);cube('Emblema',(-.37,-.34,.70),(.23,.025,.07),gold,.02)
 for o in parts:
  o.location*=f;o.scale*=f
scene.view_settings.exposure=-.73
cam.data.ortho_scale=2.3
cam.location=(6,-6,5.25);cam.rotation_euler=(Vector((0,0,.64))-cam.location).to_track_quat('-Z','Y').to_euler()
scene.render.resolution_x=220;scene.render.resolution_y=220
def citizen(kind):
 if kind=='cart':
  cube('Carro de madera',(0,0,.37),(.88,.52,.25),wood,.035)
  for xx in [-.45,.45]:
   cyl('Rueda',(xx,0,.24),.23,.09,dark,12,(0,pi/2,0));cyl('Buje',(xx,0,.24),.07,.10,iron,10,(0,pi/2,0))
  cube('Tiro decorativo',(0,-.55,.37),(.12,.62,.09),wood)
  for x in [-.27,.0,.27]:ball((x,0,.62),.19,gold,(1,.85,1.05))
  return
 for x in [-.105,.105]:
  cube('Zapato',(x,-.06,.07),(.14,.20,.14),dark,.045)
  cube('Pantalón',(x,0,.25),(.14,.14,.31),wood,.04)
 m=green if kind=='villager' else brick
 cube('Ropa',(0,0,.54),(.36,.29,.45),m,.07)
 for x in [-.23,.23]:
  cube('Manga',(x,0,.56),(.14,.19,.25),m,.06);ball((x,-.02,.37),.075,cream)
 ball((0,-.01,.92),.20,cream,(.88,.96,1.0))
 for x in [-.065,.065]:ball((x,-.188,.94),.018,dark)
 if kind=='villager':
  cyl('Sombrero',(0,0,1.05),.22,.065,wood,12);ball((0,0,1.11),.15,gold,(1,1,.6))
 else:
  ball((0,.057,.96),.205,dark,(.95,1,1));ball((0,-.10,.91),.148,cream,(.95,.60,.92));cube('Delantal',(0,-.165,.50),(.23,.05,.33),white,.025)
for kind in ['villager','villager2','cart']:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear();citizen(kind)
 scene.render.filepath=os.path.join(OUT,kind+'.png');bpy.ops.render.render(write_still=True)
print('VILLAGE COMPLETE')
