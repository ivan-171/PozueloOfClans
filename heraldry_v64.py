from pathlib import Path
p=Path('candidate-v64/template.html');s=p.read_text()
a="function header(){"
b="""const CLAN_CREsts={
 'Las Eras':{field:'#9d7131',ink:'#f3dfa1',mark:'M12 19V5m0 7l-4-3m4 0l4-3m-4 9l-5-3m5 1l5-3'},
 'Valdecuervo':{field:'#40556a',ink:'#f4e3ba',mark:'M5 10l7-1 4-5 1 5 4 2-6 2-4 6-1-5-5-4Z'},
 'La Atalaya':{field:'#723b35',ink:'#fff0c7',mark:'M6 17V7h3V5h2v2h2V5h2v2h3v10H6zm4 0v-5h4v5'},
 'Llanos del Alba':{field:'#54744e',ink:'#fff1bf',mark:'M4 16h16M8 16a4 4 0 0 1 8 0M12 6v3m-7 1l2 2m12-2l-2 2'},
 'Castilviejo':{field:'#513e66',ink:'#f5e1b5',mark:'M5 18V6h4v3h6V6h4v12H5zm5 0v-5a2 2 0 0 1 4 0v5'},
 'Tierra del Olmo':{field:'#3b665f',ink:'#f1e0a9',mark:'M12 19v-7m0 2l-4-2m4 1l4-2M6 11a5 5 0 0 1 3-4 4 4 0 0 1 7 0 4 4 0 0 1 2 6H7Z'},
 'La Loma Dorada':{field:'#a35c36',ink:'#ffe8a6',mark:'M4 16q4-8 9-5t7 5M4 19h16m-7-10 3-3 3 3'},
 'Peñasol':{field:'#53616a',ink:'#f7d585',mark:'M4 17l6-8 4 4 3-2 3 6H4zM16 5v3m-4-3 1 2m6-2-1 2'}
};
function crestFor(name){let key=String(name||'').split(' · ')[0];return Object.prototype.hasOwnProperty.call(CLAN_CREsts,key)?{key,...CLAN_CREsts[key]}:null}
function crestSVG(name){let c=crestFor(name);if(!c)return '';return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 26" aria-hidden="true" focusable="false"><path d="M2 2H22V14Q21 21 12 25Q3 21 2 14Z" fill="'+c.field+'" stroke="#efdcb0" stroke-width="1.5"/><path d="'+c.mark+'" fill="none" stroke="'+c.ink+'" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'}
const crestImages={};for(let k of Object.keys(CLAN_CREsts)){let i=new Image();i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(crestSVG(k));crestImages[k]=i}
function updateClanCrest(name){let c=crestFor(name),el=$('clanCrest'),key=c?.key||'';if(el.dataset.key===key)return;el.dataset.key=key;el.hidden=!c;el.innerHTML=c?crestSVG(key):''}
function paintClanCrest(b,artName){
 if(b.type!=='hall'||!['search','battle','result'].includes(mode))return;let clan=crestFor((battle?.enemy||enemy)?.name),art=clan&&crestImages[clan.key];if(!art?.complete||!art.naturalWidth)return;
 let p=project(b.x+.48,b.y+.49,b.lv>=5?1.32:.93),size=Math.max(14,Math.min(31,S*.81));
 ctx.save();ctx.globalAlpha=.96;ctx.drawImage(art,p.x-size*.5,p.y-size*.5,size,size*26/24);ctx.restore();
}
function header(){"""
assert a in s;s=s.replace(a,b,1)
a="<div class=\"location\"><strong id=\"place\">"
b="<div class=\"location\"><span id=\"clanCrest\" class=\"clan-crest\" hidden></span><strong id=\"place\">"
assert a in s;s=s.replace(a,b,1)
a=":'Pozuelo · defensa simulada':enemy.name}"
# update after name assignment exactly
a="$('place').textContent=mode==='home'?'Pozuelo de la Orden':mode==='result'?lastResult.name:mode==='defense'||mode==='practiceResult'?'Pozuelo · defensa simulada':enemy.name}"
b=a[:-1]+";updateClanCrest(['search','battle','result'].includes(mode)?$('place').textContent:'')}"
assert a in s;s=s.replace(a,b,1)
a="<span>⚑ '+q.tier+'</span></button>"
b="<span class=\"atlas-clan\">'+(crestSVG(q.name)||'⚑')+' '+q.tier+'</span></button>"
assert a in s;s=s.replace(a,b,1)
a="if(isHome&&b.ready){if(!drawWorksite"
b="if(!isHome)paintClanCrest(b,artName);\nif(isHome&&b.ready){if(!drawWorksite"
assert a in s;s=s.replace(a,b,1)
s=s.replace('</style></head>',"""
.clan-crest{float:left;width:28px;height:31px;margin:0 7px 0 0;filter:drop-shadow(0 1px 1px #2228)}
.clan-crest[hidden]{display:none}.clan-crest svg{display:block;width:100%;height:100%}
.atlas-pin{grid-template-rows:minmax(0,1fr) 13px}.atlas-pin img{height:100%;max-height:38px;min-height:0}.atlas-clan{display:flex;align-items:center;justify-content:center;gap:3px;height:13px;box-sizing:border-box;border:0!important;line-height:1}
.atlas-clan svg{width:11px;height:12px;flex-shrink:0}
@media(max-width:350px){.clan-crest{width:24px;height:27px;margin-right:5px}}
</style></head>""",1)
s=s.replace('V63.0','V64.0');p.write_text(s)
