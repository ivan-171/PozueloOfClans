from pathlib import Path
p=Path('candidate-v51/template.html');s=p.read_text()
a="function drawPanel(revealInspector=false){"
b="""let cinemaWatch=false;
function cinemaEligible(mode,b){return mode==='battle'&&!!b&&!b.finished&&Object.values(b.reserve||{}).every(n=>!n)}
function updateCinemaControl(){let eligible=cinemaEligible(mode,battle),button=$('drawerToggle');if(!eligible)cinemaWatch=false;document.body.classList.toggle('cinema-watch',cinemaWatch);document.body.classList.toggle('cinema-eligible',eligible);if(eligible){document.body.classList.remove('drawer-open');button.textContent=cinemaWatch?'⤢':'⛶';button.setAttribute('aria-label',cinemaWatch?'Restaurar controles':'Vista amplia del combate');button.title=button.getAttribute('aria-label');button.setAttribute('aria-pressed',String(cinemaWatch))}else{let on=document.body.classList.contains('drawer-open');button.textContent=on?'⌄':'⌃';button.setAttribute('aria-label',on?'Reducir panel':'Ampliar panel');button.title=button.getAttribute('aria-label');button.removeAttribute('aria-pressed')}}
function drawPanel(revealInspector=false){"""
assert a in s;s=s.replace(a,b,1)
a="document.body.classList.toggle('battle-watch',mode==='battle'&&battle&&reserveInfo(battle,troop).total===0);updateFollowControl();"
b="document.body.classList.toggle('battle-watch',mode==='battle'&&battle&&reserveInfo(battle,troop).total===0);updateCinemaControl();updateFollowControl();"
assert a in s;s=s.replace(a,b,1)
a="$('drawerToggle').onclick=()=>{let on=document.body.classList.toggle('drawer-open');$('drawerToggle').textContent=on?'⌄':'⌃';$('drawerToggle').setAttribute('aria-label',on?'Reducir panel':'Ampliar panel')};"
b="$('drawerToggle').onclick=()=>{if(cinemaEligible(mode,battle)){cinemaWatch=!cinemaWatch;updateCinemaControl();return}document.body.classList.toggle('drawer-open');updateCinemaControl()};"
assert a in s;s=s.replace(a,b,1)
s=s.replace('</style></head>',"""
/* V51: a clean optional observation view; the retreat action and map credits remain accessible. */
body.battle-watch #maptip,body.cinema-watch #maptip{display:none}
body.cinema-watch .watch-action{border-top:0;padding:0;gap:4px}
body.cinema-watch .watch-action strong{display:none}
body.cinema-watch .watch-action button{min-width:110px}
body.cinema-watch .watch-action small#aliveInfo{margin:0;font-size:11px}
body.cinema-watch .gamebar .battlehud{min-height:34px;padding:4px 5px}
body.cinema-watch .gamebar .watch-roster{margin:0 0 4px}
body.cinema-watch .panel-scroll{padding:1px 0 4px}
body.cinema-watch .watch-action+ .notice:empty{display:none}
body.cinema-watch .attribution{font-size:9px;margin:2px 0 0}
body.cinema-eligible #drawerToggle{display:inline-grid;place-items:center}
@media(max-width:599px) and (orientation:portrait){body.cinema-watch.battle-watch .dock{flex-basis:135px}}
@media(orientation:landscape) and (max-height:560px) and (min-width:600px){body.cinema-watch main{grid-template-columns:minmax(0,1fr) min(230px,30vw)}body.cinema-watch .watch-roster{gap:2px}.cinema-watch .watch-unit{gap:2px;font-size:10px}.cinema-watch .watch-portrait{width:24px;height:24px;flex-basis:24px}.cinema-watch .watch-action{flex-wrap:wrap}.cinema-watch .watch-action button{width:100%}}
</style></head>""",1)
s=s.replace('V50.0','V51.0');p.write_text(s)
