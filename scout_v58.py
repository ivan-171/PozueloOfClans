from pathlib import Path
p=Path('candidate-v58/template.html');s=p.read_text()
a="function scoutCapacity(){"
b="""function scoutHeadline(enemy){return {title:'Fortaleza '+enemy.tier,subtitle:(enemy.matchStyle==='Fortaleza veterana'?'Veterana':enemy.matchStyle||'Rival IA')+' · '+(enemy.layout||enemy.rewardClass||'Botín normal')}}
function scoutCapacity(){"""
assert a in s;s=s.replace(a,b,1)
a="}else if(mode==='search'){let r=G.scoutReport(s,enemy);h='<div class=\"scoutbrief\"><div><h2>'+esc(enemy.name)+'</h2><small>'+esc(enemy.matchStyle==='Fortaleza veterana'?'Veterana':enemy.matchStyle||'Rival IA')+' · Fortaleza '+enemy.tier+(enemy.layout?' · '+esc(enemy.layout):' · '+esc(enemy.rewardClass||'Botín normal'))+'</small>"
b="}else if(mode==='search'){let r=G.scoutReport(s,enemy),brief=scoutHeadline(enemy);h='<div class=\"scoutbrief\"><div><h2>'+esc(brief.title)+'</h2><small>'+esc(brief.subtitle)+'</small>"
assert a in s;s=s.replace(a,b,1)
a="scoutCapacity()+'</div>'+scoutArmy()+'<div class=\"scout-guard\">"
b="scoutCapacity()+'</div><div class=\"scout-guard\">"
assert a in s;s=s.replace(a,b,1)
a="aria-pressed=\"'+scoutRanges+'\"')+'</div><div class=\"actions\">'"
b="aria-pressed=\"'+scoutRanges+'\"')+'</div>'+scoutArmy()+'<div class=\"actions\">'"
assert a in s;s=s.replace(a,b,1)
s=s.replace('</style></head>',"""
/* Avoid duplicating the map's rival name; expose defense composition before the army summary. */
.scoutbrief h2{margin-bottom:2px}.scoutbrief small{display:block;line-height:1.1}.scout-guard{margin-top:5px;margin-bottom:4px}
@media(max-width:350px){.scoutbrief small{font-size:10px}.scout-loot{padding-top:5px;padding-bottom:3px}.scout-guard{margin-top:2px;margin-bottom:2px}}
</style></head>""",1)
s=s.replace('V57.0','V58.0');p.write_text(s)
