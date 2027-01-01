from pathlib import Path
p=Path('candidate-v57/template.html');s=p.read_text()
a="let welcome=G.returnSummary(s);if(welcome.elapsed<300000"
b="""function returnVisitData(state,now=Date.now()){let prior=new Map(state.builds.map(b=>[b.id,b.lv])),oldArmy={...state.army},priorResearch=state.research?.type||null,r=G.returnSummary(state,now);return {...r,workIds:state.builds.filter(b=>b.lv>(prior.get(b.id)||0)).map(b=>b.id),troopTypes:Object.entries(state.army).filter(([k,n])=>n>(oldArmy[k]||0)).map(([k,n])=>({type:k,count:n-(oldArmy[k]||0)})),researchType:r.research?priorResearch:null}}
let welcome=returnVisitData(s);if(welcome.elapsed<300000"""
assert a in s;s=s.replace(a,b,1)
a="function drawPanel(revealInspector=false){"
b="""function returnNote(w){if(!w)return '';let work=w.workIds?.map(i=>s.builds.find(b=>b.id===i)).filter(Boolean)||[],gold=w.gold?'+'+fmt(w.gold)+' monedas':'',grain=w.grain?'+'+fmt(w.grain)+' cereal':'',res=[gold,grain].filter(Boolean).join(' · '),troops=w.troops?w.troops+' '+(w.troops===1?'tropa lista':'tropas listas'):'',research=w.research?'Investigación terminada':'',action=work.length?'returnWork':w.troops?'returnTrain':w.research?'returnResearch':'',actionText=work.length?(work.length===1?title(work[0])+' mejorado':work.length+' obras terminadas'):troops||research,extra=[work.length?troops:'',work.length||w.troops?research:''].filter(Boolean).join(' · '),inside='<strong>Desde tu última visita</strong>'+(res?'<small>'+res+'</small>':'')+(actionText?'<small class="return-link">'+actionText+(action?' ›':'')+'</small>':'')+(extra?'<small>'+extra+'</small>':'');return '<div class="return-note">'+(action?Btn(inside,action,'return-visit','aria-label="'+(work.length?'Ver obra terminada':w.troops?'Ver tropas listas':'Ver investigación terminada')+'"'):'<div>'+inside+'</div>')+Btn('×','dismissWelcome','dark','aria-label="Cerrar resumen de regreso"')+'</div>'}
function drawPanel(revealInspector=false){"""
assert a in s;s=s.replace(a,b,1)
start=s.index("(welcome?'<div class=\"return-note\"><div><strong>Desde tu última visita")
end=s.index("+'</div>':'');",start)+len("+'</div>':'')")
s=s[:start]+"returnNote(welcome)"+s[end:]
a="case 'dismissWelcome':welcome=null;break;"
b="case 'returnWork':{let id=welcome?.workIds?.[0];welcome=null;if(s.builds.some(b=>b.id===id)){sel=id;panel='buildings';moving=false;buildType=null;focusSelectedBuilding()}break}case 'returnTrain':welcome=null;panel='train';break;case 'returnResearch':welcome=null;panel='research';break;case 'dismissWelcome':welcome=null;break;"
assert a in s;s=s.replace(a,b,1)
s=s.replace("drawPanel(act==='sel')","drawPanel(act==='sel'||act==='returnWork')",1)
s=s.replace('</style></head>',"""
.return-note .return-visit{flex:1;min-width:0;text-align:left;background:transparent!important;border:0!important;box-shadow:none!important;padding:2px 3px;color:#43331d;min-height:44px}.return-note .return-link{color:#315d3b;font-weight:700;line-height:1.25}.return-note [data-act="dismissWelcome"]{min-width:44px;width:44px;font-size:20px;align-self:start}.return-note{gap:4px;padding-top:4px;padding-bottom:5px;margin-bottom:5px}
</style></head>""",1)
s=s.replace('V56.0','V57.0');p.write_text(s)
