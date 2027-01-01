from pathlib import Path
p=Path('candidate-v70/template.html');s=p.read_text()
a="function readyArmy(){return readiness(s).total}"
b="""function scoutReadiness(q){let n=q.total,queued=q.queued;return {label:queued?'Atacar · '+n:'Atacar',aria:queued?'Atacar con '+n+' '+(n===1?'tropa lista':'tropas listas')+'; '+queued+' en entrenamiento':'Atacar',note:n+'/'+(n+queued)+' listas · '+queued+' en cola',show:queued>0}}
function readyArmy(){return readiness(s).total}"""
assert a in s;s=s.replace(a,b,1)
a="function scoutArmy(){let q=readiness(s);return"
b="function scoutArmy(){let q=readiness(s),state=scoutReadiness(q);return"
assert a in s;s=s.replace(a,b,1)
a="(q.queued?'':'hidden')+'>'+q.queued+' en entrenamiento</small>"
b="(state.show?'':'hidden')+'>'+state.note+'</small>"
assert a in s;s=s.replace(a,b,1)
a="let n=$('scoutQueue');if(n){writeText(n,q.queued+' en entrenamiento');if(n.hidden!==!q.queued)n.hidden=!q.queued}}"
b="let state=scoutReadiness(q),n=$('scoutQueue');if(n){writeText(n,state.note);if(n.hidden===state.show)n.hidden=!state.show}let act=$('scoutAttack');if(act){writeText(act,state.label);if(act.getAttribute('aria-label')!==state.aria)act.setAttribute('aria-label',state.aria)}}"
assert a in s;s=s.replace(a,b,1)
a="Btn('Atacar','attack','danger')"
b="Btn(scoutReadiness(readiness(s)).label,'attack','danger','id=\"scoutAttack\" aria-label=\"'+scoutReadiness(readiness(s)).aria+'\"')"
assert a in s;s=s.replace(a,b,1)
a="function upgradeEffect(b){"
b="""function upgradeControl(info,b,format){
 if(!info||!b)return {disabled:true,aria:'Mejorar. No disponible'};
 let reason=info.reason||'',label=b.ready?'En obras':info.max?'Mejorar. Nivel máximo':'Mejorar por '+format(info.cost)+' monedas';
 if(reason&&!b.ready&&!info.max)label+=' · '+(reason==='Mejora Ayuntamiento'?'Mejora antes el Ayuntamiento':reason);
 return {disabled:!!reason,aria:label};
}
function syncUpgradeButton(){
 let btn=$('upgradeAction');if(!btn)return;let b=s.builds.find(x=>x.id===sel)||s.builds[0],state=upgradeControl(G.upgradeInfo(s,b.id),b,fmt);
 if(btn.disabled!==state.disabled)btn.disabled=state.disabled;
 if(btn.getAttribute('aria-label')!==state.aria)btn.setAttribute('aria-label',state.aria);
}
"""+a
assert a in s;s=s.replace(a,b,1)
a="function header(){updateGoalBadge();updateScoutArmy();"
b="function header(){updateGoalBadge();updateScoutArmy();syncUpgradeButton();"
assert a in s;s=s.replace(a,b,1)
a="""'aria-label="'+(b.ready?'En obras':b.lv>=6?'Mejorar. Nivel máximo':'Mejorar por '+fmt(G.upgradeCost(b))+' monedas')+'" '+((b.ready||b.lv>=6)?'disabled':'')"""
b="""'id="upgradeAction" aria-label="'+esc(upgradeControl(G.upgradeInfo(s,b.id),b,fmt).aria)+'" '+(upgradeControl(G.upgradeInfo(s,b.id),b,fmt).disabled?'disabled':'')"""
assert a in s;s=s.replace(a,b,1)
s=s.replace('V69.0','V70.0');p.write_text(s)
