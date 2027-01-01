"""Original ear-of-wheat miniature meshes for all three visual farm tiers."""
from pathlib import Path
src=Path('hd_render_forge.py').read_text();exec(src[:src.index("for kind in ['forge']:")])
OUT='assets-v69';Path(OUT).mkdir(exist_ok=True)
scene.render.resolution_x=384;scene.render.resolution_y=384;scene.cycles.samples=96
soil=mat('Tierra arada',(.35,.225,.12));rowSoil=mat('Surco oscuro',(.24,.145,.07));straw=[mat('Trigo '+str(i),c,.7) for i,c in enumerate([(.63,.39,.09),(.81,.55,.13),(.98,.73,.2),(.70,.47,.12)])]
def field(level):
 r=random.Random(28661+level);cube('Tierra de la era',(0,0,.035),(2.28,1.82,.12),soil,.04)
 verts=[];faces=[];idx=[]
 def point(v):verts.append(tuple(v));return len(verts)-1
 def face(coords,material):faces.append(tuple(point(x) for x in coords));idx.append(material)
 def rod(base,top,rad,m):
  for j in range(5):
   a=2*pi*j/5;b=2*pi*(j+1)/5;dx=cos(a)*rad;dy=sin(a)*rad;ex=cos(b)*rad;ey=sin(b)*rad
   face([(base[0]+dx,base[1]+dy,base[2]),(base[0]+ex,base[1]+ey,base[2]),(top[0]+ex,top[1]+ey,top[2]),(top[0]+dx,top[1]+dy,top[2])],m)
 def blade(base,ang,length,h,m):
  x,y,z=base;dx,dy=cos(ang),sin(ang);face([(x,y,z),(x+dx*length*.46-dy*.035,y+dy*length*.46+dx*.035,z+h*.75),(x+dx*length,y+dy*length,z+h),(x+dx*length*.46+dy*.035,y+dy*length*.46-dx*.035,z+h*.75)],m)
 for i in range(8):
  x=-.94+i*.264;cube('Caballón',(x,0,.112),(.17,1.66,.08),rowSoil,.022)
  for j in range(9 if level>=2 else 8):
   y=-.69+j*(1.4/(8 if level>=2 else 7))
   for n in range(2 if level>=4 or (level>=2 and (i+j)%3==0) else 1):
    if level>=4 and j>=7:continue
    xx=x+r.uniform(-.061,.061);yy=y+r.uniform(-.057,.057)+(n-.5)*.064
    z=.13;h=r.uniform(.29,.50)+(level*.02);dx=r.uniform(-.045,.045);dy=r.uniform(-.048,.048)
    rod((xx,yy,z),(xx+dx,yy+dy,z+h),.009,0)
    for k in range(2):blade((xx+dx*.4,yy+dy*.4,z+h*(.25+.22*k)),r.random()*2*pi,r.uniform(.085,.17),r.uniform(.035,.12),1)
    # A full wheat ear with staggered paired kernels; each is a stylized diamond, not spheres on sticks.
    cx=xx+dx;cy=yy+dy
    for k in range(4):
     zz=z+h-.065+k*.038;ang=(i+j)*pi*.37+k*pi
     for side in [-1,1]:
      ux=cos(ang)*side;uy=sin(ang)*side;wx,wy=-uy*.017,ux*.017
      p0=(cx,cy,zz-.025);p1=(cx+ux*.042+wx,cy+uy*.042+wy,zz+.015);p2=(cx+ux*.045,cy+uy*.045,zz+.055);p3=(cx+ux*.042-wx,cy+uy*.042-wy,zz+.015)
      face([p0,p1,p2,p3],2 if (i+j+k+n)%3 else 3)
 me=bpy.data.meshes.new('Espigas');me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new('Espigas de trigo',me);bpy.context.collection.objects.link(o);parts.append(o)
 for m in straw:me.materials.append(m)
 for i,f in enumerate(me.polygons):f.material_index=idx[i]
 for xx in [-1.12,1.12]:cube('Linde baja',(xx,0,.07),(.07,1.82,.13),stone,.023)
 if level>=2:
  for yy in [-.89,.89]:cube('Linde de piedra',(0,yy,.08),(2.26,.08,.15),stone,.018)
  for xx in [-1.11,1.11]:
   for yy in [-.89,.89]:cube('Poste cerco',(xx,yy,.20),(.10,.10,.39),wood,.015)
 if level==2:
  for xx in [-.67,.02,.71]:
   cube('Fardo de gavillas',(xx,.78,.20),(.29,.25,.24),straw[1],.07)
   for yy in [.72,.83]:cube('Cuerda de atado',(xx,yy,.325),(.30,.025,.025),dark,.006)
 if level>=4:
  for xx in [-.93,.93]:cube('Poste cobertizo',(xx,.72,.44),(.10,.10,.75),wood,.012)
  roof(0,.70,.79,2.0,.48,.20)
  for xx in [-.7,-.15,.42]:ball((xx,.79,.24),.20,straw[1],(1,.7,.95))
for lv in [1,2,4]:
 for o in parts:bpy.data.objects.remove(o,do_unlink=True)
 parts.clear();field(lv)
 scene.render.filepath=str(Path(OUT)/('farm'+(str(lv) if lv>1 else '')+'.png'));bpy.ops.render.render(write_still=True)
print('FARMS V69 COMPLETE')
