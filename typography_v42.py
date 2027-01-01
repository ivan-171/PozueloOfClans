from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
import base64,io
root=Path('/usr/share/fonts/truetype/artifacts')
out=Path('candidate-v42')
fonts=[
 ('lato/Lato_400Regular.ttf','Campos Ledger','Regular',400),
 ('lato/Lato_700Bold.ttf','Campos Ledger','Bold',700),
 ('lora/Lora_700Bold.ttf','Campos Chronicle','Bold',700),
]
faces=[]
for path,family,style,weight in fonts:
 font=TTFont(root/path);opts=subset.Options();opts.name_IDs=['*'];opts.name_legacy=True;opts.name_languages=['*'];opts.layout_features=['*'];opts.recalc_bounds=True;opts.flavor='woff2'
 sub=subset.Subsetter(options=opts);sub.populate(unicodes=range(0x20,0x250));sub.subset(font)
 # OFL reserved names: distinguish the modified/subset assets by changing all family/full/PS names.
 for n in font['name'].names:
  values={1:family,2:style,3:family+' '+style+' 2027',4:family+' '+style,6:family.replace(' ','')+'-'+style,16:family,17:style,21:family,22:style}
  if n.nameID in values:n.string=values[n.nameID].encode(n.getEncoding(),errors='replace')
 font.flavor='woff2';buf=io.BytesIO();font.save(buf);data=base64.b64encode(buf.getvalue()).decode()
 faces.append('@font-face{font-family:"'+family+'";font-weight:'+str(weight)+';font-style:normal;font-display:swap;src:url(data:font/woff2;base64,'+data+') format("woff2")}')
