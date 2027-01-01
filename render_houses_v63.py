"""Original fictional residential milestones using established village palette."""
from pathlib import Path
src=Path('hd_render_houses_v22.py').read_text()
exec(src[:src.index("for kind in ['house_lime'")])
OUT='assets-v63';Path(OUT).mkdir(exist_ok=True)
scene.render.resolution_x=384;scene.render.resolution_y=384;scene.cycles.samples=96
for kind in ['house4','house_lime4','house_adobe4']:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear()
 if kind=='house_lime4':
  h=body(0,0,1.90,1.48,1.62,cream);roof(0,0,h,1.90,1.48,.46,True)
  door(-.38,-.75,.46,.39,.75);win(.39,-.75,.65,.36,.38)
  for xx in [-.44,.44]:
   win(xx,-.75,1.37,.30,.34)
   for side in [-1,1]:cube('Contraventana azul',(xx+side*.21,-.81,1.37),(.11,.06,.36),blue,.018)
  cube('Chimenea de adobe',(.53,.36,2.1),(.25,.25,.58),brick)
  cube('Poyete de piedra',(.42,-.98,.14),(.65,.23,.13),stone)
  roof(-.34,-.99,.92,.99,.56,.14)
  for xx in [-.73,.10]:cube('Pilar', (xx,-1.23,.46),(.10,.10,.9),wood)
  cube('Puerta azul',(-.38,-.828,.45),(.32,.048,.68),blue)
  for xx in [-.84,.85]:flower(xx,-.91)
 elif kind=='house_adobe4':
  h=body(-.12,0,1.56,1.34,1.77,adobe);roof(-.12,0,h,1.56,1.34,.53)
  door(-.18,-.69,.49,.38,.78)
  for xx in [-.55,.30]:win(xx,-.69,1.48,.28,.33)
  cube('Viga de portal',(-.20,-.77,1.03),(.88,.16,.12),dark)
  cube('Zócalo de cal',(-.12,-.70,.20),(1.6,.045,.24),cream)
  cube('Leñera',(.89,-.08,.32),(.47,.67,.65),wood);roof(.91,-.08,.66,.58,.77,.24,True)
  for j in range(3):cyl('Leña',(.84,-.46,.21+j*.14),.08,.35,wood,8,(pi/2,0,0))
  cube('Chimenea de ladrillo',(-.60,.29,2.25),(.24,.23,.55),brick)
  for xx in [-.82,.58]:
   for z in [.48,.91,1.35]:cube('Sillar de refuerzo',(xx,-.69,z),(.15,.06,.19),stone,.02)
 else:
  h=body(0,0,1.74,1.4,1.68,adobe);roof(0,0,h,1.74,1.4,.48)
  door(.31,-.71,.46,.35,.74);win(-.37,-.71,.69,.32,.38)
  for xx in [-.42,.42]:win(xx,-.72,1.40,.29,.29)
  cube('Balconada de madera',(0,-.92,1.14),(1.32,.42,.14),wood,.035)
  for xx in [-.59,-.34,-.1,.1,.34,.59]:cube('Balaustre',(xx,-1.10,1.28),(.055,.055,.25),dark,.01)
  cube('Pasamanos',(0,-1.11,1.42),(1.28,.08,.07),wood,.02)
  cube('Chimenea',(-.50,.29,2.09),(.22,.24,.63),brick)
  flower(-.67,-.87);flower(-.38,-.87)
 scene.render.filepath=str(Path(OUT)/(kind+'.png'));bpy.ops.render.render(write_still=True)
print('V63 HOUSES COMPLETE')
