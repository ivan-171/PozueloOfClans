from pathlib import Path
p=Path('candidate-v66/template.html');s=p.read_text()
a="function resultNumbers(r){"
b="""let revealedResult=null;
function resultStars(r){let n=Math.max(0,Math.min(3,Math.floor(Number(r.stars)||0)));return Array.from({length:3},(_,i)=>'<span class="result-star'+(i<n?' earned':' vacant')+'" aria-hidden="true" style="--star-delay:'+(i*95)+'ms">'+(i<n?'★':'☆')+'</span>').join('')}
function resultReveal(r,previous){return {win:!!r.won,conquered:!!r.conquered,animate:!!r.won&&r!==previous}}
"""+a
assert a in s;s=s.replace(a,b,1)
a="else{let r=lastResult,q=resultTotals(r),ready=readyArmy(),next=resultNext(ready,s.lastArmy,G.refillPlan(s).types.length,s.queue.length);h='<div class=\"result result-compact\">"
b="else{let r=lastResult,q=resultTotals(r),ready=readyArmy(),next=resultNext(ready,s.lastArmy,G.refillPlan(s).types.length,s.queue.length),reveal=resultReveal(r,revealedResult);revealedResult=r;h='<div class=\"result result-compact'+(reveal.win?' result-win':' result-lost')+(reveal.conquered?' result-conquered':'')+(reveal.animate?' result-reveal':'')+'\">"
assert a in s;s=s.replace(a,b,1)
a="+'★'.repeat(r.stars)+'☆'.repeat(3-r.stars)+'</div></div>'+resultNumbers(r)"
b="+resultStars(r)+'</div></div>'+resultNumbers(r)"
assert a in s;s=s.replace(a,b,1)
s=s.replace('</style></head>',"""
/* V66: small ceremonial reveal, always display exact settled rewards immediately. */
.result-compact.result-win{border-left-color:#a67533;background:linear-gradient(108deg,#f3e1b5b8,#e8d2a350);padding:5px 6px 6px 8px}
.result-compact.result-conquered{border-left-color:#896329}
.result-win .result-title h2{color:#63401f;text-shadow:0 1px #fff3d2;font-weight:800}
.result-title .stars{display:inline-flex;gap:2px;align-items:center;justify-content:flex-end;letter-spacing:0}
.result-star{display:inline-block;transform-origin:center}
.result-star.earned{color:#94621e;text-shadow:0 1px #fff2c6,0 1px 2px #8b5a283d}
.result-star.vacant{color:#9e8a65}
.result-reveal .result-star.earned{animation:starArrival .36s cubic-bezier(.16,.78,.26,1.15) var(--star-delay) both}
@keyframes starArrival{0%{transform:scale(.75) translateY(3px);opacity:.72}65%{transform:scale(1.16) translateY(-2px);opacity:1}100%{transform:scale(1);opacity:1}}
.result-lost .result-title h2{color:#674739}
@media(max-width:350px){.result-compact.result-win{padding:3px 4px 4px 7px}.result-title .stars{gap:1px}}
@media(prefers-reduced-motion:reduce){.result-reveal .result-star.earned{animation:none!important}}
</style></head>""",1)
s=s.replace('V65.0','V66.0');p.write_text(s)
