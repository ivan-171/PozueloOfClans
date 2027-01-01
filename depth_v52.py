from pathlib import Path
p=Path('candidate-v52/template.html');s=p.read_text()
a="function tree(x,y,scale=1,art='tree'){"
b="""function depthTreeOpacity(tree,scale,subjects){let a=tree.x-tree.y,depth=tree.x+tree.y;for(let u of subjects){let d=depth-u.x-u.y;if(d>=0&&d<=5.2*scale&&Math.abs(a-(u.x-u.y))<=1.65*scale+.40)return .38}return 1}
function treeGroundShadow(x,y,scale,art){let p=project(x,y),i=sprites[art]?.complete&&sprites[art].naturalWidth?sprites[art]:sprites.tree;if(i?.complete&&i.naturalWidth)spriteShadow(i===sprites[art]?art:'tree',p,S*5.94*scale);ellipse({x:p.x+S*.16,y:p.y+S*.08},S*.6*scale,S*.27*scale,'#444a3348')}
function tree(x,y,scale=1,art='tree',shadows=true){"""
assert a in s;s=s.replace(a,b,1)
a="spriteShadow(i===sprites[art]?art:'tree',p,z);ellipse({x:p.x+S*.16,y:p.y+S*.08},S*.6*scale,S*.27*scale,'#444a3348');ctx.drawImage"
b="if(shadows)treeGroundShadow(x,y,scale,art);ctx.drawImage"
assert a in s;s=s.replace(a,b,1)
a="return}ellipse({x:p.x+S*.35,y:p.y+S*.16},S*.6*scale,S*.27*scale,'#444a3348');line"
b="return}if(shadows)treeGroundShadow(x,y,scale,art);line"
assert a in s;s=s.replace(a,b,1)
a="landscape.planted.forEach(({x,y,z})=>tree(x,y,(.85+z*.82)*biome.treeScale,treeStyle(bi,x,y,z)));ctx=original;"
b="landscape.planted.forEach(({x,y,z})=>treeGroundShadow(x,y,(.85+z*.82)*biome.treeScale,treeStyle(bi,x,y,z)));ctx=original;"
assert a in s;s=s.replace(a,b,1)
a="function building(b,isHome){"
b="""function drawDepthTree(o,subjects,bi,biome){let scale=(.85+o.z*.82)*biome.treeScale,p=project(o.x,o.y),z=S*5.94*scale;if(p.x+z*.5<0||p.x-z*.5>W||p.y+z*.3<0||p.y-z*.70>H)return;ctx.save();ctx.globalAlpha=depthTreeOpacity(o,scale,subjects);tree(o.x,o.y,scale,treeStyle(bi,o.x,o.y,o.z),false);ctx.restore()}
function building(b,isHome){"""
assert a in s;s=s.replace(a,b,1)
a="let bs=mode==='home'?s.builds:mode==='search'?enemy.builds:battle?.enemy.builds||enemy.builds;if(mode==='search'&&scoutRanges)"
b="let bs=mode==='home'?s.builds:mode==='search'?enemy.builds:battle?.enemy.builds||enemy.builds;let depthTrees=getLandscape(bs,ownTerrain,biome,bi).planted.map(t=>({...t,tree:true}));if(mode==='search'&&scoutRanges)"
assert a in s;s=s.replace(a,b,1)
a="if(mode==='home'){let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true}))];rows.sort((a,b)=>a.x+a.y-b.x-b.y).forEach(o=>o.b?building(o.b,true):o.decor?scenicProp(o):drawCitizen(o));"
b="if(mode==='home'){let rows=[...bs.map(b=>({x:b.x,y:b.y,b})),...villageResidents(bs),...scenery.map(v=>({...v,decor:true})),...depthTrees];let subjects=bs.filter(b=>b.id===sel||b.ready);rows.sort((a,b)=>a.x+a.y-b.x-b.y).forEach(o=>o.tree?drawDepthTree(o,subjects,bi,biome):o.b?building(o.b,true):o.decor?scenicProp(o):drawCitizen(o));"
assert a in s;s=s.replace(a,b,1)
a="const visualRows=[...bs.map(b=>({b,x:b.x,y:b.y})),...livingRows].sort((a,b)=>a.x+a.y-b.x-b.y||Number(!!b.b)-Number(!!a.b));\n for(let row of visualRows){if(row.b){"
b="const visualRows=[...bs.map(b=>({b,x:b.x,y:b.y})),...livingRows,...depthTrees].sort((a,b)=>a.x+a.y-b.x-b.y||Number(!!b.b)-Number(!!a.b));let targets=new Set(livingRows.map(r=>r.u.target));let treeSubjects=[...livingRows,...bs.filter(b=>b.hp>0&&targets.has(b.id))];\n for(let row of visualRows){if(row.tree){drawDepthTree(row,treeSubjects,bi,biome);continue}if(row.b){"
assert a in s;s=s.replace(a,b,1)
a="}else bs.slice().sort((a,b)=>a.x+a.y-b.x-b.y).forEach(b=>building(b,false));if(keyCursor"
b="}else [...bs.map(b=>({b,x:b.x,y:b.y})),...depthTrees].sort((a,b)=>a.x+a.y-b.x-b.y).forEach(o=>o.tree?drawDepthTree(o,bs,bi,biome):building(o.b,false));if(keyCursor"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V51.0','V52.0');p.write_text(s)
