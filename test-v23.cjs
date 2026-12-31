const assert=require('node:assert/strict'),fs=require('fs'),m=require('./hit-masks.json');const s=fs.readFileSync(__dirname+'/template.html','utf8');const a=s.indexOf('function pickSprite'),b=s.indexOf('function building',a);let pick=new Function('HIT_MASKS',s.slice(a,b)+';return pickSprite')(m)
const point=(q,x,y)=>[q.left+(x+.5)/32*q.z,q.top+(y+.5)/32*q.z];
let count=0;for(let [art,rows] of Object.entries(m)){
 assert.equal(rows.length,32);assert(rows.some(x=>x));assert(rows.some(x=>x!==0xffffffff));
 for(let z of [40,60,90,150])for(let [ox,oy] of [[0,0],[20,10],[-33,23]]){
  let q={art,id:1,z,left:ox,top:oy,x:ox+z/2,y:oy+z*.55,r:0};
  for(let y=0;y<32;y++)for(let x=0;x<32;x++){let [px,py]=point(q,x,y),want=(rows[y]>>>x)&1;assert.equal(!!pick([q],px,py),!!want);count++}
  let upper={...q,id:2};let y=rows.findIndex(x=>x!==0),x=Array.from({length:32},(_,i)=>i).find(i=>rows[y]>>>i&1);let [px,py]=point(q,x,y);assert.equal(pick([q,upper],px,py).id,2);
 }
}
assert.equal(pick([{x:0,y:0,r:14,id:1},{x:9,y:0,r:14,id:2}],2,0).id,1)
assert.equal(pick([{x:0,y:0,r:14,id:1}],25,0),null)
console.log('PASS',count,'alpha-pixel checks; frontmost selection, nearest forgiving fallback')
const i=s.indexOf('function anchoredPan'),j=s.indexOf('function clampPan',i);const anchor=new Function(s.slice(i,j)+';return anchoredPan')();
let n=0;for(let [w,h] of [[320,280],[393,510],[524,336],[900,850]])for(let z0 of [.65,1,1.8,2.6])for(let z1 of [.65,1,1.8,2.6])for(let x of [10,w/2,w-10])for(let y of [10,h/2,h-10])for(let shift of [-20,0,20]){
 const a={x,y},p={x:shift,y:-shift},b={x:x+shift,y:y-shift},q=anchor(z0,z1,p,a,b,w,h),r=z1/z0;
 assert(Math.abs(w/2+q.x+(a.x-w/2-p.x)*r-b.x)<1e-8);
 assert(Math.abs(h/2+q.y+(a.y-h/2-p.y)*r-b.y)<1e-8);n++;
}
console.log('PASS',n,'zoom anchor checks prior to intentional pan clamp')
const start=s.indexOf('function panLimits');const limFn=new Function(s.slice(start,s.indexOf('function clampPan',start))+';return panLimits')();
for(let [w,h] of [[320,280],[393,510],[524,336],[900,850]])for(let z of [.65,1,1.8,2.6]){let l=limFn(w,h,z),scale=Math.min(w/49,h/27)*z;
 assert(w/2+24*scale-l.x>=Math.min(80,w*.25)-1e-8);
 assert(h/2+24*.49*scale-l.y>=Math.min(80,h*.25)-1e-8)}
console.log('PASS pan limits preserve board bounding extent at 16 view combinations')
