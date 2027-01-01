"""Re-render all original miniatures with coordinated physically shaded materials.
Preserves camera, anchor and geometry; no external assets."""
from pathlib import Path
import re, subprocess, sys
root=Path(__file__).parent
out=root/'assets-hd';out.mkdir(exist_ok=True)
matdef="""def mat(name,rgb,rough=.8):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
 n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');p.inputs['Roughness'].default_value=rough
 if rough>.5:
  t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=7.5;t.inputs['Detail'].default_value=4;t.inputs['Roughness'].default_value=.67
  tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Generated'],t.inputs['Vector'])
  ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[0].color=(*[max(.008,c*.62) for c in rgb],1);ramp.color_ramp.elements[1].position=.84;ramp.color_ramp.elements[1].color=(*[min(1,c*1.25) for c in rgb],1);l.new(t.outputs['Fac'],ramp.inputs[0]);l.new(ramp.outputs[0],p.inputs['Base Color'])
  fine=n.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=36;fine.inputs['Detail'].default_value=2;l.new(tc.outputs['Generated'],fine.inputs['Vector'])
  bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.055;l.new(fine.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs['Normal'],p.inputs['Normal'])
 else:p.inputs['Base Color'].default_value=(*rgb,1)
 return m
"""
for file in ['render_sprites.py','render_growth.py','render_houses_v22.py','render_forge.py','render_landscape.py','render_troops.py','render_village_life.py']:
 s=(root/file).read_text()
 s=re.sub(r'^OUT=.*$',f"OUT={str(out)!r};os.makedirs(OUT,exist_ok=True)",s,flags=re.M)
 s=re.sub(r'def mat\(.*?\n(?=adobe=)',matdef,s,flags=re.S)
 s=re.sub(r'scene.cycles.samples=\d+;scene.cycles.use_denoising=False','scene.cycles.samples=96;scene.cycles.use_denoising=False',s)
 s=re.sub(r'scene.render.resolution_x=\d+;scene.render.resolution_y=\d+','scene.render.resolution_x=384;scene.render.resolution_y=384',s)
 s=re.sub(r'scene.view_settings.exposure=-?\d+(?:\.\d+)?','scene.view_settings.exposure=-.44',s)
 s=s.replace("scene.world.color=(.32,.32,.32)","scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.32,.45,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.35")
 s=s.replace("[((-3,-4,7),1100,5),((4,2,5),750,4),((1,-4,2),150,3)]","[((-4,-4,7),1500,2.4),((4,2,5),450,4),((1,-4,2),110,4)]")
 s=s.replace("o.data.energy=power;o.data.shape","o.data.energy=power;o.data.color=(1,.87,.68) if power>1000 else (.72,.86,1);o.data.shape")
 # extra layered canopy, a visible split trunk and irregular cluster silhouette
 if file=='render_sprites.py':
  s=s.replace("for x,y,z,r in [(0,0,1.58,.53),(.21,.02,1.32,.42),(-.17,.16,1.31,.41),(.02,-.20,1.39,.42)]:ball((x,y,z),r,green if x>.05 else leaf,(1,1,.95))","""for x,y,z,r in [(0,0,1.58,.53),(.32,.08,1.35,.43),(-.29,.21,1.33,.43),(.05,-.32,1.43,.46),(-.12,-.12,1.88,.39),(.3,-.23,1.68,.37),(-.4,-.14,1.57,.34),(.25,.36,1.51,.37)]:
   ball((x,y,z),r,green if x>.05 else leaf,(1.13,.97,.86))
  for x,y,z in [(0.23,.1,.84),(-.19,.12,.87),(.02,-.18,.92)]:
   cube('Rama',(x*.5,y*.5,z),(.11,.12,.72),wood,.03,(-.29 if y<0 else .19,.40 if x>0 else -.40,0))""")
 path=root/('hd_'+file);path.write_text(s)
 print('Rendering',file,flush=True)
 with open(root/('hd_'+file+'.log'),'w') as log:
  subprocess.run(['blender','-b','-t','6','--python',str(path)],stdout=log,stderr=subprocess.STDOUT,check=True)
  if 'Traceback' in Path(log.name).read_text():raise RuntimeError('Render failed: '+file)
print('COMPLETE',len(list(out.glob('*.png'))))
