from pathlib import Path
p=Path('candidate-v67/template.html');s=p.read_text()
a='function residentPosition('
b="function residenceTarget(builds){let homes=builds.filter(b=>b.type==='house').length,level=builds.find(b=>b.type==='hall')?.lv||1;return Math.max(9,Math.min(17,9+Math.max(0,homes-3)+Math.floor(Math.max(0,level-1)/2)))}\n"+a
assert a in s;s=s.replace(a,b,1)
a="const roles=[['house','farm'],['house','tavern'],['house','chapel'],['house','well'],['farm','store'],['barracks','hall'],['house','hall'],['house','tavern'],['store','farm']];"
b="const roles=[['house','farm'],['house','tavern'],['house','chapel'],['house','well'],['farm','store'],['barracks','hall'],['house','hall'],['house','tavern'],['store','farm'],['house','store'],['house','forge'],['house','well'],['house','chapel'],['farm','store'],['house','tavern'],['house','hall'],['house','farm']].slice(0,residenceTarget(builds));"
assert a in s;s=s.replace(a,b,1)
a="let best=candidates[0];if(!best)continue;"
b="let best=candidates[0];if(!best||(n>=9&&usedPairs.has(best.pair)))continue;"
assert a in s;s=s.replace(a,b,1)
s=s.replace("type:n===8?'cart':n%2?'villager2':'villager',phase:n*.137,speed:n===8?.42", "type:n===8||n===13?'cart':n%2?'villager2':'villager',phase:n*.137,speed:n===8||n===13?.42",1)
a="function villageResidents(bs){let key=bs.map(b=>b.id+':'+b.type+':'+b.x+':'+b.y).join('|');"
b="function villageResidents(bs){let key=residenceTarget(bs)+':'+bs.map(b=>b.id+':'+b.type+':'+b.x+':'+b.y).join('|');"
assert a in s;s=s.replace(a,b,1)
s=s.replace('V66.0','V67.0');p.write_text(s)
