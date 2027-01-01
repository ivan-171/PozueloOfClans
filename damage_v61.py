from pathlib import Path
p=Path('candidate-v61/template.html')
s=p.read_text()
a=s.index('function placeDamageLabel('); b=s.index('const troopTopV60=',a)
s=s[:a]+'''function placeDamageLabel(x,y,w,h,used,viewW,viewH,reserved=[]){
 const offsets=[[0,0],[0,-h],[w*.66,-h*.65],[-w*.66,-h*.65],[0,-h*2],[w*.70,h*.65],[-w*.70,h*.65],
 [w+3,0],[-w-3,0],[0,h+3],[w+3,-h-3],[-w-3,-h-3],[w+3,h+3],[-w-3,h+3],[0,-h*3-4],
 [w*1.65,-h*1.3],[-w*1.65,-h*1.3],[w*1.65,h*1.3],[-w*1.65,h*1.3],[0,h*2+4]];
 let best=null;const area=(r,q)=>Math.max(0,Math.min(r.x+r.w,q.x+q.w)-Math.max(r.x,q.x))*Math.max(0,Math.min(r.y+r.h,q.y+q.h)-Math.max(r.y,q.y));
 for(let [dx,dy] of offsets){let px=Math.max(w/2+2,Math.min(viewW-w/2-2,x+dx)),py=Math.max(h/2+2,Math.min(viewH-h/2-2,y+dy)),r={x:px-w/2-1,y:py-h/2-1,w:w+2,h:h+2};let overlap=used.reduce((n,q)=>n+area(r,q),0),blocked=reserved.reduce((n,q)=>n+area(r,q),0),score=overlap*50+blocked*70+Math.hypot(px-x,py-y);if(!best||score<best.score)best={x:px,y:py,rect:r,score,overlap,blocked};if(overlap===0&&blocked===0&&Math.hypot(px-x,py-y)<.01)break}used.push(best.rect);return best;
}
function damageFont(scale){return Math.max(11,Math.min(18,scale*.62))}
function impactVisible(p,w,h){return p.x>=-12&&p.x<=w+12&&p.y>=-12&&p.y<=h+12}
''' + s[b:]
s=s.replace("for(let {u,x,y} of livingRows){if(u.hp>=u.max)continue;","const hpRects=[];for(let {u,x,y} of livingRows){if(u.hp>=u.max)continue;",1)
s=s.replace("q.y+=m.barY;line(","q.y+=m.barY;hpRects.push({x:q.x-bw/2-2,y:q.y-Math.max(3,S*.16)/2-2,w:bw+4,h:Math.max(3,S*.16)+4});line(",1)
s=s.replace("ctx.globalAlpha=(1-age)*.92;if(!reduced||age<.5){ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='bold '+Math.max(11,S*.62)+'px system-ui';","ctx.globalAlpha=(1-age)*.92;if((!reduced||age<.5)&&impactVisible(p,W,H)){ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='bold '+damageFont(S)+'px system-ui';",1)
s=s.replace("lh=Math.max(11,S*.62)+2,lw=ctx.measureText(txt).width+4,lp=placeDamageLabel(p.x,p.y-S*(.4+age*.5),lw,lh,labelRects,W,H)","lh=damageFont(S)+2,lw=ctx.measureText(txt).width+4,lp=placeDamageLabel(p.x,p.y-S*(.4+age*.5),lw,lh,labelRects,W,H,hpRects)",1)
s=s.replace('lp=placeDamageLabel(p.x,p.y-S*(.4+age*.5),lw,lh,labelRects,W,H,hpRects);ctx.strokeText',"lp=placeDamageLabel(p.x,p.y-S*(.4+age*.5),lw,lh,labelRects,W,H,hpRects);if(Math.hypot(lp.x-p.x,lp.y-(p.y-S*(.4+age*.5)))>18){ctx.save();ctx.globalAlpha*=.40;line([{x:p.x,y:p.y-S*.18},{x:lp.x,y:lp.y+lh*.45}],'#413623',1);ctx.restore()}ctx.strokeText",1)
s=s.replace('V60.0','V61.0')
p.write_text(s)