s=(out/'template.html').read_text()
# Offline typography and hierarchy, preserving functional layout.
s=s.replace('</style></head>', '\n'+'\n'.join(faces)+'''
/* V42: a purpose-designed in-game ledger type system. Original art, restrained panel texture and one tactile primary action. */
html,body{font-family:"Campos Ledger",system-ui,sans-serif}
.mark,.wordmark strong,.panel-scroll h2,.location strong,.atlas-title strong,.goal-section-title{font-family:"Campos Chronicle",Georgia,serif}
.mark small,.resources,.home-actions button,.panel-scroll,.panel-scroll button,.panel-scroll small,.econstrip,.action-price,.raid-command,.tipmap,.map-feedback,.atlas-title small,.atlas-pin span,.atlas-map-nav span{font-family:"Campos Ledger",system-ui,sans-serif}
.wordmark strong{font-weight:700;letter-spacing:-.25px}.mark small,.wordmark small{letter-spacing:.55px}
.dock{background-color:#e8d8b5;background-image:repeating-linear-gradient(0deg,#c1a47c0a 0,#c1a47c0a 1px,transparent 1px,transparent 5px)}
.gamebar{background-color:#e6d2a7;background-image:linear-gradient(180deg,#f3e3be80,#d4bd9270)}
.home-actions button[aria-pressed=true]{background:#f2deb4!important}
.home-actions button{font-weight:700!important}
.panel-scroll h2{line-height:1.18;font-size:clamp(16px,2.1vw,21px)}
.panel-scroll button.primary,.panel-scroll .actions button.primary{font-weight:700;box-shadow:inset 0 1px 0 #f6cc9750,0 2px 0 #5c3a25}
.panel-scroll .list button strong{font-weight:700}
.resources{font-variant-numeric:tabular-nums}
@media(max-width:350px){.wordmark strong{letter-spacing:-.45px}.mark small,.wordmark small{letter-spacing:.15px}.panel-scroll h2{font-size:15px}.home-actions button{font-size:11px!important}.resources{font-size:11px}}
</style></head>''',1)
s=s.replace('V41.0','V42.0')
s=s.replace("document.body.classList.toggle('goals-focus',mode==='home'&&panel==='goals');","document.body.classList.toggle('goals-focus',mode==='home'&&panel==='goals');document.body.classList.toggle('construct-focus',mode==='home'&&panel==='construct'&&!buildType);",1)
s=s.replace("+'s · Nv. '+G.troopLevel(s,k)+'</small>','hire:", "+'s<br><span class=\"troop-level\">Nv. '+G.troopLevel(s,k)+'</span></small>','hire:",1)
s=s.replace("Elige un edificio y toca un terreno libre. Los sitios son una versión ficticia del pueblo.","Elige un edificio y toca una parcela libre.")
s=s.replace("</style></head>", '/* Final hierarchy overrides the old version-specific selectors, preserving accessible 44px targets. */\n.home-actions button,.panel-scroll .list button,.panel-scroll .list button strong,.panel-scroll .list button small,.panel-scroll .actions button,.wordmark small,.resource,.goal-badge,.result-numbers,.battlehud,.return-note small,.raid-copy{font-family:"Campos Ledger",system-ui,sans-serif!important}\n.panel-scroll .training-list button small{line-height:1.04;font-size:10px}\n.panel-scroll .training-list button .troop-level{white-space:nowrap;display:inline-block}\n@media(max-width:599px) and (orientation:portrait){\n.construct-focus .dock{flex-basis:min(53dvh,450px)}\n.construct-focus #drawerToggle{display:none}\n}\n' + '</style></head>',1)
s=s.replace('if(panel===\'construct\')h+=\'<h2>Construir</h2><div class="sub">Elige un edificio y toca una parcela libre.</div><div class="list">\'+Object.entries(G.DEF).filter(([k])=>![\'hall\',\'chapel\',\'tavern\'].includes(k)).map(([k,d])=>Btn(iconArt(k)+\'<strong>\'+d.name+\'</strong><small>\'+d.cost+\' monedas\'+(k===\'forge\'?\' · Ayto. 2\':\'\')+\'</small>\',\'build:\'+k,buildType===k?\'selected\':\'dark\')).join(\'\')+\'</div>\';','if(panel===\'construct\'){if(buildType){let d=G.DEF[buildType];h+=\'<div class="build-choice"><div class="choice-art">\'+iconArt(buildType)+\'</div><div><h2>\'+d.name+\'</h2><small>\'+d.cost+\' monedas · Toca una parcela libre</small></div>\'+Btn(\'Cancelar\',\'construct\',\'dark\',\'aria-label="Cancelar construcción"\')+\'</div>\'}else h+=\'<h2>Construir</h2><div class="sub">Elige un edificio y toca una parcela libre.</div><div class="list construct-list">\'+Object.entries(G.DEF).filter(([k])=>![\'hall\',\'chapel\',\'tavern\'].includes(k)).map(([k,d])=>Btn(iconArt(k)+\'<strong>\'+d.name+\'</strong><small>\'+d.cost+\' monedas\'+(k===\'forge\'?\' · Ayto. 2\':\'\')+\'</small>\',\'build:\'+k,\'dark\')).join(\'\')+\'</div>\'}',1)
s=s.replace('</style></head>','.panel-scroll .construct-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;overflow:visible;margin:5px 0 8px;scroll-snap-type:none}\n.panel-scroll .construct-list button{display:grid;grid-template-columns:43px minmax(0,1fr);grid-template-rows:auto auto;align-content:center;min-width:0;width:100%;min-height:58px;gap:2px 6px;padding:4px 3px;text-align:left;overflow:hidden}\n.panel-scroll .construct-list button .unit-art{width:41px;height:41px;grid-row:1/3;align-self:center}\n.panel-scroll .construct-list button strong{grid-column:2;grid-row:1;font-size:12px;line-height:1.04}\n.panel-scroll .construct-list button small{grid-column:2;grid-row:2;font-size:10px;line-height:1.04}\n.build-choice{display:grid;grid-template-columns:50px minmax(0,1fr) auto;align-items:center;gap:7px;padding:5px 0}\n.build-choice .choice-art{width:50px;height:50px;overflow:hidden}.build-choice .unit-art{width:100%;height:100%;object-fit:contain}\n.build-choice h2{margin-bottom:3px}.build-choice small{display:block;color:#65553c;font-size:11px;line-height:1.25}\n.build-choice button{min-width:72px;min-height:44px;padding:5px 8px}\n'+'</style></head>',1)
s=s.replace('</style></head>',"/* Landscape's legacy horizontal list rule must not affect dedicated layouts. */\n.panel-scroll .list.training-list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));overflow:visible}\n.panel-scroll .list.construct-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));overflow:visible}\n.panel-scroll .list.training-list button,.panel-scroll .list.construct-list button{min-width:0;width:100%}\n"+'</style></head>',1)
(out/'template.html').write_text(s)
(out/'OFL-Campos-Ledger.txt').write_text((root/'lato/OFL.txt').read_text()+'\nModified Latin subset adapted for this project: Campos Ledger.\n')
(out/'OFL-Campos-Chronicle.txt').write_text((root/'lora/OFL.txt').read_text()+'\nModified Latin subset adapted for this project: Campos Chronicle.\n')
