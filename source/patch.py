s=open('b2.py').read()
# chunk long tables so each block fits on one page
s=s.replace("def vocab(title,s):\n    r=rows(s); h=(len(r)+1)//2","def vocab(title,s):\n    a=rows(s); n=-(-len(a)//22); z=-(-len(a)//n)\n    return ''.join(vb(title+(' (suite)' if i else ''),a[i*z:(i+1)*z]) for i in range(n))\ndef vb(title,r):\n    h=(len(r)+1)//2")
s=s.replace("def tr(s): return '<table class=t>'+''.join(f'<tr><td class=box></td><td>{a}</td><td><b>{b}</b></td></tr>' for a,b in rows(s))+'</table>'",
"""def tr(s):
    r=rows(s)
    return '<h3 class=cont>À toi de traduire</h3>'.join('<table class=t>'+''.join(f'<tr><td class=box></td><td>{a}</td><td><b>{b}</b></td></tr>' for a,b in r[i:i+8])+'</table>' for i in range(0,len(r),8))""")
css='''
.part:nth-of-type(1){--c:#2447d8;--l:#e9edff}.part:nth-of-type(2){--c:#00796b;--l:#dcf4ee}.part:nth-of-type(3){--c:#c2306b;--l:#ffe6f0}.part:nth-of-type(4){--c:#6b3fc4;--l:#efe8ff}.part:nth-of-type(5){--c:#c2500a;--l:#ffeedd}
header{background:var(--c);color:white;border:0!important;border-radius:4mm;padding:6mm!important}header p{color:white!important;font-size:11pt}header .key{color:#14213d}header svg{margin-left:auto;width:17mm;height:17mm;flex:none;color:#ffe45c}
.block{break-inside:avoid;padding-top:5mm}.block h3{margin:0 0 2.5mm!important;color:white!important;background:var(--c);display:inline-block;padding:1.8mm 4mm;border-radius:2mm 2mm 2mm 0;font-size:13pt}
.part table tr:nth-child(even){background:var(--l)}.part td b{color:var(--c)}.part .note{background:var(--l);border-left:3pt solid var(--c)}.box:before{border-color:var(--c)!important}.steps li:before{color:var(--c)!important}.keys .key{border-color:var(--c);background:var(--l)!important}
.essay h3{margin-bottom:2mm!important}
'''
s=s.replace("</style>",css.replace('{','{{').replace('}','}}')+"</style>")
# cover
s=s.replace("<h1>English exam<br>IT & Internet</h1><p style=\"font-size:13pt;margin-top:4mm\">La fiche de Mehdi. Partiel du vendredi 18 décembre 2026.</p>",
"<div style=\"background:#2447d8;color:white;border-radius:6mm;padding:12mm;position:relative\"><h1>English exam<br><span style=\"color:#ffe45c\">IT & Internet</span></h1><p style=\"font-size:13pt;margin-top:5mm\">La fiche de Mehdi. Partiel du vendredi 18 décembre 2026.</p><div style=\"display:flex;gap:3mm;margin-top:8mm;color:#14213d\">'''+''.join(f'<span class=key>{c}</span>' for c in 'LEARN')+f'''</div></div>")
s=s.replace("<span class=key>{n}</span><div><h4","<span class=key style=\"background:{ {1:\"#c9d3ff\",2:\"#b5ead9\",3:\"#ffc4da\",4:\"#dccdff\",5:\"#ffd2a8\"}[n]}\">{n}</span><div><h4")
s=s.replace("<p>{sub}</p></div></header>'","<p>{sub}</p></div>{icon(n)}</header>'")
s=s.replace("def part(","def icon(n): return open('node_modules/lucide-static/icons/%s.svg'%['book-open','cpu','globe','puzzle','pen-line'][n-1]).read()\ndef part(")
js="""g.evaluate('''()=>{for(const s of document.querySelectorAll('.part'))for(const h of [...s.querySelectorAll('h3')]){if(h.closest('.essay'))continue;const d=document.createElement('div');d.className='block';h.before(d);let n=h;while(n&&(n===h||!(n.tagName==='H3'||n.classList.contains('essay')))){const x=n.nextElementSibling;d.append(n);n=x}}document.querySelectorAll('.essay').forEach(e=>e.classList.add('block'))}''')
    g.evaluate('document.fonts.ready')"""
s=s.replace("g.evaluate('document.fonts.ready')",js)
s=s.replace("Fiche_anglais_IT_Mehdi.pdf","Fiche_anglais_IT_Mehdi_v2.pdf")
open('b2.py','w').write(s)
