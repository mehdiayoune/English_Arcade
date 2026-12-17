import re,json
s=open('b.py').read()
def rows(x): return [l.split('=',1) for l in x.strip().split('\n')]
V={t:rows(x) for t,x in re.findall(r"vocab\('([^']+)','''(.*?)'''\)",s,re.S)}
T=[r for x in re.findall(r"(?<!def )tr\('''(.*?)'''\)",s,re.S) for r in rows(x)]
E=re.findall(r"\('([^'\n]+)','(Nowadays, [^'\n]+)'\)",s)
data=json.dumps({'V':V,'T':T,'E':[[a,re.sub('<[^>]+>','',b)] for a,b in E]},ensure_ascii=False)
page=r'''<!doctype html><meta charset=utf-8><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>English Arcade</title>
<meta name="claude:search" content="English revision game about IT and the Internet, with flashcards, a vocabulary quiz, translation cards, short course notes and model essays. Bright animated arcade style.">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel=stylesheet>
<style>
:root{--bg:#f3f5ff;--ink:#14213d;--card:#fff;--b:#2447d8;--y:#ffe45c;--p:#ff5fa2;--g:#12b886;box-sizing:border-box;padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0);color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1430;--ink:#eef1ff;--card:#1a2250;color-scheme:dark}}
:root[data-theme=dark]{--bg:#0e1430;--ink:#eef1ff;--card:#1a2250;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 'Atkinson Hyperlegible',system-ui;overflow-x:hidden}
h1,h2,nav button,.big{font-family:'Bricolage Grotesque',system-ui;font-weight:800}
main{max-width:720px;margin:auto;padding:16px}h1{font-size:clamp(42px,12vw,84px);line-height:.95;margin:24px 0 8px}
h1 span{display:inline-block;animation:drop .7s cubic-bezier(.2,1.8,.4,1) both}
@keyframes drop{from{transform:translateY(-80px) rotate(-25deg);opacity:0}}
.float{position:fixed;z-index:-1;font:800 24px monospace;background:var(--card);border:2px solid var(--b);border-bottom-width:6px;border-radius:10px;padding:6px 14px;opacity:.45;animation:fl 16s linear infinite}
@keyframes fl{from{transform:translateY(110vh) rotate(0)}to{transform:translateY(-20vh) rotate(360deg)}}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
button,select{font:inherit;color:var(--ink);background:var(--card);border:2px solid var(--ink);border-radius:12px;padding:10px 14px;cursor:pointer}
button{box-shadow:0 5px 0 var(--ink);transition:transform .1s,box-shadow .1s}button:active{transform:translateY(5px);box-shadow:none}button:focus-visible{outline:3px solid var(--p)}
nav button.on{background:var(--y);color:#14213d}
#app>*{animation:pop .45s cubic-bezier(.2,1.5,.4,1) both}@keyframes pop{from{opacity:0;transform:translateY(30px) scale(.92)}}
.bar{height:14px;background:var(--card);border-radius:9px;overflow:hidden;border:2px solid var(--ink)}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--g),var(--y),var(--p));transition:width .6s}
.flip{perspective:900px;height:250px;margin:18px 0;cursor:pointer}.flip div{position:relative;height:100%;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.3,1.4,.5,1)}.flip.on div{transform:rotateY(180deg)}
.flip p{position:absolute;inset:0;margin:0;backface-visibility:hidden;display:grid;place-items:center;text-align:center;padding:20px;border-radius:24px;background:var(--b);color:#fff;font-size:30px}.flip p+p{background:var(--y);color:#14213d;transform:rotateY(180deg)}
.row{display:flex;gap:10px;flex-wrap:wrap}.row>button{flex:1 1 45%}
.ok{background:var(--g)!important;color:#fff;animation:bounce .5s}.no{background:var(--p)!important;color:#14213d;animation:shake .4s}
@keyframes bounce{50%{transform:scale(1.08)}}@keyframes shake{25%{transform:translateX(-10px)}75%{transform:translateX(10px)}}
.box{background:var(--card);border-radius:20px;padding:18px;margin:14px 0;border:2px solid var(--b)}
.flow div{background:var(--card);border:2px solid var(--b);border-radius:14px;padding:10px;text-align:center;margin:22px 0;position:relative;animation:pop .5s both}
.flow div+div:before{content:"";position:absolute;left:50%;top:-18px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--p);animation:run 1s infinite}@keyframes run{from{transform:translateY(-6px)}to{transform:translateY(12px);opacity:.2}}
.c{position:fixed;width:10px;height:16px;top:-20px;pointer-events:none;animation:fall 1.8s ease-in forwards}@keyframes fall{to{transform:translateY(105vh) rotate(720deg)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.float{display:none}}
</style>
<main><h1 id=t></h1><p>Ton partiel d’anglais, version arcade. Choisis un jeu.</p><nav></nav><div id=app></div></main>
<script>
const D=__DATA__,$=s=>document.querySelector(s),mix=a=>[...a].sort(()=>Math.random()-.5),app=$('#app'),all=Object.values(D.V).flat();
[...'English Arcade'].forEach((c,i)=>{const e=document.createElement('span');e.textContent=c==' '?'\u00a0':c;e.style.animationDelay=i*.06+'s';$('#t').append(c==' '?' ':e)});
'# @ & _ ~ * ? ;'.split(' ').forEach((k,i)=>{const e=document.createElement('div');e.className='float';e.textContent=k;e.style.left=(i*12.5+3)+'%';e.style.animationDelay=-i*2.3+'s';document.body.append(e)});
let known=new Set;try{known=new Set(JSON.parse(localStorage.k||'[]'))}catch(e){}
const save=()=>{try{localStorage.k=JSON.stringify([...known])}catch(e){}};
function boom(){for(let i=0;i<60;i++){const e=document.createElement('i');e.className='c';e.style.cssText=`left:${Math.random()*100}vw;background:${['#ffe45c','#ff5fa2','#12b886','#2447d8'][i%4]};animation-delay:${Math.random()*.4}s`;document.body.append(e);setTimeout(()=>e.remove(),2400)}}
const bar=()=>`<div class=bar><i style="width:${known.size/all.length*100}%"></i></div><p>${known.size} / ${all.length} mots maîtrisés</p>`;
let cat=Object.keys(D.V)[0];
function cartes(){const q=D.V[cat].filter(x=>!known.has(x[1]));app.innerHTML=`<div>${bar()}<select aria-label="Thème">${Object.keys(D.V).map(k=>`<option ${k==cat?'selected':''}>${k}</option>`).join('')}</select></div>`;
 $('select').onchange=e=>{cat=e.target.value;cartes()};
 if(!q.length){app.innerHTML+='<div class=box><h2>Thème terminé, bravo !</h2><button id=r>Recommencer ce thème</button></div>';boom();$('#r').onclick=()=>{D.V[cat].forEach(x=>known.delete(x[1]));save();cartes()};return}
 const [f,e]=mix(q)[0];app.insertAdjacentHTML('beforeend',`<div><button class=flip style="width:100%;padding:0;border:0;background:none;box-shadow:none;display:block"><div><p class=big>${f}</p><p class=big>${e}</p></div></button><div class=row><button id=n>À revoir</button><button id=y>Je sais !</button></div></div>`);
 $('.flip').onclick=x=>x.currentTarget.classList.toggle('on');$('#n').onclick=cartes;$('#y').onclick=()=>{known.add(e);save();if(known.size%10==0)boom();cartes()}}
let combo=0;
function quiz(){const [f,e]=mix(all)[0],o=mix([e,...mix(all.map(x=>x[1]).filter(x=>x!=e)).slice(0,3)]);
 app.innerHTML=`<div><h2>Combo × ${combo}</h2><div class=box><h2>${f}</h2></div><div class=row>${o.map(x=>`<button>${x}</button>`).join('')}</div></div>`;
 const b=[...app.querySelectorAll('.row button')];b.forEach(x=>x.onclick=()=>{b.forEach(y=>{y.disabled=true;if(y.textContent==e)y.className='ok'});if(x.textContent==e){combo++;if(combo%5==0)boom()}else{combo=0;x.className='no'}setTimeout(()=>{if(tab==1)quiz()},x.textContent==e?700:1800)})}
let ti=0;const order=mix(D.T);
function trad(){const [f,e]=order[ti%order.length];app.innerHTML=`<div><p>Phrase ${ti%order.length+1} sur ${order.length}. Dis-la à voix haute, puis vérifie.</p><div class=box><h2>${f}</h2></div><div id=a></div><div class=row><button id=v>Voir la réponse</button><button id=s>Suivante</button></div></div>`;
 $('#v').onclick=()=>$('#a').innerHTML=`<div class="box ok"><h2>${e}</h2></div>`;$('#s').onclick=()=>{ti++;trad()}}
function cours(){const flow=(t,a)=>`<h2>${t}</h2><div class=flow>${a.map((x,i)=>`<div style="animation-delay:${i*.12}s">${x}</div>`).join('')}</div>`;
 app.innerHTML='<div>'+flow('Home Internet connection',['Choose a connection: DSL, cable, satellite, 3G/4G, fibre','Choose an ISP','Get a modem, a router, a network card','Choose a web browser'])+flow('A Google search',['You type a query with keywords','Google searches its index, built by spiders','Algorithms filter spam and check synonyms','PageRank ranks the pages','Results appear in about 0.5 s'])+flow('Technology and sleep',['Screen light','Less melatonin','Hard to fall asleep, like jet lag','Obesity and cardiovascular diseases','Turn devices off 1 hour before bed'])+'<div class=box><h2>Grammaire</h2><p><b>But :</b> to + verbe, for + nom, for somebody to do.</p><p><b>Double comparatif :</b> The more I sleep, the less tired I am.</p><p><b>Nom composé :</b> a 15-year-old girl (pas de s).</p></div></div>'}
let timer;
function essai(){app.innerHTML=`<div><div class=row>${D.E.map(x=>`<button>${x[0]}</button>`).join('')}</div><div class=box id=w aria-live=polite>Choisis un sujet : l’essai s’écrit devant toi.</div></div>`;
 app.querySelectorAll('.row button').forEach((b,i)=>b.onclick=()=>{clearInterval(timer);const w=D.E[i][1].split(' ');let n=0;$('#w').textContent='';timer=setInterval(()=>{$('#w').textContent+=w[n++]+' ';if(n>=w.length){clearInterval(timer);boom()}},70)})}
const games=[['Cartes',cartes],['Duel',quiz],['Traduis',trad],['Le cours',cours],['Essai',essai]];let tab=0;
games.forEach(([n,f],i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>{tab=i;clearInterval(timer);document.querySelectorAll('nav button').forEach(x=>x.classList.toggle('on',x==b));f()};$('nav').append(b)});$('nav button').click();
</script>'''
open('/mnt/user-data/outputs/english_arcade.html','w').write(page.replace('__DATA__',data))
print({k:len(v) for k,v in V.items()},len(T),len(E))
