s=open('b2.py').read()
s=s.replace("for w in (400,700))\n","for w in (400,700))+font('C','caveat',700)\n",1)
# keyboard + laptop illustration for the cover
s=s.replace("def icon(n):",'''def art():
    o='<svg viewBox="0 0 520 190" style="display:block;width:100%;margin-top:6mm">'
    o+='<rect x="150" y="8" width="220" height="125" rx="10" fill="#fff" stroke="#14213d" stroke-width="4"/><rect x="162" y="20" width="196" height="101" rx="4" fill="#14213d"/><path d="M118 140H402L388 160H132Z" fill="#c9d3ff" stroke="#14213d" stroke-width="4" stroke-linejoin="round"/>'
    for i,(t,c) in enumerate([('&gt; hello, Mehdi','#ffe45c'),('&gt; connecting...','#b5ead9'),('&gt; learning English','#ffc4da')]): o+=f'<text x="176" y="{48+i*24}" font-family="monospace" font-size="15" fill="{c}">{t}</text>'
    for r in (18,34,50): o+=f'<path d="M{70-r*.8} {70-r*.6}Q70 {70-r*1.35} {70+r*.8} {70-r*.6}" fill="none" stroke="#ffe45c" stroke-width="6" stroke-linecap="round"/>'
    o+='<circle cx="70" cy="70" r="7" fill="#ffe45c"/><circle cx="450" cy="65" r="40" fill="none" stroke="#b5ead9" stroke-width="4"/><ellipse cx="450" cy="65" rx="18" ry="40" fill="none" stroke="#b5ead9" stroke-width="4"/><path d="M410 65H490" stroke="#b5ead9" stroke-width="4"/>'
    o+='<path d="M70 82C70 160 110 150 132 150M450 107C450 150 420 150 402 150" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/>'
    return o+'</svg>'
def memo(t): return f'<div class=memo><span>{t}</span></div>'
def icon(n):''')
s=s.replace("<span class=key>{c}</span>' for c in 'LEARN')+f'''</div></div>","<span class=key>{c}</span>' for c in 'LEARN')+f'''</div>'''+art()+f'''</div>")
css='''
header{position:relative;overflow:hidden;background-image:radial-gradient(rgba(255,255,255,.28) 1.2px,transparent 1.4px)!important;background-size:4mm 4mm!important;padding:8mm 6mm!important}
header:after{content:"";position:absolute;right:-9mm;top:-14mm;width:42mm;height:42mm;border-radius:50%;border:5mm solid rgba(255,255,255,.16)}
header h2{font-size:28pt}.block h3{box-shadow:1.2mm 1.2mm 0 #ffe45c}
.block h3:after{content:" ✦";color:#ffe45c}.part .note{box-shadow:1.5mm 1.5mm 0 var(--l);border:1pt dashed var(--c);border-left:3pt solid var(--c)}
.memo{break-inside:avoid;text-align:center;margin-top:4mm}.memo span{display:inline-block;font:700 17pt C;color:var(--c);background:#fff6b8;padding:2mm 8mm;transform:rotate(-1.5deg);box-shadow:1mm 1.5mm 0 #e8dc85}
'''
s=s.replace("</style>",css.replace('{','{{').replace('}','}}')+"</style>")
# handwritten memos at the end of each part
parts=s.split("</section>")
for i,t in enumerate(['Cache, dis, vérifie… et recommence !','Ferme les yeux et revois la tour : où est chaque port ?','Si tu peux l’expliquer à voix haute, tu le sais.','Le bon réflexe : to + verbe, jamais for + verbe !','Relis-toi deux minutes avant de rendre. You’ve got this!']):
    parts[i]+=f"'+memo('{t}')+'"
s="</section>".join(parts)
s=s.replace("_v2.pdf","_v3.pdf")
open('b3.py','w').write(s)
