from pathlib import Path
p=Path('candidate-v45/template.html');s=p.read_text()
a="function reserveInfo(b,selected){"
b="""function raidPreparing(b){return !!b&&!b.finished&&!b.settled&&!Object.values(b.spent||{}).some(v=>v>0)&&!(b.units||[]).length}
function undeployedScout(b){return raidPreparing(b)?JSON.parse(JSON.stringify(b.enemy)):null}
"""+a
assert a in s;s=s.replace(a,b,1)
a=":'Combate · '+Math.max(0,Math.ceil(120-battle.time))+' s';"
b=":raidPreparing(battle)?'Preparar despliegue · tiempo en pausa':'Combate · '+Math.max(0,Math.ceil(120-battle.time))+' s';"
assert a in s;s=s.replace(a,b,1)
a="Btn('Retirarse','end','danger')+Btn(reserve.total?'Desplegar grupo':'Grupo desplegado','deployAll','dark',reserve.total?'':'disabled')"
b="Btn(raidPreparing(battle)?'Cancelar ataque':'Retirarse','end','dark')+Btn(reserve.total?'Desplegar grupo':'Grupo desplegado','deployAll',reserve.total?'primary':'dark',reserve.total?'':'disabled')"
assert a in s;s=s.replace(a,b,1)
a="reserve.total?'Elige tropa y toca el borde. El fortachón busca defensas; la arquera ataca a distancia.':'Tus tropas combaten automáticamente. Puedes retirarte y conservar el botín conseguido.'"
b="reserve.total?(raidPreparing(battle)?'El reloj empieza al desplegar. Elige una tropa y toca el borde, o despliega el grupo.':'Elige tropa y toca el borde. El fortachón busca defensas; la arquera ataca a distancia.'):'Tus tropas combaten automáticamente. Puedes retirarte y conservar el botín conseguido.'"
assert a in s;s=s.replace(a,b,1)
a="reserveInfo(battle,troop).total?'Despliega tropas desde el borde.':'Ejército desplegado · combate automático'"
b="raidPreparing(battle)?'Despliega el grupo o elige tropa. Reloj en pausa.':reserveInfo(battle,troop).total?'Despliega tropas desde el borde.':'Ejército desplegado · combate automático'"
assert a in s;s=s.replace(a,b,1)
a="case 'end':if(confirm('¿Terminar la incursión y recoger el botín conseguido?'))finish();return;"
b="case 'end':{let keep=undeployedScout(battle);if(keep){s.scouting=keep;enemy=keep;mode='search';battle=null;msg='Ataque cancelado sin coste';resetCamera();save();drawPanel();return}if(confirm('¿Terminar la incursión y recoger el botín conseguido?'))finish();return;}"
assert a in s;s=s.replace(a,b,1)
a="for(let k=0;k<(mode==='defense'&&replayReport?replaySpeed:1)&&!battle.finished;k++)G.step(battle,.25);"
b="if(!(mode==='battle'&&raidPreparing(battle)))for(let k=0;k<(mode==='defense'&&replayReport?replaySpeed:1)&&!battle.finished;k++)G.step(battle,.25);"
assert a in s;s=s.replace(a,b,1)
a=s.index("if(panel==='train'){let refill=G.refillPlan(s);")
b=s.index("\n if(panel==='research')",a)
old=s[a:b]
new="""if(panel==='train'){let refill=G.refillPlan(s),priority=!!s.lastArmy&&refill.types.length>0,units='<div class="list training-list">'+Object.entries(G.TROOP).map(([k,d])=>Btn(iconArt(k)+'<strong>'+d.name+' × '+s.army[k]+'</strong><small>'+d.cost+' cereal · '+d.sec+'s<br><span class="troop-level">Nv. '+G.troopLevel(s,k)+'</span></small>','hire:'+k,'')).join('')+'</div>',queue='<div class="sub" id="queue">'+queueText()+'</div>',repeat='<div class="refill'+(priority?' refill-priority':'')+'">'+Btn('Reponer formación · '+refill.types.length+' · '+refill.cost+' ✦','refill','primary',!refill.types.length?'disabled':'')+'<small>'+(s.lastArmy?'Repón las tropas de la última incursión.':'Completa una formación inicial de 5 mozos, 3 arqueras y 1 fortachón.')+' '+(refill.types.length?'Tiempo adicional: '+duration(refill.sec):'Formación completa o en cola.')+'</small></div>';h+='<h2>Cuartel · '+G.armyCount(s)+' / '+G.slots(s)+'</h2><div class="sub">'+(priority?'Prepara tu próxima incursión.':'Compra tropas o repón tu formación anterior.')+'</div>'+(priority?repeat+queue+units:units+queue+repeat)+Btn('Fragua · investigar tropas','research','dark');}"""
s=s[:a]+new+s[b:]
s=s.replace('</style></head>',"""
.refill-priority{display:grid;grid-template-columns:1fr;gap:3px;margin:6px 0}
.refill-priority button{width:100%;min-height:44px}
.refill-priority small{font-size:11px;line-height:1.2}
</style></head>""",1)
s=s.replace('V44.0','V45.0')
p.write_text(s)
