from pathlib import Path
p=Path('candidate-v39/template.html')
s=p.read_text()
a=s.index('function roadStroke(')
b=s.index('function ellipse(',a)
s=s[:a]+'''// The road graph and coordinates stay exact; only the painted corner radius changes.
function roadCorners(points,r){
 return points.map((p,i)=>{if(!i||i===points.length-1)return {p,in:p,out:p};let prev=points[i-1],next=points[i+1],a=Math.hypot(p.x-prev.x,p.y-prev.y),b=Math.hypot(next.x-p.x,next.y-p.y),d=Math.min(r,a*.22,b*.22);return {p,in:a?{x:p.x+(prev.x-p.x)*d/a,y:p.y+(prev.y-p.y)*d/a}:p,out:b?{x:p.x+(next.x-p.x)*d/b,y:p.y+(next.y-p.y)*d/b}:p}});
}
let dirtSurface=null;
function roadMaterial(){
 if(!dirtSurface){dirtSurface=document.createElement('canvas');dirtSurface.width=dirtSurface.height=128;let c=dirtSurface.getContext('2d'),r=G.rng(5827);c.fillStyle='#c7a978';c.fillRect(0,0,128,128);for(let n=0;n<3400;n++){let x=r()*128,y=r()*128,k=.35+r()*1.9;c.fillStyle=n%4===0?'#ead6a980':n%4===1?'#8d744c66':n%4===2?'#b4976b55':'#f3d9a955';c.fillRect(x,y,k,k*.58)}for(let n=0;n<48;n++){let x=r()*128,y=r()*128;c.fillStyle=n%2?'#e7d0a39c':'#967c5590';c.beginPath();c.ellipse(x,y,1+r()*2,.6+r(),r()*Math.PI,0,Math.PI*2);c.fill()}}
 let p=ctx.createPattern(dirtSurface,'repeat');if(p?.setTransform&&typeof DOMMatrix==='function'){let q=Math.max(.2,S*.037);p.setTransform(new DOMMatrix([q,0,0,q,ox,oy]))}return p||'#c7a978';
}
function roadStroke(paths,color,width){if(!paths.length)return;ctx.beginPath();for(let ps of paths){if(ps.length<2)continue;let cs=roadCorners(ps,S*.17);ctx.moveTo(cs[0].p.x,cs[0].p.y);for(let i=1;i<cs.length-1;i++){let c=cs[i];ctx.lineTo(c.in.x,c.in.y);ctx.quadraticCurveTo(c.p.x,c.p.y,c.out.x,c.out.y)}let e=cs[cs.length-1].p;ctx.lineTo(e.x,e.y)}ctx.strokeStyle=color;ctx.lineWidth=width;ctx.lineCap='round';ctx.lineJoin='round';ctx.stroke()}
function roadNetwork(main,paths){
 // Outer banks, earth shoulders, then a continuous material. Junctions never retain a rim.
 roadStroke(main,'#7c79524d',S*1.22);roadStroke(paths,'#7c795245',S*.57);
 roadStroke(main,'#aa8c5f',S*.99);roadStroke(paths,'#ad9268',S*.42);
 let material=roadMaterial();roadStroke(main,material,S*.83);roadStroke(paths,material,S*.32);
 ctx.save();ctx.globalAlpha=.30;roadStroke(main,'#e1c38f',S*.30);ctx.restore();
}
''' + s[b:]
# Soften the checkerboard farmland perimeter with headlands, varied direction and crop detail.
s=s.replace("let c=biome.field[tone],m=.11;", "let c=biome.field[tone],m=.22;")
s=s.replace("let spacing=.38+tone*.045;for(let n=.28;", "let spacing=.39+tone*.053;for(let n=.34;")
s=s.replace("line(ps,tone===2?'#46633362':'#63432649',Math.max(.65,S*.055));", "line(ps,tone===2?'#46633375':'#63432667',Math.max(.65,S*.067));")
s=s.replace("line(hi,tone===2?'#b4c17447':'#f8d69740',Math.max(.4,S*.035));", "line(hi,tone===2?'#b4c1745c':'#f8d69750',Math.max(.45,S*.045));")
s=s.replace("line([project(x+.18,y+.18),project(x+width-.18,y+.18)],'#ddd19b55',Math.max(.5,S*.055));", "line([project(x+.25,y+.24),project(x+width-.25,y+.24)],'#ddd19b88',Math.max(.6,S*.075));")
# Add ground texture to field boundaries as well as meadow; existing surface shader remains outside roads.
s=s.replace("let base=ctx.createLinearGradient(0,oy", "paintSurface();\nlet base=ctx.createLinearGradient(0,oy",1)
s=s.replace('V38.0','V39.0')
s=s.replace("a.total+' victorias de 3 estrellas","a.total+(a.total===1?' victoria':' victorias')+' de 3 estrellas")
s=s.replace("a.total+' aldeas · página ","a.total+(a.total===1?' aldea':' aldeas')+' · página ")
p.write_text(s)
