from pathlib import Path
p=Path('candidate-v68/template.html')
s=p.read_text()
a="function fieldParcels(bi){"
b="""// A living grassy headland, not a sharp square dividing village and farms.
function meadowEdge(bi){
 const r=G.rng(69117+bi*177),out=[];
 for(let side=0;side<4;side++){
  const p=(n,w)=>side===0?[n,-w]:side===1?[24+w,n]:side===2?[24-n,24+w]:[-w,24-n];
  let edge=[];
  for(let n=0;n<=24;n+=1.5){let v=Math.min(1,n/3,(24-n)/3),w=.28+v*(.65+r()*1.25);edge.push({n,w,inner:p(n,0),outer:p(n,w)})}
  out.push(edge);
 }
 return out;
}
function paintMeadowEdge(bi,base){
 const edges=meadowEdge(bi),outline=edges.flatMap(edge=>edge.map(q=>project(...q.outer)));
 // One continuous meadow, not an artificial band around a rectangular tile.
 ctx.save();ctx.filter='blur('+Math.max(.7,S*.085)+'px)';poly(outline,base);ctx.restore();
 poly(outline,base);
 for(let edge of edges){
  const r=G.rng(33+bi*23+edges.indexOf(edge)*73);
  for(let j=1;j<edge.length;j++){let a=edge[j-1],b=edge[j];for(let i=0;i<5;i++){
   let t=r(),u=.15+r()*.73,pt=a.inner.map((v,k)=>(v+(b.inner[k]-v)*t)+(a.outer[k]-v+(b.outer[k]-a.outer[k]-b.inner[k]+v)*t)*u),q=project(...pt);
   let h=S*(.06+r()*.14),w=S*(.03+r()*.06);
   line([{x:q.x-w,y:q.y-h*.6},q,{x:q.x+w,y:q.y-h}],i%3===0?'#d8cb906c':'#526b3f84',Math.max(.45,S*.035));
  }}
 }
}
function foundationSpec(type){
 if(type==='hall')return {radius:1.55,kind:'stone'};
 if(type==='chapel')return {radius:1.38,kind:'stone'};
 if(['tavern','store','barracks','forge'].includes(type))return {radius:1.21,kind:'earth'};
 if(['tower','cannon','well'].includes(type))return {radius:.93,kind:'stone'};
 if(type==='house')return {radius:1.07,kind:'earth'};
 return null;
}
function foundationRadius(b,bs){
 let spec=foundationSpec(b.type);if(!spec)return null;
 let sep=Math.min(b.x,b.y,24-b.x,24-b.y,...bs.filter(o=>o.id!==b.id).map(o=>Math.max(Math.abs(o.x-b.x),Math.abs(o.y-b.y))*.5));
 let rad=Math.min(spec.radius,sep-.08);return rad>=.48?{...spec,radius:rad}:null;
}
function paintFoundations(bs,bi){
 for(let b of bs){let f=foundationRadius(b,bs);if(!f)continue;let r=f.radius,x=b.x,y=b.y,cut=Math.min(.22,r*.21),pts=[[-r+cut,-r],[r-cut,-r],[r,-r+cut],[r,r-cut],[r-cut,r],[-r+cut,r],[-r,r-cut],[-r,-r+cut]],stone=f.kind==='stone';
  let ps=pts.map(([a,c])=>project(x+a,y+c)),fill=stone?'#c3b28e':bi===2?'#b59a6b':'#b5a27a';
  poly(ps,fill,stone?'#93866c':'#8e845c',Math.max(.5,S*.053));
  ctx.save();ctx.beginPath();ps.forEach((v,i)=>i?ctx.lineTo(v.x,v.y):ctx.moveTo(v.x,v.y));ctx.closePath();ctx.clip();
  let rand=G.rng((b.id||1)*871+bi*77);
  if(stone){for(let v=-r;v<r;v+=.34){line([project(x-r,y+v),project(x+r,y+v)],'#8d80646c',Math.max(.4,S*.037));for(let u=-r+(Math.round((v+r)/.34)%2)*.24;u<r;u+=.48){let a=project(x+u,y+v),z=project(x+u,y+v+.34);line([a,z],'#8d806461',Math.max(.4,S*.033));let q=project(x+u+.14,y+v+.10);ellipse(q,S*.036,S*.025,'#e8d4a674')}}}
  else for(let j=0;j<35;j++){let q=project(x+(rand()*2-1)*r,y+(rand()*2-1)*r);ellipse(q,S*(.023+rand()*.04),S*.024,j%2?'#ece0b26c':'#76654255')}
  ctx.restore();
 }
}
"""+a
assert a in s;s=s.replace(a,b,1)
a="paintSurface();\nlet base=ctx.createLinearGradient"
assert a in s
a="poly([project(0,0),project(24,0),project(24,24),project(0,24)],base,moving||buildType||showDeployment?'#6b754a':null,moving||buildType?1.5:0);"
assert a in s;s=s.replace(a,"paintMeadowEdge(bi,base);if(moving||buildType||showDeployment)poly([project(0,0),project(24,0),project(24,24),project(0,24)],'transparent','#6b754a',moving||buildType?1.5:.6);",1)
a="if(ownTerrain){ctx.save();const hall=homeLayout.find"
z=s.index(a);q=s.index("const links=G.landscapeLinks",z)
s=s[:z]+"if(ownTerrain){ctx.save();paintFoundations(homeLayout,bi);"+s[q:]
a="?.builds||[],routes=[];for(let r of G.rivalRoads(eb))"
assert a in s;s=s.replace(a,"?.builds||[],routes=[];paintFoundations(eb,bi);for(let r of G.rivalRoads(eb))",1)
s=s.replace("V67.0","V68.0")
p.write_text(s)
