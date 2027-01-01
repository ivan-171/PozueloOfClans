from pathlib import Path
p=Path('candidate-v71/template.html');s=p.read_text()
a=s.index('let dirtSurface=null;')
b=s.index('function roadStroke(',a)
s=s[:a]+'''let dirtSurfaces=[];
function roadPalette(bi){
 const styles=[
  {base:'#c7a978',bank:'#7c79524d',edge:'#aa8c5f',path:'#ad9268',dust:'#e6cb99',rut:'#9d7d4d',chips:['#ead6a980','#8d744c66','#b4976b55','#f3d9a955']},
  {base:'#a99b73',bank:'#56674550',edge:'#8e825b',path:'#92846b',dust:'#c9b890',rut:'#70664a',chips:['#d3c7a880','#786d4c66','#b8a47c55','#e7d5ad55']},
  {base:'#be9667',bank:'#8c68464d',edge:'#a47b50',path:'#b18b5b',dust:'#e4b987',rut:'#8e6546',chips:['#ddc09280','#90634566','#c39f7455','#f1cd9e55']}
 ];return styles[bi]||styles[0];
}
function roadMaterial(bi){
 let palette=roadPalette(bi);
 if(!dirtSurfaces[bi]){let surf=document.createElement('canvas');surf.width=surf.height=128;let c=surf.getContext('2d'),r=G.rng(5827+bi*313);c.fillStyle=palette.base;c.fillRect(0,0,128,128);for(let n=0;n<3400;n++){let x=r()*128,y=r()*128,k=.35+r()*1.9;c.fillStyle=palette.chips[n%4];c.fillRect(x,y,k,k*.58)}for(let n=0;n<48;n++){let x=r()*128,y=r()*128;c.fillStyle=palette.chips[n%2];c.beginPath();c.ellipse(x,y,1+r()*2,.6+r(),r()*Math.PI,0,Math.PI*2);c.fill()}dirtSurfaces[bi]=surf}
 let p=ctx.createPattern(dirtSurfaces[bi],'repeat');if(p?.setTransform&&typeof DOMMatrix==='function'){let q=Math.max(.2,S*.037);p.setTransform(new DOMMatrix([q,0,0,q,ox,oy]))}return p||palette.base;
}
function roadLane(points,offset){
 return points.map((p,i)=>{
  let a=points[Math.max(0,i-1)],b=points[Math.min(points.length-1,i+1)],dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy);
  if(!len){a=points[Math.max(0,i-1)];dx=p.x-a.x;dy=p.y-a.y;len=Math.hypot(dx,dy)}
  return len?{x:p.x-dy/len*offset,y:p.y+dx/len*offset}:{x:p.x,y:p.y}
 });
}
'''+s[b:]
a=s.index('function roadNetwork(');b=s.index('function ellipse(',a)
s=s[:a]+'''function roadNetwork(main,paths,bi=0){
 // Natural local soil, worn wheel-track impressions, and a distinct narrow footpath.
 let c=roadPalette(bi);
 roadStroke(main,c.bank,S*1.22);roadStroke(paths,c.bank,S*.57);
 roadStroke(main,c.edge,S*.99);roadStroke(paths,c.path,S*.42);
 let material=roadMaterial(bi);roadStroke(main,material,S*.83);roadStroke(paths,material,S*.32);
 ctx.save();ctx.globalAlpha=.25;roadStroke(main,c.dust,S*.23);ctx.restore();
 if(S>=8){
  let lanes=main.flatMap(path=>[roadLane(path,-S*.19),roadLane(path,S*.19)]);
  ctx.save();ctx.globalAlpha=.28;roadStroke(lanes,c.rut,Math.max(.5,S*.10));ctx.restore();
  // Repaint small footpaths on top at junctions, avoiding individual rails crossing footpaths.
  roadStroke(paths,material,S*.32);
 }
}
'''+s[b:]
s=s.replace('roadNetwork(mainPaths,minorPaths);','roadNetwork(mainPaths,minorPaths,bi);',1).replace('roadNetwork(routes,[]);','roadNetwork(routes,[],bi);',1)
a="enemy.matchStyle==='Fortaleza veterana'?'Veterana':enemy.matchStyle||'Rival IA'"
b="enemy.matchStyle==='Fortaleza veterana'?'Veterana':enemy.matchStyle==='Ejército incompleto'?'Rival adaptado':enemy.matchStyle||'Rival IA'"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V70.0','V71.0');p.write_text(s)
