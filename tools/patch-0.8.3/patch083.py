# Applies the UTAC Keryx 0.8.3 change to index.html of 0.8.2 (2026-12-23): with the interface in Spanish, the tutorial
# card of the Information window opens the Spanish video (Marc). The other languages keep the Catalan one.
# The picture for Spanish, icons/tutorial-es.jpg, is a frame of the Spanish video and is saved with the app (sw.js).
# Usage: python3 patch083.py index.html index.html.new
import sys, re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8',newline='').read()
def rep(a,b,count=1):
    global s
    n=s.count(a); assert n==count,(a[:90],n); s=s.replace(a,b)

# Version (the changelog comments "/* 0.8.2: ..." keep their number; the date does not change).
s=re.sub(r'(?<!/\* )0\.8\.2(?![:\d])','0.8.3',s)

rep("/* 0.8.2: video tutorial. */\nfunction tutorialCard(){const url='https://youtu.be/MqJ4w0P5j9Y';",
    "/* 0.8.2: video tutorial. 0.8.3: the Spanish interface opens the Spanish video. */\nfunction tutorialCard(){const es=prefs().ui==='es',url=es?'https://youtu.be/J7VXmG5xfKo':'https://youtu.be/MqJ4w0P5j9Y';")
rep("el('img',{src:'icons/tutorial.jpg',alt:''","el('img',{src:es?'icons/tutorial-es.jpg':'icons/tutorial.jpg',alt:''")
rep("'Vídeo en catalán de unos 10 minutos. Se abre en YouTube y necesita conexión.'","'Vídeo en castellano de unos 11 minutos. Se abre en YouTube y necesita conexión.'")
open(dst,'w',encoding='utf-8',newline='').write(s)
print('ok')
