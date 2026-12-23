# Applies the UTAC Keryx 0.8.2 change to index.html of 0.8.1 (2026-12-23): the video tutorial, first of all in the
# Information window (Marc). The card is one link to YouTube: nothing is loaded from YouTube until it is opened, and the
# picture (icons/tutorial.jpg, a frame of the video) is part of the app, so the content security policy does not change.
# Pointer dwell only knew buttons and fields; it now also opens this link. A browser can block a window that opens
# without a click, and then a message says so.
# The Basque, Galician, English and French texts have not been reviewed by native speakers.
# Usage: python3 patch082.py index.html index.html.new
import sys, re, json
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8',newline='').read()
def rep(a,b,count=1):
    global s
    n=s.count(a); assert n==count,(a[:90],n); s=s.replace(a,b)
def js(x): return "'"+x.replace('\\','\\\\').replace("'","\\'")+"'"
URL='https://youtu.be/MqJ4w0P5j9Y'

# [ca, es, eu, gl, en, fr]
T={
'title':['Tutorial de Keryx','Tutorial de Keryx','Keryxen tutoriala','Titorial de Keryx','Keryx tutorial','Tutoriel de Keryx'],
'text':[
 'Aprèn a fer servir Keryx pas a pas: escriure i parlar, triar la veu i adaptar-lo a cada persona.',
 'Aprende a usar Keryx paso a paso: escribir y hablar, elegir la voz y adaptarlo a cada persona.',
 'Ikasi Keryx erabiltzen urratsez urrats: idatzi eta hitz egin, ahotsa aukeratu eta pertsona bakoitzari egokitu.',
 'Aprende a usar Keryx paso a paso: escribir e falar, escoller a voz e adaptalo a cada persoa.',
 'Learn to use Keryx step by step: writing and speaking, choosing the voice and adapting it to each person.',
 'Apprenez à utiliser Keryx pas à pas : écrire et parler, choisir la voix et l’adapter à chaque personne.'],
'note':[
 'Vídeo en català d’uns 10 minuts. S’obre a YouTube i necessita connexió.',
 'Vídeo en catalán de unos 10 minutos. Se abre en YouTube y necesita conexión.',
 'Katalanezko bideoa, 10 minutu ingurukoa. YouTuben irekitzen da eta konexioa behar du.',
 'Vídeo en catalán duns 10 minutos. Ábrese en YouTube e precisa conexión.',
 'Video in Catalan, about 10 minutes long. It opens on YouTube and needs a connection.',
 'Vidéo en catalan d’environ 10 minutes. Elle s’ouvre sur YouTube et nécessite une connexion.'],
'watch':['Veure el tutorial','Ver el tutorial','Ikusi tutoriala','Ver o titorial','Watch the tutorial','Voir le tutoriel'],
'blocked':[
 'El navegador ha bloquejat la finestra nova. Permet les finestres emergents de Keryx per obrir el tutorial.',
 'El navegador ha bloqueado la ventana nueva. Permite las ventanas emergentes de Keryx para abrir el tutorial.',
 'Nabigatzaileak leiho berria blokeatu du. Baimendu Keryxen leiho gainerakorrak tutoriala irekitzeko.',
 'O navegador bloqueou a xanela nova. Permite as xanelas emerxentes de Keryx para abrir o titorial.',
 'The browser blocked the new window. Allow pop-ups for Keryx to open the tutorial.',
 'Le navigateur a bloqué la nouvelle fenêtre. Autorisez les fenêtres contextuelles de Keryx pour ouvrir le tutoriel.'],
}
tr=lambda k:'tr('+js(T[k][0])+','+js(T[k][1])+')'

# Version (the changelog comments "/* 0.8.1: ..." keep their number; the date does not change).
s=re.sub(r'(?<!/\* )0\.8\.1(?![:\d])','0.8.2',s)

# The card, before the logos.
rep(" content.append(logo,el('h3',{},tr('La idea','La idea')),"," content.append(tutorialCard(),logo,el('h3',{},tr('La idea','La idea')),")
rep("function helpDialog(){const content=","""/* 0.8.2: video tutorial. */
function tutorialCard(){const url="""+js(URL)+""";return el('a',{class:'tutorial-card',href:url,target:'_blank',rel:'noopener noreferrer',onclick:e=>{if(!accessRunning||navigator.userActivation?.isActive!==false)return;e.preventDefault();const w=window.open(url,'_blank');if(w)w.opener=null;else notify("""+tr('blocked')+""");}},
 el('span',{class:'tutorial-picture'},el('img',{src:'icons/tutorial.jpg',alt:'',width:640,height:360}),el('span',{class:'tutorial-play'},icon('play'))),
 el('span',{class:'tutorial-text'},el('strong',{},"""+tr('title')+"""),el('span',{},"""+tr('text')+"""),el('span',{class:'tutorial-note'},"""+tr('note')+"""),el('span',{class:'tutorial-watch'},icon('play'),"""+tr('watch')+""")));}
function helpDialog(){const content=""")
rep("const PATHS={","const PATHS={play:'M8 5v14l11-7Z',")
rep("const target=e.target.closest('button,select,input,textarea,summary');if(target===dwellTarget)return;","const target=e.target.closest('button,select,input,textarea,summary,a.tutorial-card');if(target===dwellTarget)return;")
rep("\n.about-logo{height:52px;","""
/* 0.8.2: video tutorial, first of all in the Information window. */
.tutorial-card{position:relative;display:grid;grid-template-columns:minmax(200px,38%) 1fr;margin:0 0 20px;border-radius:14px;overflow:hidden;background:var(--primary);color:var(--primaryText);text-decoration:none;border:2px solid var(--primary)}
.tutorial-picture{position:relative;display:block;min-height:100%}.tutorial-picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:left top}
.tutorial-play{position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:50%;display:grid;place-items:center;background:var(--primary);color:var(--primaryText);border:3px solid var(--primaryText)}
.tutorial-card .icon path{fill:currentColor}.tutorial-play .icon{width:32px;height:32px}
.tutorial-text{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:18px 20px;line-height:1.4}.tutorial-text strong{font-size:24px;line-height:1.2}.tutorial-note{font-size:14px}
.tutorial-watch{display:inline-flex;align-items:center;gap:8px;min-height:48px;margin-top:4px;padding:8px 18px;border-radius:10px;background:var(--primaryText);color:var(--primary);font-weight:700}
.tutorial-card:hover .tutorial-watch{text-decoration:underline}.tutorial-card:focus-visible,.keyboard-input .tutorial-card:focus,.tutorial-card.dwell-active{outline:3px solid var(--focus)!important;outline-offset:3px!important}.tutorial-card.dwell-active:before{background:var(--primaryText)!important;z-index:1}
@media(max-width:620px){.tutorial-card{grid-template-columns:1fr}.tutorial-picture{aspect-ratio:16/7;min-height:0}.tutorial-text{padding:14px 16px}.tutorial-text strong{font-size:21px}.tutorial-watch{align-self:stretch;justify-content:center}}
.about-logo{height:52px;""")

# Interface dictionaries.
i=s.index('const KeryxI18n='); j=s.index('\n',i); line=s[i:j]
start=line.index('{"eu"'); d,end=json.JSONDecoder().raw_decode(line[start:])
for n,l in enumerate(['eu','gl','en','fr']):
    for v in T.values(): assert v[0] not in d[l],v[0]; d[l][v[0]]=v[2+n]
s=s[:i]+line[:start]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+line[start+end:]+s[j:]
open(dst,'w',encoding='utf-8',newline='').write(s)
print('ok')
