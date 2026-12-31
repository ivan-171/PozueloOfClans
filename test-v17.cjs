const G=require('./engine.js'),A=require('node:assert/strict'),roads=require('./roads.json');
function pointSegment(p,a,b){let dx=b[0]-a[0],dy=b[1]-a[1],t=G.cap(((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy||1),0,1);return Math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)}
for(let i=0;i<1000;i++){let s=G.fresh(0),r=G.rng(i);for(let j=0;j<20;j++)G.move(s,s.builds[j%s.builds.length].id,2+Math.floor(r()*20),2+Math.floor(r()*20));let before=JSON.stringify(s),links=G.landscapeLinks(roads,s.builds);A.equal(JSON.stringify(s),before);
for(let b of s.builds.filter(b=>b.type!=='wall')){let p=[b.x,b.y],d=Math.min(...roads.flatMap(r=>r.points.slice(1).map((q,i)=>pointSegment(p,r.points[i],q))));if(d>.52)A.ok(links.some(l=>l.kind==='approach'&&l.a[0]===p[0]&&l.a[1]===p[1]),'building approach');}
for(let l of links){A.ok(l.a.every(Number.isFinite)&&l.b.every(Number.isFinite));if(l.kind==='approach')A.ok(roads.some(r=>r.points.slice(1).some((q,i)=>pointSegment(l.b,r.points[i],q)<1e-7)));}
}
console.log('PASS 1,000 layouts: every off-road building has a connector, finite, no mutation')
