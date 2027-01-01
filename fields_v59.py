from pathlib import Path
p=Path('candidate-v59/template.html')
s=p.read_text()
a=s.index('// V21: varied field parcels')
b=s.index('\n\npaintSurface();',a)
s=s[:a]+'''// V59: field geometry remains decorative; crops are visually distinct at phone scale.
for(let {x,y,width,depth,tone,seed} of fieldParcels(bi)){
 let p0=project(x,y),p1=project(x+width,y+depth),p2=project(x+width,y),p3=project(x,y+depth);
 if(Math.max(p0.x,p1.x,p2.x,p3.x)<=-terrainPad.x-20||Math.min(p0.x,p1.x,p2.x,p3.x)>=W+terrainPad.x+20||Math.max(p0.y,p1.y,p2.y,p3.y)<=-terrainPad.y-20||Math.min(p0.y,p1.y,p2.y,p3.y)>=H+terrainPad.y+20)continue;
 let c=biome.field[tone],style=fieldStyle(tone,bi),m=.26;
 let corners=[project(x+m,y+m),project(x+width-m,y+m),project(x+width-m,y+depth-m),project(x+m,y+depth-m)];
 poly([project(x+.04,y+.04),project(x+width-.04,y+.04),project(x+width-.04,y+depth-.04),project(x+.04,y+depth-.04)],style.margin);
 poly(corners,c,'#6d62424a',Math.max(.5,S*.035));
 let rr=G.rng(seed),along=width>=depth;
 const row=(n,k=0,z=0)=>along?[project(x+.40,y+n+k,z),project(x+width-.40,y+n+k,z)]:[project(x+n+k,y+.40,z),project(x+n+k,y+depth-.40,z)];
 for(let n=.55;n<(along?depth:width)-.45;n+=style.spacing){
  let ps=row(n);line(ps,style.dark,Math.max(.55,S*style.thickness));
  if(style.raised)line(row(n,-.08,.06),style.light,Math.max(.5,S*style.thickness*.56));
  if(style.plants&&S>=7){let length=along?width:depth;for(let t=.58;t<length-.52;t+=style.plants){let delta=(rr()-.5)*.11,a=along?x+t:x+n+delta,b=along?y+n+delta:y+t,p=project(a,b,.06);ellipse(p,S*.075,S*.047,style.light);}}
 }
 // The headlands are left clear; dirt tracks and road network are painted above them.
 line([project(x+.28,y+.30),project(x+width-.28,y+.30)],'#dfc99b73',Math.max(.5,S*.055));
}
''' +s[b:]
a=s.index('function biomeFor(')
s=s[:a]+'''function fieldParcels(bi){
 const bands=[[-48,72,-48,0],[-48,72,24,72],[-48,0,0,24],[24,72,0,24]],out=[];
 for(let k=0;k<bands.length;k++){let [x0,x1,y0,y1]=bands[k],pr=G.rng(542+k*8+bi*319),y=y0;
 while(y<y1){let depth=Math.min(y1-y,3.8+pr()*5.4),x=x0;
 while(x<x1){let width=Math.min(x1-x,4.2+pr()*8.6),tone=Math.floor(pr()*6);if(width>1&&depth>1)out.push({x,y,width,depth,tone,seed:Math.imul(Math.round(x*1000),73856093)^Math.imul(Math.round(y*1000),19349663)});x+=width}y+=depth}}
 return out;
}
function fieldStyle(tone,bi){
 const styles=[
  {spacing:.52,thickness:.20,dark:'#75532883',light:'#ebcc739c',raised:true,plants:0},
  {spacing:.69,thickness:.26,dark:'#795a2985',light:'#f0d48aa5',raised:true,plants:0},
  {spacing:.73,thickness:.21,dark:'#36562c92',light:'#b7c86da8',raised:true,plants:.65},
  {spacing:.84,thickness:.085,dark:'#71593970',light:'#e5d09c70',raised:false,plants:0},
  {spacing:.60,thickness:.15,dark:'#50372382',light:'#c49d6e74',raised:true,plants:0},
  {spacing:1.04,thickness:.10,dark:'#80633772',light:'#e0bd738a',raised:false,plants:.85}
 ];
 return {...styles[tone],margin:bi===1?'#81905a':bi===2?'#b0a16c':'#a3a369'};
}
''' +s[a:]
s=s.replace('V58.0','V59.0')
p.write_text(s)
