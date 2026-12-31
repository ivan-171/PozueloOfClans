const assert=require('node:assert/strict'),fs=require('fs');let s=fs.readFileSync(__dirname+'/template.html','utf8');let a=s.indexOf('function cachePadding'),b=s.indexOf('const pointerSet',a);let fun=new Function(s.slice(a,b)+';return {cachePadding,cacheFits}')();
let count=0;for(let [w,h] of [[320,280],[393,510],[524,336],[900,850],[1440,900]])for(let dpr of [1,1.3,1.5,2]){
 let p=fun.cachePadding(w,h,dpr),a={x:34,y:-9},width=Math.round(w*dpr)+2*Math.round(p.x*dpr),height=Math.round(h*dpr)+2*Math.round(p.y*dpr);
 for(let x=-p.x-3;x<=p.x+3;x+=5)for(let y=-p.y-3;y<=p.y+3;y+=5){let v={x:a.x+x,y:a.y+y};if(fun.cacheFits(p,a,v)){let sx=Math.round((p.x-x)*dpr),sy=Math.round((p.y-y)*dpr);assert(sx>=0&&sy>=0&&sx+Math.round(w*dpr)<=width&&sy+Math.round(h*dpr)<=height);count++}}
}
console.log('PASS',count,'cache crop bounds')
const i=s.indexOf('function extendPublicRoad'),j=s.indexOf('function publicLabels',i);const extend=new Function(s.slice(i,j)+';return extendPublicRoad')();let roads=require('./roads.json');for(let r of roads){let a=r.points,original=JSON.stringify(a),b=extend(a);assert.equal(JSON.stringify(a),original);let at=b.findIndex(x=>x===a[0]);assert.deepEqual(b.slice(at,at+a.length),a);for(let p of b)assert(p.every(Number.isFinite));for(let e of [b[0],b.at(-1)])if(e.some(x=>x<0||x>24))assert(Math.hypot(e[0]-12,e[1]-12)>65)}
console.log('PASS',roads.length,'public traces remain exact; illustrative exterior endpoints far beyond village')
