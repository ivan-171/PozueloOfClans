from pathlib import Path
p=Path('candidate-v46/template.html');s=p.read_text()
a="function raidPreparing(b){"
b="""function watchRoster(b){return Object.keys(G.TROOP).map(k=>({type:k,total:(b.units||[]).filter(u=>u.type===k).length,alive:(b.units||[]).filter(u=>u.type===k&&u.hp>0).length}))}
"""+a
assert a in s;s=s.replace(a,b,1)
a="document.body.classList.toggle('construct-focus',mode==='home'&&panel==='construct'&&!buildType);"
b=a+"document.body.classList.toggle('battle-watch',mode==='battle'&&battle&&reserveInfo(battle,troop).total===0);"
assert a in s;s=s.replace(a,b,1)
a=s.index("else if(mode==='battle'){let reserve=reserveInfo");b=s.index("\n else if(mode==='defense')",a)
new="""else if(mode==='battle'){let reserve=reserveInfo(battle,troop),watch=!reserve.total,clock='<div class="battlehud"><span id="combatTime">'+Math.floor(Math.ceil(120-battle.time)/60)+':'+String(Math.ceil(120-battle.time)%60).padStart(2,'0')+'</span><span id="combatPct">'+battle.pct+'%</span><span class="stars" id="combatStars">'+'★'.repeat(battle.stars)+'☆'.repeat(3-battle.stars)+'</span></div>';if(watch){h=clock+'<div class="watch-roster" aria-label="Tropas en combate">'+watchRoster(battle).map(q=>'<div class="watch-unit"><span class="watch-portrait">'+iconArt(q.type,'watch-img')+'</span><span>'+G.TROOP[q.type].name+' <b id="watch_'+q.type+'">'+q.alive+'/'+q.total+'</b></span></div>').join('')+'</div><div class="watch-action"><div><strong>Combate automático</strong><small id="aliveInfo">En pie: '+battle.units.filter(u=>u.hp>0).length+' / '+battle.units.length+'</small></div>'+Btn('Retirarse','end','dark')+'</div>'}else h=clock+'<div class="list battle-list">'+Object.entries(G.TROOP).map(([k,d])=>Btn((ART[k]?'<img class="troopicon" alt="" src="'+ART[k]+'">':'')+'<strong>'+d.name+' × <span id="reserve_'+k+'">'+battle.reserve[k]+'</span></strong><small>'+(k==='giant'?'Prioriza defensas':k==='archer'?'Ataque a distancia':'Cuerpo a cuerpo')+'<br><span class="troop-level">Nv. '+(battle.tech?.[k]||1)+'</span></small>','troop:'+k,k===troop?'selected':'dark',battle.reserve[k]>0?'':'disabled')).join('')+'</div><div class="actions">'+Btn(raidPreparing(battle)?'Cancelar ataque':'Retirarse','end','dark')+Btn('Desplegar grupo','deployAll','primary')+'</div><div class="sub">'+(raidPreparing(battle)?'El reloj empieza al desplegar. Elige una tropa y toca el borde, o despliega el grupo.':'Elige tropa y toca el borde. El fortachón busca defensas; la arquera ataca a distancia.')+' <span id="aliveInfo"></span></div>'}
"""
s=s[:a]+new+s[b:]
a="if($('aliveInfo'))$('aliveInfo').textContent=(mode==='defense'?'Atacantes en pie: ':'En pie: ')+battle.units.filter(u=>u.hp>0).length+' / '+battle.units.length;"
b=a+"if(mode==='battle'&&$('watch_guard'))for(let q of watchRoster(battle))writeText($('watch_'+q.type),q.alive+'/'+q.total);"
assert a in s;s=s.replace(a,b,1)
s=s.replace('</style></head>',"""
/* V46: let the battleground breathe once the last reserve has been deployed. */
.watch-roster{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;margin:6px 0}
.watch-unit{min-width:0;display:flex;align-items:center;justify-content:center;gap:3px;color:#403329;font-size:11px;line-height:1.04}
.watch-portrait{width:29px;height:29px;overflow:hidden;flex:0 0 29px}.watch-unit img{width:100%;height:100%;object-fit:contain}.watch-unit b{display:block;color:#2d5961;font-variant-numeric:tabular-nums}
.watch-action{display:flex;align-items:center;justify-content:space-between;gap:5px;border-top:1px solid #bca47d;padding:5px 0}
.watch-action strong{font:700 12px "Campos Ledger",system-ui;color:#473a2b}.watch-action small#aliveInfo{font-size:11px;color:#315d3b;margin-top:3px}
.watch-action button{min-width:110px;min-height:44px}
.battle-watch .battlehud{margin-bottom:3px}
.battle-list .troop-level{white-space:nowrap;display:inline-block}
@media(max-width:599px) and (orientation:portrait){body.battle-watch:not(.drawer-open) .dock{flex-basis:clamp(146px,22dvh,184px)}body.battle-watch .panel-scroll{padding:4px 0 5px}}
</style></head>""",1)
s=s.replace('V45.0','V46.0')
p.write_text(s)
