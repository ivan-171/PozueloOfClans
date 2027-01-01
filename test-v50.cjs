const assert=require('node:assert/strict'),fs=require('fs'),G=require('./engine.js');let s=fs.readFileSync(__dirname+'/template.html','utf8'),a=s.indexOf('function cameraSubjects'),b=s.indexOf('function trackFight',a),{cameraGoal, cameraSubjects}=new Function(s.slice(a,b)+';return {cameraGoal,cameraSubjects}')();
let count=0,tight=0,zoomed=0;
for(let seed=0;seed<3000;seed++){
 let rng=G.rng(seed+7),center={x:7+rng()*10,y:7+rng()*10},cluster=seed%2===0;
 let units=Array.from({length:1+seed%34},(_,i)=>({id:i,x:cluster?center.x+(rng()-.5)*3:1+rng()*22,y:cluster?center.y+(rng()-.5)*3:1+rng()*22,hp:i%5?10:0,target:i+100}));
 let builds=units.map((u,i)=>({id:i+100,x:u.x+(rng()-.5)*3,y:u.y+(rng()-.5)*3,hp:i%3?30:0}));
 let state=JSON.stringify([units,builds]),q=cameraSubjects(units,builds);assert.equal(JSON.stringify([units,builds]),state);
 for(let [w,h] of [[320,348],[393,600],[524,340],[900,850]]){
 let p=cameraGoal(units,w,h,builds);if(!q.length){assert.equal(p,null);continue}
 assert(p.zoom>=.8&&p.zoom<=2.6);if(cluster){tight++;if(p.zoom>=2.34)zoomed++}
 let scale=Math.min(w/49,h/27)*p.zoom,x=q.map(u=>(u.x-u.y)*scale+p.x),y=q.map(u=>(u.x+u.y-24)*.49*scale+p.y);
 assert(Math.abs(Math.max(...x)+Math.min(...x))<1e-8);assert(Math.abs(Math.max(...y)+Math.min(...y))<1e-8);
 assert(Math.max(...x)-Math.min(...x)<=w+1e-6);assert(Math.max(...y)-Math.min(...y)<=h+1e-6);
 count++;
 }}
console.log('PASS',count,'camera frames including current attack targets;',zoomed+'/'+tight,'tight-cluster close-ups ≥2.34x');
