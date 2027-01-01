from pathlib import Path
p=Path('candidate-v65/template.html');s=p.read_text()
a="function render(){"
b="function deploymentGuide(mode,b){return mode==='battle'&&!!b&&!b.finished&&Object.values(b.reserve||{}).some(n=>n>0)}\n"+a
assert a in s;s=s.replace(a,b,1)
a="biome=BIOMES[bi];let key=[W,H,dpr,S,bi,"
b="biome=BIOMES[bi],showDeployment=deploymentGuide(mode,battle);let key=[W,H,dpr,S,bi,showDeployment,"
assert a in s;s=s.replace(a,b,1)
s=s.replace("moving||buildType||mode==='battle'?'#6b754a':null,moving||buildType?1.5:0","moving||buildType||showDeployment?'#6b754a':null,moving||buildType?1.5:0",1)
s=s.replace("(moving||buildType||mode==='battle')&&(x+y)%2===0","(moving||buildType||showDeployment)&&(x+y)%2===0",1)
s=s.replace("if(mode==='battle')for(let [a,b]of [[[1,1],[23,1]]","if(showDeployment)for(let [a,b]of [[[1,1],[23,1]]",1)
s=s.replace('V64.0','V65.0')
p.write_text(s)
