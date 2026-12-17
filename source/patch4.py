s=open('b3.py').read()
a=s.index("<div style=\"background:#2447d8;color:white;border-radius:6mm")
b=s.index("h+=part(1,")
# board drawn in SVG
def T(x,y,t,size=34,fill='#fff',fam='B',w=400,anc='start'): return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anc}">{t}</text>'
def chip(x,y,w,h,title,lines,col,num):
    o=''.join(f'<rect x="{x+i}" y="{y-16}" width="18" height="{h+32}" fill="#d9b85c"/>' for i in range(30,w-30,56))
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#14213d" stroke="{col}" stroke-width="7"/><circle cx="{x+w-42}" cy="{y+42}" r="24" fill="{col}"/>'+T(x+w-42,y+53,num,32,'#14213d','H',800,'middle')
    o+=T(x+32,y+62,title,44,col,'H',800)
    return o+''.join(T(x+32,y+122+i*50,l,32) for i,l in enumerate(lines))
o='<svg viewBox="0 0 1820 2640" style="display:block;width:100%"><rect width="1820" height="2640" rx="60" fill="#0f5c4c"/>'
for d in ['M80 420H300L380 500H910V600','M1740 420H1500L1420 500H910','M430 1010V1090H910V1180','M1390 1010V1090H910','M910 1600V1690H430V1760','M910 1690H1390V1760','M60 900V2300L200 2440H600','M1760 900V2300L1620 2440H1220']:
    o+=f'<path d="{d}" fill="none" stroke="#6fd0ae" stroke-width="7" opacity=".55"/>'
for x,y in [(80,420),(1740,420),(600,2440),(1220,2440),(60,900),(1760,900)]: o+=f'<circle cx="{x}" cy="{y}" r="17" fill="#d9b85c"/>'
for x in (60,1760):
    for y in (60,2580): o+=f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="#d9b85c" stroke-width="12"/>'
o+=T(910,190,'Mehdi’s motherboard',128,'#fff','H',800,'middle')+T(910,270,'English exam, IT &amp; Internet, vendredi 18 décembre',44,'#ffe45c','B',400,'middle')+T(910,370,'Tout ton partiel branché sur une seule carte.',62,'#b5ead9','C',700,'middle')
o+=chip(110,600,740,390,'RAM : le but',['to + base verbale','for + groupe nominal','for somebody to do','in order (not) to'],'#ffc4da','1')
o+=chip(970,600,740,390,'Disque dur : mots',['boot up = démarrer','issue = problème','handle = gérer','layout = disposition'],'#c9d3ff','2')
o+=chip(410,1180,1000,400,'CPU : ton essai',['Nowadays, …','First of all, …   Moreover, …','However, …','To sum up, …   In my opinion, …'],'#ffe45c','3')
o+=chip(110,1760,740,390,'Carte réseau',['1. connection type','2. ISP','3. modem, router, network card','4. web browser'],'#b5ead9','4')
o+=chip(970,1760,740,390,'Ventilateur : sommeil',['screens block melatonin','like jet lag','obesity, heart diseases','turn off 1 hour before bed'],'#ffd2a8','5')
o+=T(910,2290,'Double comparatif',52,'#ffe45c','H',800,'middle')+T(910,2365,'The more you revise, the less you panic.',76,'#fff','C',700,'middle')
o+=T(910,2450,'Google : spiders, index, algorithms, ranking',36,'#b5ead9','B',700,'middle')
for i,k in enumerate(['#','&amp;','@','_','~','*']): o+=f'<rect x="{550+i*125}" y="2495" width="95" height="90" rx="16" fill="#fff" stroke="#d9b85c" stroke-width="9"/>'+T(597+i*125,2557,k,52,'#14213d','H',800,'middle')
o+='</svg>'
s=s[:a]+o+"'''\n"+s[b:]
s=s.replace("_v3.pdf","_v4.pdf")
open('b4.py','w').write(s)
