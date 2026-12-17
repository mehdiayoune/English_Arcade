import base64,glob
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
def font(fam,pkg,w):
    d=base64.b64encode(open(f'node_modules/@fontsource/{pkg}/files/{pkg}-latin-{w}-normal.woff2','rb').read()).decode()
    return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{d})}}"
F=''.join(font('H','bricolage-grotesque',w) for w in (600,800))+''.join(font('B','atkinson-hyperlegible',w) for w in (400,700))+font('C','caveat',700)
def img(n,w='100%'):
    im=Image.open(f'p-{n:02d}.png').convert('RGB')
    box=ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox(); im.crop(box).save(f'c{n}.png')
    return f'<img style="width:{w}" src="data:image/png;base64,{base64.b64encode(open(f"c{n}.png","rb").read()).decode()}">'
def rows(s): return [l.split('=',1) for l in s.strip().split('\n')]
def vocab(title,s):
    a=rows(s); n=-(-len(a)//22); z=-(-len(a)//n)
    return ''.join(vb(title+(' (suite)' if i else ''),a[i*z:(i+1)*z]) for i in range(n))
def vb(title,r):
    h=(len(r)+1)//2
    col=lambda x:'<table class=v>'+''.join(f'<tr><td>{a}</td><td><b>{b}</b></td></tr>' for a,b in x)+'</table>'
    return f'<h3>{title}</h3><div class=two>{col(r[:h])}{col(r[h:])}</div>'
def tr(s):
    r=rows(s)
    return '<h3 class=cont>À toi de traduire</h3>'.join('<table class=t>'+''.join(f'<tr><td class=box></td><td>{a}</td><td><b>{b}</b></td></tr>' for a,b in r[i:i+8])+'</table>' for i in range(0,len(r),8))
def li(*x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def art():
    o='<svg viewBox="0 0 520 190" style="display:block;width:72%;margin:3mm auto -6mm">'
    o+='<rect x="150" y="8" width="220" height="125" rx="10" fill="#fff" stroke="#14213d" stroke-width="4"/><rect x="162" y="20" width="196" height="101" rx="4" fill="#14213d"/><path d="M118 140H402L388 160H132Z" fill="#c9d3ff" stroke="#14213d" stroke-width="4" stroke-linejoin="round"/>'
    for i,(t,c) in enumerate([('&gt; hello, Mehdi','#ffe45c'),('&gt; connecting...','#b5ead9'),('&gt; learning English','#ffc4da')]): o+=f'<text x="176" y="{48+i*24}" font-family="monospace" font-size="15" fill="{c}">{t}</text>'
    for r in (18,34,50): o+=f'<path d="M{70-r*.8} {70-r*.6}Q70 {70-r*1.35} {70+r*.8} {70-r*.6}" fill="none" stroke="#ffe45c" stroke-width="6" stroke-linecap="round"/>'
    o+='<circle cx="70" cy="70" r="7" fill="#ffe45c"/><circle cx="450" cy="65" r="40" fill="none" stroke="#b5ead9" stroke-width="4"/><ellipse cx="450" cy="65" rx="18" ry="40" fill="none" stroke="#b5ead9" stroke-width="4"/><path d="M410 65H490" stroke="#b5ead9" stroke-width="4"/>'
    o+='<path d="M70 82C70 160 110 150 132 150M450 107C450 150 420 150 402 150" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/>'
    return o+'</svg>'
def memo(t): return f'<div class=memo><span>{t}</span></div>'
def icon(n): return open('node_modules/lucide-static/icons/%s.svg'%['book-open','cpu','globe','puzzle','pen-line'][n-1]).read()
def part(n,t,sub): return f'<section class=part><header><span class=key>{n}</span><div><h2>{t}</h2><p>{sub}</p></div>{icon(n)}</header>'

h=f'''<meta charset=utf-8><style>{F}
*{{box-sizing:border-box}}body{{margin:0;font:400 10pt/1.42 B;color:#14213d}}
h1,h2,h3,h4{{font-family:H;margin:0;line-height:1.1;break-after:avoid}}
h1{{font-size:46pt;font-weight:800;letter-spacing:-.02em}}h2{{font-size:24pt;font-weight:800}}
h3{{font-size:14pt;font-weight:600;margin:5mm 0 2mm;color:#2447d8}}h4{{font-size:11pt;margin:3mm 0 1mm}}
p{{margin:1.5mm 0}}ul{{margin:1mm 0;padding-left:4.5mm}}li{{margin:.6mm 0}}
.part{{break-before:page}}header{{display:flex;gap:5mm;align-items:center;padding-bottom:4mm;border-bottom:2.5pt solid #14213d}}header p{{margin:1mm 0 0;color:#56607a}}
.key{{display:inline-flex;align-items:center;justify-content:center;font:800 17pt H;min-width:13mm;height:13mm;border:1.3pt solid #14213d;border-bottom-width:4pt;border-radius:2.5mm;background:#ffe45c;flex:none}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:0 8mm;align-items:start}}
table{{width:100%;border-collapse:collapse}}td,th{{padding:1.15mm 1.5mm;border-bottom:.5pt solid #d5dbea;vertical-align:top;text-align:left}}tr{{break-inside:avoid}}
.v td{{padding:.55mm 1.2mm;font-size:9.3pt;line-height:1.3}}.v td:first-child{{color:#56607a;width:48%}}.t td{{width:48%;padding:2mm 1.5mm}}.t td.box{{width:6mm}}
.box:before{{content:"";display:block;width:3mm;height:3mm;border:.8pt solid #2447d8;border-radius:.6mm;margin-top:.6mm}}
.keys{{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}}.keys div{{display:flex;gap:2.5mm;align-items:center;break-inside:avoid}}.keys .key{{min-width:9mm;height:9mm;font-size:13pt;background:white}}
mark{{background:#ffe45c;padding:0 .8mm}}.note{{background:#eef1fb;border-radius:2mm;padding:3mm 4mm;margin:3mm 0;break-inside:avoid}}
.essay{{break-inside:avoid;font-size:10pt;line-height:1.4}}img{{display:block;margin:2mm auto;break-inside:avoid}}
.steps{{counter-reset:s;padding:0;list-style:none}}.steps li{{counter-increment:s;padding-left:9mm;position:relative;margin:1.4mm 0}}.steps li:before{{content:counter(s);position:absolute;left:0;font:800 11pt H;color:#2447d8}}

.part:nth-of-type(1){{--c:#2447d8;--l:#e9edff}}.part:nth-of-type(2){{--c:#00796b;--l:#dcf4ee}}.part:nth-of-type(3){{--c:#c2306b;--l:#ffe6f0}}.part:nth-of-type(4){{--c:#6b3fc4;--l:#efe8ff}}.part:nth-of-type(5){{--c:#c2500a;--l:#ffeedd}}
header{{background:var(--c);color:white;border:0!important;border-radius:4mm;padding:6mm!important}}header p{{color:white!important;font-size:11pt}}header .key{{color:#14213d}}header svg{{margin-left:auto;width:17mm;height:17mm;flex:none;color:#ffe45c}}
.block{{break-inside:avoid;padding-top:5mm}}.block h3{{margin:0 0 2.5mm!important;color:white!important;background:var(--c);display:inline-block;padding:1.8mm 4mm;border-radius:2mm 2mm 2mm 0;font-size:13pt}}
.part table tr:nth-child(even){{background:var(--l)}}.part td b{{color:var(--c)}}.part .note{{background:var(--l);border-left:3pt solid var(--c)}}.box:before{{border-color:var(--c)!important}}.steps li:before{{color:var(--c)!important}}.keys .key{{border-color:var(--c);background:var(--l)!important}}
.essay h3{{margin-bottom:1mm!important}}.essay.block{{padding-top:3mm}}

header{{position:relative;overflow:hidden;background-image:radial-gradient(rgba(255,255,255,.28) 1.2px,transparent 1.4px)!important;background-size:4mm 4mm!important;padding:8mm 6mm!important}}
header:after{{content:"";position:absolute;right:-9mm;top:-14mm;width:42mm;height:42mm;border-radius:50%;border:5mm solid rgba(255,255,255,.16)}}
header h2{{font-size:28pt}}.block h3{{box-shadow:1.2mm 1.2mm 0 #ffe45c}}
.block h3:after{{content:" ✦";color:#ffe45c}}.part .note{{box-shadow:1.5mm 1.5mm 0 var(--l);border:1pt dashed var(--c);border-left:3pt solid var(--c)}}
.memo{{break-inside:avoid;text-align:center;margin-top:4mm}}.memo span{{display:inline-block;font:700 17pt C;color:var(--c);background:#fff6b8;padding:2mm 8mm;transform:rotate(-1.5deg);box-shadow:1mm 1.5mm 0 #e8dc85}}
</style>
<div style="background:#2447d8;color:white;border-radius:6mm;padding:9mm 10mm;position:relative"><h1>English exam<br><span style="color:#ffe45c">IT & Internet</span></h1><p style="font-size:13pt;margin-top:5mm">La fiche de Mehdi. Partiel du vendredi 18 décembre 2026.</p><div style="display:flex;gap:3mm;margin-top:8mm;color:#14213d">'''+''.join(f'<span class=key>{c}</span>' for c in 'LEARN')+f'''</div>'''+art()+f'''</div>
<div style="margin:4mm 0">'''
for n,t,d in [(1,'Les mots','Tout le vocabulaire, à cacher et réciter'),(2,'La machine','Schémas, ponctuation, touches'),(3,'Le cours','Internet, Google, sommeil, cloud'),(4,'La grammaire','But, double comparatif, noms composés'),(5,'L’essai','Une structure et quatre sujets')]:
    h+=f'<div style="display:flex;gap:5mm;align-items:center;margin:2.5mm 0"><span class=key style="background:{ {1:"#c9d3ff",2:"#b5ead9",3:"#ffc4da",4:"#dccdff",5:"#ffd2a8"}[n]}">{n}</span><div><h4 style="margin:0;font-size:15pt">{t}</h4>{d}</div></div>'
h+='</div><div class=note><h4 style="margin-top:0">Comment l’apprendre ce soir</h4>'+li('Plie ou cache la colonne de droite, dis le mot anglais à voix haute, puis vérifie.','Coche la case quand la phrase sort sans hésiter.','Refais seulement ce qui n’est pas coché. Demain matin, pareil.','Garde du temps pour dormir : ta mémoire en a besoin (c’est même dans ton cours).')+'</div>'

h+=part(1,'Les mots','Français à gauche, anglais à droite.')
h+=vocab('Le matériel','''appareil=a device
écran=screen / monitor
clavier=keyboard
une touche=a key
souris=mouse
pavé tactile=touchpad
écran tactile=touchscreen
tapis de souris=mouse pad
pointeur=pointer
curseur=cursor
imprimante=printer
casque=headphones
haut-parleurs=speakers
microphone=microphone
ordinateur portable=laptop
ordinateur de bureau=desktop computer
boîtier horizontal=desktop case
tour=tower case
processeur=central processing unit (CPU)
mémoire vive=random access memory (RAM)
carte mère=motherboard
disque dur=hard drive
carte d’extension=expansion card
emplacement d’extension=expansion slot
alimentation=power supply unit
prise de courant=power socket
bouton d’alimentation=power button
port Ethernet=Ethernet port
lecteur de carte SD=SD card reader
câble / fil=wire
prise jack=jack plug
ventilateur=fan
clé de sécurité=dongle
un lecteur=drive / player
disquette=floppy disk
matériel=hardware
pouce=inch
entrée / sortie=input / output''')
h+=vocab('Logiciels et fichiers','''informatique=computer science
informatiser=computerize
logiciel=software
programme=program
système d’exploitation=operating system
fichiers système=system files
fichier=file
dossier=folder / directory
base de données=database
algorithme=algorithm
presse-papiers=clipboard
police d’écriture=font
corbeille=trash
raccourci=shortcut
menu déroulant=drop-down menu
barre de progression=progress bar
barre de défilement=scrollbar
disposition=layout
stockage=storage
stocker=store
problème=issue
résolution de problèmes=troubleshooting''')
h+=vocab('Les actions','''démarrer=boot (up)
démarrer un programme=start a program
éteindre=turn off / power down
brancher=plug in / hook up
faire fonctionner=run
installer=install
mettre à jour=update
cliquer=click
sélectionner=select
copier=copy
coller=paste
insérer=insert
effacer=delete / remove
sauvegarder=save
quitter=quit / exit
imprimer=print
numériser=scan
afficher=display
convertir=convert
compresser=zip / compress
décompresser=unzip / uncompress
faire défiler=scroll up and down
trier=sort
réduire=minimize
actualiser=refresh / reload
fournir=provide
gérer=handle
partager=share
transférer=forward
télécharger=download
mettre en ligne=upload
se connecter=connect
s’abonner=subscribe''')
h+=vocab('Internet et réseau','''réseau=network
connexion=connection
haut débit=broadband
bande passante=bandwidth
routeur=router
pare-feu=firewall
sans fil=wireless
fournisseur d’accès=Internet service provider (ISP)
hébergeur=host
navigateur=browser
page d’accueil=homepage
lien=link
barre d’adresse=address bar
marque-page=bookmark
onglet=tab
boîte de réception=inbox
identifiant=login
mot de passe=password
abonnement=subscription
internaute=net surfer
webmestre=webmaster
moteur de recherche=search engine
barre de recherche=search bar
requête=query
mot-clé=keyword
classement=rank''')+''+memo('Cache, dis, vérifie… et recommence !')+'</section>'

h+=part(2,'La machine','Les images viennent de ton PowerPoint.')+'<h3>Inside a desktop and a laptop computer</h3>'+img(2,'52%')+'<h3>Les composants numérotés</h3>'+img(13,'55%')+li('RAM = <b>short-term memory</b>. Hard drive = <b>long-term storage</b>.','The mouse (mechanical, optical, touchpad) is a <b>pointing device</b>. A keyboard can be <b>ergonomic</b> or <b>wireless</b>.','Expansion cards : audio and video cards. Disk drive / DVD player.')
h+='<h3>Boutons et ports</h3>'+img(11,'75%')+'<div class=note><b>Input device</b> (entrée) : microphone, keyboard, mouse. <b>Output devices</b> (sortie) : headphones, speakers, monitor.</div>'
h+='<h3>Ponctuation et symboles</h3><div class=keys>'
for k,n in [('.','dot'),(',','comma'),(':','colon'),(';','semicolon'),('?','question mark'),('!','exclamation mark'),('“ ”','quotation marks, inverted commas'),('’','apostrophe'),('( )','brackets, parentheses'),('[ ]','square brackets'),('{ }','curly brackets'),('¨','diaeresis'),('-','dash, hyphen'),('_','underscore'),('@','at sign'),('#','hash key'),('&amp;','ampersand'),('*','asterisk'),('~','tilde'),('%','percent sign'),('+','plus sign'),('/','forward slash'),('\\','back slash'),('&lt;','less than'),('&gt;','greater than'),('→','arrow')]:
    h+=f'<div><span class=key>{k}</span><span>{n}</span></div>'
h+='</div><p><b>Typography.</b> case (casse), upper case (majuscules), lower case (minuscules), bold (gras), italics (italique), underlined (souligné).</p><h3>Les touches</h3><table class=v>'
for a,b in rows('''Alt (alternate)=used with other keys to produce more characters
Ctrl (control)=changes the meaning of another key
Shift=types capital letters and “upper” characters
Caps Lock=switches between upper and lower case
Tab=moves the cursor to the next preset position
Esc (escape)=backs out of a menu
Function keys (F1…)=perform programmable actions
Arrow keys=four keys used to navigate
PgUp / PgDn (page up / down)=jump up or down in a document
Del (delete)=deletes the character to the right of the cursor
Pr Scr (print screen)=captures the screen to the clipboard
Enter / Return=new line, or returns results
Space bar=adds a space between two words'''):
    h+=f'<tr><td><b>{a}</b></td><td>{b}</td></tr>'
h+='</table><div class=note><b>Usages du cours :</b> # sert à commenter du code, numéroter ou faire des hashtags. ~ désigne le dossier personnel sous Unix. * veut dire « multiplier » ou « tout ». / sépare les dossiers sous Unix, \\ sous Windows.</div>'+memo('Ferme les yeux et revois la tour : où est chaque port ?')+'</section>'

h+=part(3,'Le cours','Les idées à pouvoir redire en anglais.')+'<h3>How to set up your home Internet connection</h3><ol class=steps><li>Choose a type of Internet connection.</li><li>Choose an <b>ISP</b>, the company that provides subscribers with access to the Internet.</li><li>Choose your equipment.</li><li>Choose a web browser.</li></ol><table><tr><th>Type</th><th>Advantages</th><th>Drawbacks</th></tr>'
for a,b,c in [('DSL','broadband, much faster than dial-up ; uses phone lines ; always on ; Internet and phone at the same time','unavailable in many locations'),('Cable','can be faster than DSL ; always on ; no TV subscription necessarily needed','only where cable is available'),('Satellite','broadband ; almost everywhere ; no phone or cable lines','delayed data (bad for gaming, videoconferencing) ; affected by rain or snow'),('3G / 4G','wireless ; mobiles, computers, tablets ; access away from home without Wi-Fi','not available everywhere'),('Optical fibre','long transmission distance ; secure (cannot be intercepted like wireless) ; very high bandwidth (le cours dit « unlimited »)','more fragile than electrical wires')]:
    h+=f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>'
h+='</table><h4>The equipment</h4>'+li('A <b>modem</b>.','A <b>router</b> connects several devices to a single connection (a <b>home network</b>). Many are wireless and most act as a hardware <b>firewall</b>.','A <b>network card</b> lets computers communicate over a network. It is usually built into the motherboard.')+'<p><b>Browsers</b> (free) : Internet Explorer on PCs and Safari on Macs in the lesson ; Firefox, Chrome, Opera. Aujourd’hui, Internet Explorer n’est plus pris en charge et Windows propose Edge.</p>'
h+='<h3>How does a Google search work ?</h3><div class=note>You do not search the Internet itself : you search <mark>Google’s index</mark>, one of the biggest databases on the planet (billions of pages on thousands of machines).</div>'+li('<b>Spiders</b> (crawlers, Googlebots) start from the “seed” pages, follow links and revisit pages to keep the index up to date. No spider will ever capture everything.')+'<ol class=steps>'+''.join(f'<li>{s}</li>' for s in ['The user goes to Google and enters a search term (quotation marks or other tools can be used).','Short words such as “the” or “at” are ignored ; the browser may auto-complete.','The user hits Return and the query goes to the nearest Google server.','The software filters the index, asks over 200 questions and checks synonyms.','“Did you mean?” spots misspellings ; spam and viruses are analysed.','Pages are ranked with <b>PageRank</b>.','Google also prepares cached and similar results, then displays the links.'])+'</ol><p><b>Mind map words :</b> user, query, keywords, search bar, algorithms, sort, ranking, relevant, links / URL, images, videos, maps, ads, free, popular, servers, display, <b>SEO</b> (search engine optimisation). It takes about 0.5 s.</p>'
h+='<h3>How technology affects your sleep</h3>'+li('The document is an <b>ad</b> by Big Brand Beds, a company selling beds, presented as an infographic.','Screen light prevents the production of <b>melatonin</b>, a hormone that helps us sleep. Falling asleep gets hard, like with <b>jet lag</b>.','Most people use a device in the hour before bed and have sleeping issues. Young people keep their phone next to the bed without silencing it or using plane mode.','Long-term effects : <b>obesity</b> and <b>cardiovascular diseases</b>.','Advice : turn devices off at least an hour before bed ; read or listen to music.','Critique : not really efficient, since it does not advertise the beds. The strategy is to look like a caring company, and to sell you a better bed.')
h+='<h3>Cloud computing</h3><div class=note>Ton document ne contient que les questions. Les réponses viennent de connaissances générales : compare avec tes notes.</div><table class=v>'
for a,b in rows('''What do people use the cloud for without realizing it?=Email, streaming, photo backup, social networks.
How do cloud-based applications work?=They run on remote servers and are accessed through the Internet.
What can businesses use the cloud for?=Storing data, hosting websites, running software, analysing data.
What are the advantages?=Flexibility, scalability, lower costs, access from anywhere.
What type of payment is it? What is the advantage?=Pay-as-you-go: you only pay for what you use.
What does it allow businesses to do?=Start quickly and grow without buying their own servers.
What does AWS offer?=Computing power, storage, databases and many other services.
What don’t you have to compromise with AWS?=Probably performance or security: check the video.
What do companies look for?=People with cloud skills.
What does AWS let you do?=Learn and build with its services.
How can you show employers your skills?=With AWS certifications.
What can you find thanks to AWS?=Probably job opportunities: check the video.'''):
    h+=f'<tr><td>{a}</td><td><b>{b}</b></td></tr>'
h+='</table>'+memo('Si tu peux l’expliquer à voix haute, tu le sais.')+'</section>'

h+=part(4,'La grammaire','Cache la colonne de droite et coche ce que tu réussis.')+'<h3>Exprimer le but</h3><div class=note><mark><b>TO + base verbale</b></mark> &nbsp; <mark><b>FOR + groupe nominal</b></mark> &nbsp; <mark><b>FOR somebody TO do something</b></mark><br>Plus soutenu : <b>in order to</b> + BV. Négation : <b>in order not to</b>.</div>'
h+=tr('''Pour surfer sur Internet il faut un FAI.=To surf the Internet, we need an ISP.
Internet est pratique pour retrouver d’anciens amis.=The Internet is handy for finding old friends again.
Internet est une révolution pour le monde entier.=The Internet is a revolution for the whole world.
J’utilise Internet pour chatter.=I use the Internet to chat.
Les réseaux sociaux sont dangereux pour notre vie sociale.=Social networks are dangerous for our social life.
Internet est un bon moyen de communication pour les gens éloignés.=The Internet is a good means of communication for distant people.
Il est parfois difficile de se connecter dans des endroits reculés.=It is sometimes difficult to connect in remote places.
Afin d’améliorer mon anglais j’utilise un dictionnaire en ligne.=In order to improve my English, I use an online dictionary.
C’est facile pour toi de créer un site internet.=It’s easy for you to build a website.
Pour certaines personnes Internet agit comme une drogue.=For some people, the Internet acts as a drug.
On utilise Internet pour garder le contact avec nos proches.=We use the Internet to keep in touch with our relatives.
Voici quelques conseils pour surfer sur Internet.=Here are some tips to surf the Internet.
À l’origine Internet était utilisé pour que les militaires puissent communiquer.=At first, the Internet was used so that the military could communicate.
On peut utiliser un vidéo chat pour voir notre famille.=We can use a video chat to see our family.
Il faut faire attention afin de ne pas oublier notre vie réelle.=We must be careful not to forget our real life.
Pour résumer, Internet est génial.=To sum up, the Internet is awesome.''')
h+='<h3>Le double comparatif</h3><div class=note><b>The + comparatif + sujet + verbe, the + comparatif + sujet + verbe.</b></div>'+li('<b>-er</b> : The longer videogames are played before bed, the lower the quality of sleep is.','<b>the more + adjectif</b> : The more comfortable my bed is, the more relaxed I feel.','<b>the less + adjectif</b> : The less healthy I feel, the less concentrated I am.','<b>the more + nom</b> : The more people there are, the more fun it is.','<b>The more, the merrier!</b> Plus on est de fous, plus on rit.')
h+=tr('''Plus je dors, moins je suis fatigué.=The more I sleep, the less tired I am.
Plus j’ai faim, plus je mange.=The hungrier I am, the more I eat.
Plus un canapé est cher, plus il est confortable.=The more expensive a sofa is, the more comfortable it is.
Plus une partie dure longtemps, plus je m’amuse.=The longer a game is, the more fun I have.''')
h+='<h3>Noms composés</h3><div class=note>Le dernier mot est le nom et peut être au pluriel. Ce qui précède fonctionne comme un adjectif : <mark>toujours au singulier</mark>. Ex. : 95% of 15-to-64-year-old students, mais 95% of 15-to-64-year-olds.</div>'
h+=tr('''Une fille de 15 ans=A 15-year-old girl
Deux livres de 100 pages=Two 100-page books
Un écran de 10 pouces=A 10-inch screen
La société des 24 heures=The 24-hour society
Trois bouteilles de deux litres=Three two-litre bottles''')
h+='<h3>Révisions avant DS</h3>'+tr('''C’est difficile pour les parents de contrôler le temps que leur enfant passe à jouer.=It’s hard for parents to control the amount of time their child spends playing.
La majorité des adolescents de 15-18 ans ont un téléphone portable.=Most 15-to-18-year-old teenagers have a cell phone.
15 pourcents des 13-64 ans dorment moins de 6 heures par nuit.=15 percent of 13-to-64-year-olds sleep less than 6 hours a night.
Moins on dort, plus on augmente les risques de développer des maladies.=The less we sleep, the higher the risk of developing diseases.
Pour copier un fichier on peut utiliser un raccourci.=To copy a file we can use a shortcut.
Plus on est fatigué, plus il est difficile de s’endormir.=The more tired we are, the harder it is to fall asleep.
Internet est pratique pour garder le contact avec nos proches.=The Internet is convenient to keep in touch with our relatives.
Plus on vit dans des endroits reculés, moins on a accès à Internet.=The more remote the place you live in is, the less Internet access you have.
Les adolescents de 18 à 20 ans sont parfois concernés par des problèmes de sommeil.=18-to-20-year-old teenagers are sometimes concerned by sleeping issues.
Pour que je puisse me connecter à plusieurs appareils en même temps chez moi je dois créer un réseau wifi.=In order to connect to several devices at the same time at home, I need to create a Wi-Fi network.''')+''+memo('Le bon réflexe : to + verbe, jamais for + verbe !')+'</section>'

h+=part(5,'L’essai','Apprends la structure et les idées, puis écris avec tes mots.')+'<h3>La structure</h3><table class=v>'
for a,b in rows('''Introduction=Nowadays, … plays a major role in our daily lives. But is it …?
Premier argument=First of all, … For example, …
Deuxième argument=Moreover, …
Nuance=However, … / On the other hand, …
Conclusion=To sum up, … In my opinion, …'''):
    h+=f'<tr><td>{a}</td><td><b>{b}</b></td></tr>'
h+='</table>'
for t,x in [('Is the Internet a good thing?','Nowadays, the Internet plays a major role in our daily lives. But is it only a good thing? <mark>First of all</mark>, it is a great means of communication: we can use video chats to keep in touch with our relatives. <mark>Moreover</mark>, it is very handy to find information or to learn a language with online dictionaries. <mark>However</mark>, it also has drawbacks. For some people, it acts like a drug, and social networks can be dangerous for our social life. <mark>To sum up</mark>, the Internet is a revolution for the whole world, but we must be careful not to forget our real life.'),('Technology and sleep','Nowadays, most people use a phone or a computer just before going to bed. Is it a problem? <mark>First of all</mark>, the light from screens prevents the production of melatonin, so it is harder to fall asleep. <mark>Moreover</mark>, notifications can wake us up during the night. In the long term, lack of sleep can lead to obesity or cardiovascular diseases. <mark>However</mark>, technology is useful and it is difficult to give it up. <mark>To sum up</mark>, I think we should turn off our devices one hour before sleeping and read a book instead. The less we use screens at night, the better we sleep.'),('How does a search engine work?','Nowadays, we use search engines every day, but how do they work? <mark>First of all</mark>, programs called spiders crawl billions of web pages and store them in an index. <mark>Then</mark>, when a user types a query, algorithms search this index for the keywords. <mark>Moreover</mark>, the results are ranked in order to show the most relevant pages first. All this takes about half a second. <mark>However</mark>, some results are ads, so we should check our sources. <mark>To sum up</mark>, search engines are fast, free and convenient tools, but we must use them carefully.'),('Cloud computing','Nowadays, many people use the cloud without even realizing it, for example to watch videos or save photos. What are its benefits? <mark>First of all</mark>, we can access our files from any device. <mark>Moreover</mark>, businesses only pay for what they use, so they can save money and grow easily. <mark>However</mark>, the cloud depends on an Internet connection, and storing data online raises security and privacy issues. <mark>To sum up</mark>, cloud computing is very convenient, but we need to protect our data.')]:
    h+=f'<div class=essay><h3>{t}</h3><p>{x}</p></div>'
h+='<div class=note><b>Avant de rendre :</b> le -s à la 3e personne, the + comparatif des deux côtés, pas de pluriel dans l’adjectif composé, to (et non for) devant un verbe. Good luck!</div></section>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.set_content(h,wait_until='load');g.evaluate('''()=>{for(const s of document.querySelectorAll('.part'))for(const h of [...s.querySelectorAll('h3')]){if(h.closest('.essay'))continue;const d=document.createElement('div');d.className='block';h.before(d);let n=h;while(n&&(n===h||!(n.tagName==='H3'||n.classList.contains('essay')))){const x=n.nextElementSibling;d.append(n);n=x}}document.querySelectorAll('.essay').forEach(e=>e.classList.add('block'))}''')
    g.evaluate('document.fonts.ready')
    g.pdf(path='/mnt/user-data/outputs/Fiche_anglais_IT_Mehdi_v3.pdf',format='A4',print_background=True,margin=dict(top='14mm',bottom='15mm',left='14mm',right='14mm'),display_header_footer=True,header_template='<span></span>',footer_template='<div style="width:100%;font-size:8px;text-align:center;color:#56607a"><span class=pageNumber></span></div>')
    b.close()
