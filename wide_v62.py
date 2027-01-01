from pathlib import Path
p=Path('candidate-v62/template.html');s=p.read_text()
a='<div class="tipmap" id="maptip">'
b='<button id="villageToggle" class="village-toggle" hidden aria-label="Vista amplia de la aldea" aria-pressed="false" title="Vista amplia de la aldea">⛶</button><div class="tipmap" id="maptip">'
assert a in s;s=s.replace(a,b,1)
a='let cinemaWatch=false;'
b='''let cinemaWatch=false,villageWide=false;
function villageEligible(mode,panel,moving,buildType,welcome,portrait){return mode==='home'&&['buildings','train','history'].includes(panel)&&!moving&&!buildType&&!welcome&&portrait}
function updateVillageControl(){
 let portrait=matchMedia('(max-width:599px) and (orientation:portrait)').matches,eligible=villageEligible(mode,panel,moving,buildType,welcome,portrait),button=$('villageToggle');
 if(!eligible)villageWide=false;
 document.body.classList.toggle('village-eligible',eligible);document.body.classList.toggle('village-wide',villageWide);
 button.hidden=!eligible;button.textContent=villageWide?'⤢':'⛶';button.setAttribute('aria-pressed',String(villageWide));button.setAttribute('aria-label',villageWide?'Restaurar panel de la aldea':'Vista amplia de la aldea');button.title=button.getAttribute('aria-label');
}
'''
assert a in s;s=s.replace(a,b,1)
s=s.replace('updateCinemaControl();updateFollowControl();if(mode', 'updateCinemaControl();updateVillageControl();updateFollowControl();if(mode',1)
a="$('drawerToggle').onclick=()=>"
b="""$('villageToggle').onclick=()=>{villageWide=!villageWide;document.body.classList.remove('drawer-open');updateCinemaControl();updateVillageControl()};
window.addEventListener('resize',()=>updateVillageControl());
$('drawerToggle').onclick=()=>"""
assert a in s;s=s.replace(a,b,1)
s=s.replace("if(armyAction()==='train'){panel='train';","if(armyAction()==='train'){villageWide=false;panel='train';",1)
s=s.replace("if(!b||!canAct())return;lastFlash='';clickFx();","if(!b||!canAct())return;villageWide=false;lastFlash='';clickFx();",1)
s=s.replace("if(hit){if(sel!==hit.id)","if(hit){villageWide=false;if(sel!==hit.id)",1)
s=s.replace("if(e.key==='Escape'){moving=false;buildType=null;","if(e.key==='Escape'){villageWide=false;moving=false;buildType=null;",1)
s=s.replace('</style></head>',"""
/* V62: optional clean village view; menu and attack remain accessible. */
.village-toggle{position:absolute;top:8px;right:6px;min-width:44px;min-height:44px;width:44px;height:44px;padding:0;display:grid;place-items:center;z-index:3;font-size:19px;color:#ead6a4;background:#343328e8;border:1px solid #b99a61;border-radius:4px;box-shadow:0 2px 0 #29251d}
.village-toggle[hidden]{display:none}
.village-toggle[aria-pressed=true]{background:#e2bf75;color:#3f3523}
.village-eligible .location{max-width:calc(100% - 65px)}
@media(max-width:599px) and (orientation:portrait){
 body.village-wide .dock{flex-basis:78px}
 body.village-wide .panel-scroll{display:none}
 body.village-wide #drawerToggle{display:none}
 body.village-wide #maptip{display:none}
}
</style></head>""",1)
s=s.replace('<button id="villageToggle" class="village-toggle"','<a class="village-credit" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap contributors</a><button id="villageToggle" class="village-toggle"',1)
s=s.replace('.village-toggle[hidden]{display:none}','.village-toggle[hidden]{display:none}.village-credit{display:none}body.village-wide .village-credit{display:block;position:absolute;bottom:1px;left:8px;font-size:10px;line-height:11px;color:#fff4d7;background:#373226b8;padding:1px 3px;text-decoration:underline;z-index:2}body.village-wide .raid-command{bottom:16px}',1)
s=s.replace('V61.0','V62.0');p.write_text(s)
