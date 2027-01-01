const assert=require('node:assert/strict'),fs=require('fs');let s=fs.readFileSync(__dirname+'/template.html','utf8'),a=s.indexOf('function cinemaEligible('),b=s.indexOf('function updateCinemaControl(',a),f=new Function(s.slice(a,b)+';return cinemaEligible')(),n=0;
for(let mode of ['home','search','battle','defense','result','practiceResult'])for(let x=0;x<6;x++)for(let y=0;y<4;y++)for(let z=0;z<3;z++)for(let finished of [true,false]){
 let battle={reserve:{guard:x,archer:y,giant:z},finished},before=JSON.stringify(battle);assert.equal(f(mode,battle),mode==='battle'&&!finished&&x+y+z===0);assert.equal(JSON.stringify(battle),before);n++
}
assert(!f('battle',null));console.log('PASS',n,'cinema eligibility states, no game-state changes')
