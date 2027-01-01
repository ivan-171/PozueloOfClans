"""Original 3D upgrades: functional architecture of Tierra de Campos, same footprint and camera."""
from pathlib import Path
src=Path('hd_render_forge.py').read_text()
exec(src[:src.index("for kind in ['forge']:")])
scene.render.resolution_x=384;scene.render.resolution_y=384;scene.cycles.samples=64
def granary():
 h=body(0,0,2.1,1.58,1.25,stone);roof(0,0,h,2.1,1.58,.48)
 cube('Rampa de almacén',(0,-1.02,.12),(.96,.75,.22),stone)
 door(-.20,-.81,.50,.40,.83);door(.21,-.81,.50,.40,.83)
 for xx in [-.76,.76]:
  cube('Ventilación',(xx,-.81,1.10),(.25,.06,.17),dark)
  for z in [.07,.14]:ball((xx,-1.04,z+.12),.20,gold,(.78,.74,1.15))
 cube('Tablón del pósito',(0,-.87,1.33),(.76,.07,.17),wood)
def pennant(x,y,z,c):
 cyl('Asta',(x,y,z+.25),.023,.58,wood);cube('Pendón',(x+.13,y,z+.36),(.26,.035,.23),c,.008)
for kind in ['farm','well','store','tavern','barracks','chapel','forge']:
 for lv in [2,4]:
  for o in parts:bpy.data.objects.remove(o,do_unlink=True)
  parts.clear()
  if kind=='store':
   granary()
   for x in [-.91,.91]:cube('Contrafuerte',(x,-.73,.65),(.20,.20,1.16),cream,.018)
   for xx in [-.66,.66]:cube('Saco adicional',(xx,-1.10,.23),(.28,.26,.38),gold,.09)
   if lv==4:
    cube('Granero alto',(0,.30,1.79),(.95,.83,.88),adobe,.035)
    roof(0,.30,2.22,1.02,.88,.34,True);win(0,-.13,1.80,.25,.30)
  elif kind=='farm':
   other('farm')
   for yy in [-.79,.79]:cube('Margen de piedra',(0,yy,.17),(2.18,.12,.20),stone,.027)
   for xx in [-.96,.96]:
    for yy in [-.74,.74]:cube('Pilar de linde',(xx,yy,.28),(.10,.10,.41),wood,.03)
   for xx in [-.64,.0,.64]:ball((xx,.75,.33),.20,gold,(1,.8,1))
   if lv==4:
    cube('Aperos y protección',(0,.69,.30),(1.6,.47,.21),wood,.025)
    for xx in [-.60,.60]:cube('Pilar de cobertizo',(xx,.69,.61),(.10,.12,.74),wood,.02)
    roof(0,.69,.94,1.55,.59,.22)
    for xx in [-.48,0,.48]:ball((xx,.68,.48),.17,gold,(1,.75,1.12))
  elif kind=='well':
   other('well')
   cyl('Plaza circular',(0,0,.07),.88,.14,cream,20)
   cyl('Moldura',(0,0,.45),.65,.16,stone,18)
   cyl('Agua visible',(0,0,.543),.42,.012,water,24)
   for xx in [-.59,.59]:cube('Refuerzo de columna',(xx,.01,.46),(.22,.22,.85),stone,.025)
   cyl('Torno',(0,0,1.03),.085,1.18,dark,12,(0,pi/2,0));cyl('Manivela',(.68,0,1.03),.19,.06,iron,14,(0,pi/2,0))
   if lv==4:
    cube('Base de abrevadero',(0,-.83,.17),(1.08,.46,.32),stone,.07)
    cube('Lámina de agua',(0,-.83,.335),(.78,.28,.018),water,.02)
    for x in [-.56,.56]:cube('Pilar encalado',(x,0,1.13),(.23,.23,1.22),cream,.02)
    cube('Remate de pórtico',(0,0,1.52),(1.44,.22,.23),cream,.03)
  elif kind=='tavern':
   house('tavern')
   for x in [-.84,.85]:
    cube('Banco',(x,-1.13,.14),(.38,.22,.16),wood,.035)
    ball((x,-.82,1.17),.077,gold,(.78,.8,1.2))
   cube('Letrero saliente',(.95,-.85,1.36),(.07,.34,.31),wood,.03)
   if lv==4:
    cube('Terraza de piedra',(0,-1.15,.08),(1.95,.58,.16),cream,.025)
    for x in [-.85,.85]:cube('Pilar de porche',(x,-1.39,.55),(.12,.12,1),wood,.02)
    roof(0,-1.19,1.05,2.05,.64,.19)
    for x in [-.56,.55]:cyl('Mesa',(x,-1.17,.30),.22,.08,wood,12);cyl('Pie de mesa',(x,-1.17,.17),.065,.24,wood,8)
  elif kind=='barracks':
   house('barracks')
   for xx in [-.91,.91]:cube('Columna de cuartel',(xx,-.69,.55),(.19,.21,1.03),cream,.025)
   for xx in [-.64,.62]:pennant(xx,-.83,1.14,blue)
   cube('Armero de madera',(-.74,-.99,.24),(.48,.37,.45),wood,.03)
   if lv==4:
    cube('Cuerpo de vigilancia',(0,.32,1.61),(.85,.70,.79),stone,.03)
    roof(0,.32,2.0,.96,.78,.31,True);pennant(.0,.32,2.25,blue)
    cube('Paño frontal',(0,-.79,.90),(.26,.06,.47),red,.017)
  elif kind=='chapel':
   house('chapel')
   for x in [-.88,.41]:flower(x,-1.19,.22)
   cube('Escalinata',(-.35,-1.38,.10),(1.50,.34,.19),cream,.035)
   if lv==4:
    cube('Sillar de pórtico',(-1.11,-.98,.60),(.22,.29,1.02),stone,.022)
    cube('Cornisa de piedra',(-.17,-1.13,1.20),(2.28,.15,.13),cream,.022)
    cube('Pináculo',(-1.1,.22,1.88),(.28,.28,.46),cream,.03)
    roof(-1.1,.22,2.11,.36,.36,.20,True)
  elif kind=='forge':
   house('forge')
   for xx in [-.74,.74]:cube('Zócalo de ladrillo',(xx,-.77,.27),(.20,.17,.48),brick,.02)
   cube('Banco de trabajo',(0,-.94,.27),(.86,.30,.15),wood,.02)
   for xx in [-.24,.24]:cube('Pata',(xx,-.94,.13),(.10,.16,.24),wood,.015)
   if lv==4:
    cube('Almacén de herramientas',(.79,-.08,.59),(.50,.75,1.02),stone,.025)
    roof(.79,-.08,1.09,.61,.85,.25,True)
    cube('Tejadillo de trabajo',(-.15,-.95,1.11),(1.47,.53,.13),wood,.02)
    for x in [-.76,.48]:cube('Montante',(x,-1.16,.55),(.10,.11,1.0),wood,.018)
  scene.render.filepath=str(Path(OUT)/(('store_graner' if kind=='store' else kind)+str(lv)+'.png'))
  bpy.ops.render.render(write_still=True)
print('GROWTH V43 COMPLETE')
