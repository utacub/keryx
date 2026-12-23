# UTAC Keryx 0.8.3

Comunicador alfabètic d’UTAC amb pantalla principal fixa, panell inferior minimitzable i ajustos amb desplaçament vertical. És una aplicació web instal·lable (PWA): s’obre des de https://utacub.github.io/keryx/ i, un cop oberta, funciona sense connexió. No necessita clau d’API: només les veus d’ElevenLabs, opcionals, fan servir la clau del compte de la persona. Les descàrregues de veus i el diccionari de predicció necessiten Internet la primera vegada.

## Aplicació web

- Aplicació: https://utacub.github.io/keryx/ (instal·lable amb el botó de la part superior dreta).
- Des de la 0.7.0 ja no hi ha edició d’un sol fitxer HTML: n’hi ha prou amb la instal·lació PWA (Marc, 8 de novembre de 2026). Les dades de cada navegador són independents; per traslladar frases i ajustos, feu servir Ajustos → Dades → Exportar/Importar còpia.
- Publicació amb GitHub Pages des de la branca `main`, carpeta arrel: `index.html`, `sw.js`, `manifest.webmanifest`, `icons/` i `lex/`. `.nojekyll` evita el processament Jekyll.

## Canvis de la versió 0.8.3

- **Videotutorial en castellà**: amb la interfície en castellà, la targeta de la finestra d’Informació obre el vídeo en castellà (https://youtu.be/J7VXmG5xfKo, uns 11 minuts) i en mostra un fotograma, `icons/tutorial-es.jpg`. Les altres llengües continuen obrint el vídeo en català.
- `sw.js` passa a `keryx-0.8.3`. Pedaç aplicat: `tools/patch-0.8.3/patch083.py`.

## Canvis de la versió 0.8.2

- **Videotutorial**: la finestra d’Informació comença amb una targeta destacada que obre el tutorial de Keryx a YouTube (https://youtu.be/MqJ4w0P5j9Y), en les sis llengües de la interfície. El vídeo és en català.
- La targeta és un enllaç: Keryx no carrega res de YouTube fins que s’obre, i la política de seguretat (CSP) no canvia. La imatge, `icons/tutorial.jpg`, és un fotograma del vídeo i es desa amb l’aplicació.
- Amb punter amb permanència, la targeta també s’activa. Si el navegador bloqueja la finestra nova, un avís ho explica.
- Les traduccions a l’eusquera, el gallec, l’anglès i el francès no les ha revisat cap persona nativa.
- `sw.js` passa a `keryx-0.8.2`. Pedaç aplicat: `tools/patch-0.8.2/patch082.py`.

## Canvis de la versió 0.8.1

Només canvien textos d’ajuda i d’informació; cap funció és diferent.

- **Sense referències a l’HTML local**, retirat a la 0.7.0: l’ajuda de les veus en línia, la finestra de veus per descarregar, l’apartat «Fitxer local» d’Ajustos → Dades (ara «Abans de canviar de navegador») i la finestra d’Informació.
- **Mode privat**: Informació deia que no impedeix enviar el text a les veus en línia. Ara explica que, des de la 0.8.0, per defecte parla una veu del dispositiu.
- **Abast de la versió**: 90 frases d’exemple en sis llengües (des de la 0.7.2) i gravacions de veu pròpies (des de la 0.8.0), que ja no consten com a pendents.
- **Llicències**: s’hi afegeix la dels continguts, CC BY-NC-SA 4.0 (`LICENSE-CONTINGUTS.md`).
- **Ajuda de les veus del sistema, Android**: el motor gratuït de Google té veu en català, i hi ha motors comercials compatibles (Acapela TTS i Vocalizer TTS), sense cap benefici per a Keryx.
- Les traduccions a l’eusquera, el gallec, l’anglès i el francès no les ha revisat cap persona nativa.
- `sw.js` passa a `keryx-0.8.1`. Pedaç aplicat: `tools/patch-0.8.1/patch081.py`.

## Canvis de la versió 0.8.0

- Nou botó «Veus personalitzades» a Ajustos → Veu i llengües, a la dreta de «Veus del sistema». Obre una pàgina d’informació sobre veus pròpies (message banking i voice banking), ElevenLabs, Acapela My-Own-Voice i Apple Personal Voice, amb instruccions per a la persona usuària, els familiars i els professionals, i referències en format APA. La recerca de desembre de 2026 sobre voice banking i ELA s’ha actualitzat amb fonts consultades el 23 de desembre de 2026.
- Veu gravada per frase: a l’editor de frases es pot gravar la frase amb el micròfon (màxim 60 segons) o importar un fitxer d’àudio (màxim 10 MB). Quan Keryx ha de dir exactament aquella frase en aquella llengua, reprodueix la gravació. Les gravacions es desen en aquest navegador (IndexedDB `utac-keryx-custom-voices`), no entren a la còpia del perfil i tenen una còpia pròpia (Veus personalitzades → Còpia de les gravacions, fitxer JSON `utac-keryx-recordings`).
- Veus d’ElevenLabs amb la clau de la persona (decisió de Marc, 23 de desembre de 2026): la clau es desa només en aquest navegador (`localStorage`, fora de les còpies) i només s’envia a `https://api.elevenlabs.io`, afegit a la CSP. Model per defecte Eleven v4 Turbo (alternativa Eleven v4), que admeten català, castellà, eusquera, gallec, anglès i francès. Les veus del compte surten al grup de veus en línia. La velocitat es limita a l’interval que accepta ElevenLabs (0,7–1,2) i el to no s’aplica.
- Si ElevenLabs falla (sense connexió, sense crèdits, clau no vàlida, servei ocupat), el missatge es diu de seguida amb una veu del dispositiu i s’explica el motiu. Les frases desades es guarden com a àudio en aquest dispositiu i es poden preparar per endavant (ElevenLabs → Preparar les frases); després sonen sense connexió i sense gastar crèdits.
- Nou ajust per perfil «En mode privat, parlar amb una veu del dispositiu» (actiu per defecte, decisió de Marc). També s’aplica a les veus en línia del navegador. La lectura de lletres i paraules mentre s’escriu no fa servir mai ElevenLabs.
- Les traduccions a l’eusquera, el gallec, l’anglès i el francès dels textos nous no les ha revisat cap persona nativa. Només s’ha provat amb Chromium i amb respostes d’ElevenLabs simulades: falta una prova amb un compte real i escoltar la pronúncia catalana.
- Pedaç aplicat: `tools/patch-0.8.0/patch080.py` (textos a `tools/patch-0.8.0/texts080.py`).

## Canvis de la versió 0.7.4

- Quan els botons de gestió del missatge són en una columna (a la dreta o a l’esquerra) i la finestra és tan baixa que un botó quedaria per sota de 44 × 44 px (per exemple, una tauleta apaisada amb el teclat de pantalla obert), la columna s’eixampla, fins a la meitat de l’amplada, i els botons es tornen a repartir en més columnes i menys files. Parlar ocupa 2 × 2 caselles si hi cap, i si no, 2 × 1. 44 px és la mida d’objectiu de la WCAG 2.5.5.
- Si els botons ja fan 44 px o més, la disposició no canvia. Quan el teclat es tanca, torna la disposició habitual (o la desada a l’editor de botons, amb el mateix ordre).
- Pedaç aplicat: `tools/patch-0.7.4/patch074.py`.

## Canvis de la versió 0.7.3

- Als mòbils (pantalla tàctil amb el costat curt de 600 px o menys), els botons de gestió del missatge surten per defecte a sota del missatge. Tauletes i ordinadors els mantenen a la dreta.
- Els perfils que ja existien en un mòbil passen una sola vegada a la posició de sota. Després, la posició triada a Opcions es respecta.
- Pedaç aplicat: `tools/patch-0.7.3/patch073.py`.

## Canvis de la versió 0.7.2

Correccions de l’auditoria final abans de publicar (8 de novembre de 2026).

- **Frases inicials en sis llengües.** Les 90 frases d’exemple, les respostes ràpides i les 15 carpetes tenen ara text en basc, gallec, anglès i francès (abans només en català i castellà, i en aquestes quatre llengües les carpetes sortien buides). Traduccions a `tools/patch-0.7.2/phrases.tsv`; en francès es fa servir «vous» amb les persones desconegudes. La frase «Prefereixo parlar en català» s’adapta a la llengua pròpia de cada versió. Cal una revisió nativa del basc i del gallec.
- Els perfils desats abans reben aquests textos a les frases i carpetes inicials que conserven el text català original; les que s’han editat no es toquen. També en importar una còpia.
- **Primera obertura en la llengua del navegador.** Si el navegador està en basc, gallec, castellà, anglès o francès, Keryx s’obre en aquesta llengua (interfície, missatge i nom del perfil). Si no coincideix amb cap de les sis, en català. No canvia res als perfils que ja existeixen.
- **Predicció: les tecles F ja no arriben al navegador.** Si una tecla F assignada a una proposta (per defecte F1–F5) es prem quan aquella proposta no es mostra, ara no fa res. Abans, amb 3 propostes visibles, F4 i F5 passaven al navegador: F5 recarregava la pàgina i es perdia el missatge; F1 obria l’ajuda del navegador i F3, la cerca.
- **Capçalera als mòbils.** El logotip s’ajusta a l’amplada de la finestra i els botons sempre hi caben. Abans el botó Instal·lar quedava tallat a 412 px (molts mòbils Android), a 352–356 px i a 300–312 px.
- **Noms accessibles.** Els botons Amagar panell i Mostrar panell es diuen igual que el text que es veu, i el botó d’idioma inclou el codi visible (CA, ES…) al final del nom, perquè el control per veu els trobi (WCAG 2.5.3).
- **Traducció.** A Informació, «Claude (0.6.1 i posteriors)» es tradueix en basc, gallec, anglès i francès.
- **Service worker.** La instal·lació demana els fitxers sense passar per la memòria cau HTTP del navegador, i cada visita amb connexió actualitza les dues còpies desades de la pàgina (`./` i `./index.html`). `sw.js` passa a `keryx-0.7.2`.
- Pedaç: `tools/patch-0.7.2/patch072.py` sobre l’`index.html` de la 0.7.1.

## Canvis de la versió 0.7.1

- **Silenci i Mode privat a la graella de botons principals.** Surten del peu de pàgina i passen a la graella de gestió del missatge, com a botons d’icona (amb cartell en passar-hi el ratolí). Quan estan activats es veuen amb fons ple. A la graella lateral ocupen la sisena fila; a la de sota, la segona fila; i a les pantalles estretes, la columna de la dreta. Es poden moure, redimensionar o amagar amb l’editor de botons.
- **Silenci amb l’icona d’altaveu desactivat**, sempre (abans mostrava l’altaveu normal quan no estava activat).
- Les disposicions de botons desades abans hi afegeixen els dos botons a les primeres caselles lliures. Si no hi caben, o si s’amaguen a l’editor, es queden al peu de pàgina perquè sempre es puguin fer servir.
- `sw.js` passa a `keryx-0.7.1`. Pedaç: `tools/patch-0.7.1/patch071.py` sobre l’`index.html` de la 0.7.0.

## Canvis de la versió 0.7.0

- **Predicció de text amb teclat físic**, a Ajustos → Accés, desactivada per defecte. Sota el missatge apareixen fins a 5 propostes numerades (3 per defecte): completa la paraula que s’escriu i, després d’un espai o d’un article apostrofat (l’, d’), proposa la paraula següent. Tab insereix la primera i F1–F5 cadascuna, d’una sola pulsació i amb un espai darrere; un signe de puntuació escrit tot seguit ocupa el lloc d’aquest espai. Esc amaga les propostes fins que es torna a escriure. Les tecles es poden canviar i no poden coincidir amb les dreceres del perfil.
- Per defecte només es mostra mentre s’escriu amb un teclat físic (els teclats en pantalla del sistema ja tenen predicció); l’opció «Sempre» la mostra també amb el teclat en pantalla.
- **Aprèn de la persona**: compta paraules, parelles i tríades dels missatges que es fan parlar, amb un oblit lent perquè pesi més l’ús recent. No aprèn en mode privat. Una paraula que no és al diccionari es proposa després de dos usos. Es desa per perfil i llengua a `utac.keryx.predict.v1` (aquest dispositiu); «Paraules apreses» permet oblidar-ne o tornar-les a proposar, i «Esborrar el que ha après» ho buida. Les frases desades també alimenten les propostes.
- **Sis llengües**: diccionaris a `lex/<llengua>.json`, generats amb `tools/lexicon/build_lexicon.py`. Català, castellà, anglès i francès: freqüències de wordfreq 3.1 (CC BY-SA 4.0) i parelles de paraules dels arbres sintàctics Universal Dependencies (AnCora, CC BY 4.0; English-EWT, French-Rhapsodie i French-ParisStories, CC BY-SA 4.0). Basc i gallec: freqüències de FrequencyWords 2018 (OpenSubtitles, CC BY-SA 4.0), sense parelles de paraules, perquè no hi ha cap corpus compatible de llicència lliure (els d’UD són no comercials); la paraula següent s’hi proposa a mesura que aprèn.
- Estalvi de tecles mesurat amb frases que el model no ha vist (100 frases de prova UD, 3 propostes): català 44 %, castellà 40 %, anglès 43 %, francès 40 %, gallec 29 % (sense aprenentatge); el català puja al 47 % mentre aprèn de les mateixes 150 frases a mesura que s’escriuen. Uns 0,6 ms per tecla. Mesura: `tools/lexicon/keystroke_savings.js`.
- Substitueix l’antiga opció «Completar paraules del meu banc de frases» d’Ajustos → Escriptura. Les abreviatures personals continuen igual.
- Informació: fonts i llicències dels diccionaris i referències noves; s’ha tret l’enllaç a l’HTML portàtil. Manual de teclat: apartat 9, Predicció de text.
- `sw.js` passa a `keryx-0.7.0` i desa els diccionaris `lex/` la primera vegada que es descarreguen. La política de seguretat (CSP) permet `connect-src 'self'`.
- Pedaç: `tools/patch-0.7.0/patch070.py` sobre l’`index.html` de la 0.6.14 (motor a `tools/patch-0.7.0/predict.js`, traduccions a `translations.json`).

## Canvis de la versió 0.6.14

- A la finestra d’Informació s’ha tret el paràgraf «Identitat gràfica…», i la frase «Identitat gràfica aprovada…» del text de llicència, en totes les llengües. L’app ja no mostra cap nom personal com a autor de la identitat gràfica.
- **Cartells en passar el ratolí.** Tots els botons que només mostren una icona (o un símbol com ☆ o ✎) fan aparèixer, en deixar-hi el ratolí un moment, un cartell amb el que fan («Parlar», «Més eines», «Afegir a favorits: …»). Només amb ratolí; amb el tacte no surt.
- **Botons del missatge a la dreta per defecte.** Els perfils nous els tenen a la dreta del missatge; els perfils que encara els tenien a sota (l’opció per defecte d’abans) hi passen una vegada. Es pot tornar a triar «A sota» a Ajustos → Pantalla i es manté.
- `sw.js` passa a `keryx-0.6.14`. Pedaç: `tools/patch-0.6.14/patch0614.py` sobre l’HTML de la 0.6.13.

## Canvis de la versió 0.6.13

- El botó principal «Més eines» porta una icona d’eines (clau anglesa) en comptes del llapis d’edició.
- `sw.js` passa a `keryx-0.6.13`. Pedaç: `tools/patch-0.6.13/patch0613.py` sobre l’HTML de la 0.6.12.

## Canvis de la versió 0.6.12

- **Carpetes a Documents**, com a Frases: la pestanya s’obre al nivell superior, amb carpetes (fins a tres nivells) i documents. Botons Amunt, Editar, Document nou, Nova carpeta i Importar .txt; ruta de carpetes a sota. Els documents nous i els importats van a la carpeta oberta.
- **Mode d’edició igual que a Frases**: en mode d’edició, tocar una carpeta permet canviar-ne el nom, moure-la o eliminar-la (el contingut passa a la carpeta superior), i tocar un document permet canviar-ne el títol, la carpeta i l’ordre, obrir-lo o eliminar-lo.
- **Editor de documents en una finestra gran**: el document s’escriu en una finestra que ocupa gairebé tota la pantalla, amb el títol a dalt, el text a l’esquerra i els botons (Parlar, Aturar, Mostrar, Al missatge, Exportar .txt, Eliminar, Tancar) a la dreta. Al mòbil, els botons queden a sota. Es desa sol mentre s’escriu i en tancar.
- **Les carpetes es veuen com a carpetes**, a Frases i a Documents: la cel·la té forma de carpeta, amb una pestanya a dalt i una vora més gruixuda, i ja no porta la icona de carpeta.
- **Botons de mida del panell amb icona de lupa** (− i +), just al costat d’«Amagar panell».
- Les carpetes de documents es desen per perfil a `utac.keryx.docfolders.v1`. `sw.js` passa a `keryx-0.6.12`. Pedaç: `tools/patch-0.6.12/patch0612.py` sobre l’HTML de la 0.6.11.

## Canvis de la versió 0.6.11

- **Sense «Editar carpeta» a la barra de la carpeta.** Amb els botons d’edició de cada pestanya ja no cal: una carpeta s’edita des de la carpeta superior, amb el mode d’edició i el llapis de la carpeta (Marc, 8 de novembre de 2026).
- `sw.js` passa a `keryx-0.6.11`. Pedaç: `tools/patch-0.6.11/patch0611.py` sobre l’HTML de la 0.6.10.

## Canvis de la versió 0.6.10

- **Desplaçament per defecte.** Les fitxes dels panells (Respostes, Frases, Favorits, Historial i Documents) es desplacen per defecte. L’opció es desa amb una clau nova (`panelScroll`), de manera que tots els perfils, també els que ja tenien la 0.6.9, comencen amb desplaçament; a Ajustos → Accés es pot tornar a les pàgines fixes (Marc, 8 de novembre de 2026).
- **Botó Amunt.** Dins d’una carpeta, Amunt és a la mateixa fila que la cerca, Editar, Nova frase i Nova carpeta, i té la mateixa alçada.
- **Mida dels elements del panell.** Amb el panell desplegat, a la dreta de les pestanyes i abans d’«Amagar panell», els botons A− i A+ fan més petit o més gran tot el contingut del panell, del 70 % al 160 %, en passos del 10 %. La mida es desa a cada perfil (`panelScale`). Als mòbils de 480 px o menys, les pestanyes mostren només la icona perquè hi càpiguen els dos botons.
- **Editar igual a totes les pestanyes.** Els botons d’edició porten un llapis i diuen què editen: «Editar respostes» (abans «Personalitzar»), «Editar favorits», «Editar carpetes» al nivell superior de Frases i «Editar frases» o «Editar frases i carpetes» dins d’una carpeta («Editar» a les pantalles estretes). Amb el mode actiu, el botó passa a «Acabar edició» amb fons ple, i una franja explica que tocar un element l’obre per canviar-lo, moure’l o eliminar-lo (Marc, 8 de novembre de 2026).
- `sw.js` passa a `keryx-0.6.10`.

La 0.6.10 s’obté aplicant `tools/patch-0.6.10/patch0610.py` sobre l’HTML de la 0.6.9.

Validació (8 de novembre de 2026), Chromium amb Playwright, a 1280×800 i en un iPhone 13 emulat: un perfil desat amb `listMode: pages` s’obre amb desplaçament; Amunt fa la mateixa alçada que els altres botons de la fila; A+ tres vegades porta el panell al 130 % sense sortir del seu espai ni causar desplaçament horitzontal; A− no baixa del 70 %. Sense errors de JavaScript.

## Canvis de la versió 0.6.9

- **Carpetes de frases.** En entrar a Frases es veu el nivell superior, amb les carpetes (les antigues categories) i el nombre de frases de cadascuna. En obrir una carpeta es veuen les seves subcarpetes i les seves frases com fins ara. Una barra mostra on ets («Frases › Carpeta › Subcarpeta») amb els botons Amunt i Editar carpeta. Es poden crear carpetes fins a tres nivells (Marc, 8 de novembre de 2026).
- **Gestió de carpetes i frases.** Botons «Nova frase» (es desa a la carpeta oberta), «Nova carpeta» (fins al tercer nivell) i «Editar». En mode d’edició, cada carpeta té el llapis per canviar-ne el nom, moure-la dins d’una altra, ordenar-la, amagar-la o eliminar-la (el contingut passa a la carpeta superior). A l’editor de frases, «Categoria» passa a ser «Carpeta», amb el camí complet.
- **Sense desplegable ni botó Categories.** La cerca busca a totes les carpetes visibles. Les carpetes amagades (i el que contenen) no surten al panell ni a la cerca; en mode d’edició es veuen amb vora discontínua per poder-les tornar a mostrar.
- **Fitxes amb pàgines fixes o amb desplaçament.** Nova opció a Ajustos → Accés, «Fitxes dels panells»: «Pàgines fixes, sense desplaçament» (com fins ara) o «Llista amb desplaçament (scroll)», per a Respostes, Frases, Favorits, Historial i Documents.
- **Graella de botons 3 × 6 amb Desar i Més.** La graella lateral passa de 2 × 6 a 3 × 6, i el grup principal inclou ara Desar frase i Més eines, que surten de l’espai d’escriptura. A sota del missatge hi ha 10 botons a la graella de 12 × 2. Les disposicions desades abans conserven els seus botons, i Desar i Més s’hi col·loquen al primer lloc lliure.
- Les còpies de seguretat desen la carpeta superior de cada carpeta (`parent`); en importar, si una carpeta no existeix, fa un cicle o passa de tres nivells, va al nivell superior.
- `sw.js` passa a `keryx-0.6.9`.

La 0.6.9 s’obté aplicant `tools/patch-0.6.9/patch069.py` sobre l’HTML de la 0.6.8.

Validació (8 de novembre de 2026), Chromium amb Playwright: el nivell superior mostra les carpetes; s’han creat dues subcarpetes i una frase al tercer nivell, i es conserven després de recarregar; al tercer nivell ja no surt «Nova carpeta»; Amunt i la cerca funcionen; amb desplaçament, el paginador s’amaga i la graella es desplaça; la graella lateral és de 3 × 6 amb 10 botons; una disposició 2 × 6 desada abans manté els botons i hi afegeix Desar i Més; en un iPhone 13 emulat no hi ha desplaçament horitzontal. Sense errors de JavaScript.

## Canvis de la versió 0.6.8

- **Sense commutadors.** S’han tret l’escombratge amb un i amb dos commutadors i totes les opcions que hi anaven lligades: ordre i interval d’escombratge, tecles de seleccionar i d’avançar, el ressaltat i l’avís de tecles reservades a les dreceres. Els mètodes d’accés són ara «Tacte, ratolí o teclat físic» i «Punter amb permanència». Els perfils que tenien un escombratge desat passen a l’accés directe (Marc, 8 de novembre de 2026).
- **Sense teclat en pantalla propi.** S’han tret la pestanya Teclat del panell, el teclat dels panells emergents (i el botó Teclat del peu) i les opcions «Fer servir el teclat de pantalla propi» i «Disposició del teclat propi». Keryx no posa mai `inputmode="none"`: el missatge i tots els camps reben sempre el teclat físic connectat o el teclat en pantalla del sistema operatiu, amb la seva distribució, accents, tecles mortes i AltGr (Marc, 8 de novembre de 2026).
- **Qualsevol teclat escriu al missatge.** Si el focus és en un botó de la pantalla principal i es prem una tecla de caràcter (també des d’un teclat en pantalla del sistema que enviï tecles), el missatge recupera el focus i hi entra el caràcter. Espai i Intro continuen activant botons; els panells emergents, els menús i les llistes mantenen les seves tecles. Després d’una acció, el cursor torna al missatge també en mode de permanència. Ctrl+Z i Ctrl+Y no es confonen amb AltGr.
- **Manual d’accés amb teclat a Ajustos → Accés.** El manual ja no és a la Informació: ara és al final de l’apartat Accés dels ajustos. El botó «Manual de teclat» de les dreceres porta a aquest punt. L’apartat 3 enumera les pestanyes actuals i l’apartat 8 explica l’ús de qualsevol teclat.
- **Informació.** «Origen i institucions» va ara just a sota de «Per què es diu Keryx». Els textos de la idea, de com començar i de l’abast ja no parlen de commutadors ni de teclat propi. Els textos nous es tradueixen a l’èuscar, el gallec, l’anglès i el francès.
- `sw.js` passa a `keryx-0.6.8`.

La 0.6.8 s’obté aplicant `tools/patch-0.6.8/patch068.py` sobre l’HTML de la 0.6.7 (commit `5bb9f49`).

Validació (8 de novembre de 2026), Chromium amb Playwright: el panell té cinc pestanyes (Respostes, Favorits, Frases, Historial, Documents); el missatge té `inputmode="text"`; amb el focus al botó Ajustos, escriure «Hola, àé ç» ho posa al missatge; Espai sobre Informació l’obre; un perfil desat amb `access: scan1` i `keyboard: true` s’obre en accés directe; la permanència obre els ajustos i Esc la pausa; «Manual de teclat» porta al manual al final d’Accés; a la Informació l’ordre és La idea, Per què es diu Keryx, Origen i institucions, Com començar; textos nous comprovats en català, castellà, èuscar, gallec, anglès i francès; en un iPhone 13 emulat el missatge rep el focus amb `inputmode="text"`. Sense errors de JavaScript.

## Canvis de la versió 0.6.7

- **Documents més estrets.** A la pestanya Documents, cada fila ocupa uns 44 px en lloc de 70, i a cada pàgina se'n veuen com a mínim quatre (fins a deu si hi caben). Als mòbils i a les pantalles baixes s'amaga el text explicatiu de la barra, i a les files només hi queden el títol i el botó Parlar amb la icona. La data i les paraules es continuen veient a les pantalles amples (Marc, 7 de novembre de 2026).
- `sw.js` passa a `keryx-0.6.7`.

La 0.6.7 s'obté aplicant `tools/patch-0.6.7/patch067.py` sobre l'HTML de la 0.6.6 (commit `832b32c`).

Validació (7 de novembre de 2026), Chromium amb Playwright i nou documents de prova: a 1280×800 se'n veuen 4 per pàgina, a 390×844 5, a 320×568 4, a 740×360 4 i a 768×1024 6. Cap fila surt de la llista, no hi ha desplaçament de la pàgina i no hi ha errors de JavaScript.

## Canvis de la versió 0.6.6

- **Parlar ja no ha de ser el botó més gran.** En editar la disposició dels botons, Parlar ha de continuar sent visible, però ja pot tenir qualsevol mida, com els altres (decisió de Marc, 7 de novembre de 2026).
- **Botons només amb icona.** Els botons del grup principal (Parlar, Aturar, Mostrar, Esborrar paraula, Esborrar-ho tot, Desfer, Refer i Nou missatge) mostren només la icona. El nom es manté com a nom accessible i com a indicació en passar-hi el ratolí.
- **Desfer i Refer al grup de botons.** Desfer i Refer són ara botons del grup principal, que es poden col·locar, redimensionar i amagar a l’editor de botons com els altres, i ja no surten a sota del camp del missatge. La graella lateral passa de 2 × 5 a 2 × 6. A la posició inferior, en pantalles de menys de 700 px d’amplada i sense disposició desada, els botons es reparteixen en dues files perquè no quedin massa estrets.
- **Pestanya Documents.** Nova pestanya del panell per preparar textos llargs de text pla abans de dir-los. Permet crear, obrir, reanomenar, editar (es desa automàticament), eliminar, importar fitxers `.txt` i exportar-los. Des d’un document es pot parlar tot el text o només la selecció, mostrar-lo a pantalla completa o portar-lo al missatge. Els documents es desen en aquest navegador, separats per perfil (fins a 200 documents de 200.000 caràcters).
- **Per què es diu Keryx.** La cita de Confederación ASPACE (2014) se substitueix per BJ Adaptaciones (2007), «BJ Hermes en el SIMO 2007», a El blog de Qinera, i la frase final diu ara: «Keryx és doncs, d’alguna manera, hereu d’aquests i altres programaris, i en vol continuar la tasca ajudant a lliurar el missatge per la persona que no el pot expressar amb la parla.» Es tradueix a les altres cinc llengües (Marc, 7 de novembre de 2026).
- `sw.js` passa a `keryx-0.6.6`.

La 0.6.6 s’obté aplicant `tools/patch-0.6.6/patch066.py` sobre l’HTML de la 0.6.5 (commit `5882800`).

Validació (7 de novembre de 2026), Chromium amb Playwright: amb els botons a baix, a l’esquerra i a la dreta, a 1280×800, 768×1024, 390×844 i 740×360, tots els botons (també Desfer i Refer) són al grup, sense text visible i sense desplaçament de la pàgina. Les sis pestanyes caben en una fila a 320, 390, 740 i 1280 px. A Documents: crear, editar, desar automàticament, portar al missatge, tornar a la llista i conservar-lo després de recarregar funcionen, i no hi ha errors de JavaScript.

## Canvis de la versió 0.6.5

- **Sense finestra de primera vegada.** La finestra «Comencem amb Keryx» ja no s’obre en entrar per primer cop: Keryx comença directament a la pantalla principal, en català, amb accés directe (tacte, ratolí o teclat). La llengua es canvia amb el botó de la capçalera, i l’accés i la veu, a Ajustos (decisió de Marc, 7 de novembre de 2026).
- **Versió al costat del logo.** La versió apareix en petit a la dreta del logo («v. 0.6.5»), alineada per sota amb la línia de base de la paraula Keryx (al 65,2 % de l’alçada del logo, mesurat sobre l’SVG de marca). La caixa del logo s’ajusta ara al dibuix, i als mòbils de 400 px o menys el logo i els espais de la capçalera s’estrenyen una mica perquè tot hi càpiga fins a 320 px.
- **Botons de la capçalera.** «Instal·lar» mostra només la icona, amb la mida dels altres botons d’icona; el text queda com a nom accessible. «Informació» té ara aspecte de botó, com «Ajustos» (decisions de Marc, 7 de novembre de 2026).
- **Crèdits i llicències a la Informació.** Tots els crèdits i llicències són ara a la finestra d’Informació, amb l’estructura de «Sobre LECAA Docs» (`utacub/lecaa_docs`, `src/about.ts`, commit `c1f870a`): logotip, la idea, per què es diu Keryx, l’ajuda d’ús, versió portàtil (a la web), origen i institucions amb els cinc logotips (UTAC, Universitat de Barcelona, Fundació Bosch i Gimpera, Departament d’Educació i Formació Professional, Departament de Drets Socials i Inclusió, presos de LECAA Docs a `tools/patch-0.6.5/logos/`), eines i recursos, llicències (amb el text complet de la GPL i la MIT d’ONNX Runtime i la llicència de cada veu), referències i versió. La finestra separada «Llicències del codi i les veus» desapareix. També es treuen «UTAC · Universitat de Barcelona» del peu i «Prototip local · versió» de la barra de la conversa; la versió es veu al costat del logo. El text és a `tools/patch-0.6.5/about_section.py`.
- **Per què es diu Keryx.** La finestra d’Informació té un apartat breu, en les sis llengües, sobre l’origen del nom: el grec κῆρυξ (kēryx, «herald»), Hermes com a patró dels heralds, el personatge mític Kēryx (Ceryx, Kèrix), fill d’Hermes segons Pausànies (1.38.3), i el lligam amb BJ Hermes i Hermes Mobile: l’app, com l’herald, lliura el missatge per la persona que no el pot dir parlant. Les fonts (Britannica Editors, s. d.; Confederación ASPACE, 2014; Theoi Project, s. d.) són les de la secció 1.1 del document de planificació i s’han afegit a les referències. El text és a `tools/patch-0.6.5/name_section.py`.
- **Revisió del català.** S’ha revisat tot el text en català que es veu a Keryx (botons, avisos, ajustos, ajuda, informació i frases). Correccions:
  - la tecla de majúscules s’anomena «Maj», no «Majús»;
  - la llista de pendents ja no inclou la instal·lació PWA, que ja està feta;
  - s’han completat frases a què faltava un complement o un article («Fes més petit un altre botó o amaga’l», «la veu del navegador», «quan torni a obrir Keryx», «els sis idiomes», «una còpia de Keryx»);
  - «la seva cantonada» passa a «arrossega’n la cantonada», i la lectura de frases es descriu com «en escriure un punt, un interrogant o una exclamació, o en prémer Intro»;
  - als crèdits, «logotip de Keryx i logotip original d’UTAC, aportats per Marc Coronas» i «GPL-3.0 o posterior».

  Com que el text català és també la clau de les traduccions, cada canvi s’aplica igualment als diccionaris basc, gallec, anglès i francès. El quadre «Aplicació instal·lada» que mostra Windows en instal·lar Keryx amb Edge (amb el botó «No ho permetes») és del sistema i no es pot canviar des de l’aplicació.
- `sw.js` passa a `keryx-0.6.5`.

La 0.6.5 s’obté aplicant `tools/patch-0.6.5/patch065.py` sobre l’HTML de la 0.6.4 (commit `9cfeff4`).

Validació (7 de novembre de 2026), Chromium amb Playwright i un navegador sense dades: a 1280×800 i 390×844 no s’obre cap finestra ni en la primera visita ni en recarregar, i no hi ha errors de JavaScript. La capçalera no es desborda a 320, 340, 360, 390, 768 i 1280 px d’amplada, ni a 740×360, i tots els botons queden dins la pantalla.

## Canvis de la versió 0.6.4

- **Aplicació instal·lable (PWA).** La web té ara un manifest (`manifest.webmanifest`), les icones del kit de marca (`icons/`: 192 i 512 px, versions maskable i icona d’Apple de 180 px) i un service worker (`sw.js`). Un cop oberta, Keryx funciona sense connexió: la pàgina es demana primer a la xarxa, de manera que una versió nova s’aplica en tornar a obrir amb connexió, i sense connexió es fa servir la còpia desada. El service worker no intervé en les descàrregues de veus ni en altres llocs.
- **Botó «Instal·lar» a dalt a la dreta.** Als navegadors que ho permeten (Chrome, Edge, Samsung Internet…), obre el diàleg d’instal·lació del navegador. A l’iPhone i l’iPad explica com fer-ho amb Safari (Comparteix → Afegeix a la pantalla d’inici), perquè Safari no permet que una web obri aquest diàleg. Als altres navegadors indica on és l’opció al menú. Si l’HTML s’ha obert des de l’ordinador, explica que cal obrir-lo des de la web. El botó desapareix quan Keryx funciona instal·lat. En pantalles de 1000 px o menys només mostra la icona.
- La política de seguretat de contingut admet ara el manifest, les icones i el service worker del mateix origen (`manifest-src 'self'`, `img-src 'self'`, `worker-src 'self'`).
- En publicar una versió nova cal canviar `VERSION` a `sw.js`, perquè els dispositius instal·lats descartin la còpia anterior.

La 0.6.4 s’obté aplicant `tools/patch-0.6.4/patch064.py` sobre l’HTML de la 0.6.3 (commit `e338cc4`).

Validació (7 de novembre de 2026), Chromium amb Playwright servint la carpeta per HTTP local: el service worker s’activa; Chromium no troba errors al manifest ni cap motiu que impedeixi la instal·lació; en recarregar sense connexió l’aplicació s’obre igualment; la capçalera hi cap sense desbordar-se a 320, 360 i 390 px d’amplada; les proves de pantalla fixa de la 0.6.2 continuen passant. No s’ha provat la instal·lació real en Android, iOS ni escriptori.

## Canvis de la versió 0.6.3

- **Arrossegar a l’editor dels botons principals.** Un botó es mou arrossegant-lo dins la graella, i canvia de mida arrossegant la cantonada inferior dreta del botó seleccionat. Si es deixa anar sobre un botó de la mateixa mida, s’intercanvien. Mentre s’arrossega, la graella mostra on quedarà; si la posició no és vàlida (solapament, fora de la graella o un botó tan gran com Parlar), el botó es marca amb un contorn discontinu i en deixar-lo anar torna on era, amb el motiu escrit a sota.
- **Sense botons de control.** Els botons Esquerra, Dreta, Amunt, Avall, Més ample… de la 0.6.2 s’han tret: l’editor està pensat per a pantalla tàctil i ratolí, i qui fa servir un altre accés no necessita editar la disposició (decisió de Marc, 7 de novembre de 2026). Tocar un botó i després una casella buida encara el porta allà, que és l’alternativa d’un sol toc per moure; canviar la mida només es pot fer arrossegant (W3C, 2023, criteri 2.5.7).

La 0.6.3 s’obté aplicant `tools/patch-0.6.3/patch063.py` sobre l’HTML de la 0.6.2 (commit `8e2b93d`):

```
python3 tools/patch-0.6.3/patch063.py UTAC_Keryx_v0.6.2_local.html UTAC_Keryx_v0.6.3_local.html
```

Validació (7 de novembre de 2026), Chromium amb Playwright a 1280 × 800 i 390 × 844: arrossegar Aturar sobre Mostrar els intercanvia; arrossegar la cantonada canvia la mida; una mida que solaparia un altre botó es rebutja amb el motiu; sense errors de JavaScript. No s’ha provat en dispositius tàctils reals.

## Canvis de la versió 0.6.2

- **Botons principals.** El grup Parlar, Aturar, Mostrar i Nou missatge incorpora «Esborrar paraula», que abans era un botó petit sota el missatge i se n’ha tret, i un botó nou, «Esborrar-ho tot» (paperera). «Esborrar-ho tot» buida el missatge; Desfer el recupera.
- **Posició dels botons principals.** Nova opció a Ajustos → Pantalla: els botons poden anar sota el missatge (com fins ara), en una columna a l’esquerra o en una columna a la dreta. En columna, Aturar i Mostrar, i Esborrar paraula i Esborrar-ho tot, comparteixen fila a mitja amplada; en columnes estretes, aquests quatre només mostren la icona, i el nom continua disponible per als lectors de pantalla. Sota el missatge, en mòbils en vertical, els botons ocupen dues files. En columna, el missatge guanya alçada.
- **Edició dels botons principals** (Ajustos → Pantalla). Una graella de 2 × 5 per a la columna lateral i una de 12 × 2 per a sota el missatge. Cada persona pot seleccionar un botó i moure’l, fer-lo més ample, estret, alt o baix, portar-lo a una casella buida, i triar quins botons es mostren. Els controls són botons, no arrossegament, perquè l’editor també es pugui fer servir amb teclat, escombratge o permanència. Moure un botó cap a un altre de la mateixa mida els intercanvia. Parlar sempre és visible i l’editor no deixa que cap altre botó l’iguali o el superi en superfície. Sense una disposició desada, s’usa la disposició per defecte, que s’adapta a la pantalla; si la personalitzada coincideix amb la inicial, no es desa. Les disposicions es desen al perfil i es validen en importar una còpia.
- **Parlar sempre és el botó més gran**, en totes les posicions i mides. En finestres baixes en horitzontal amb el panell obert, Parlar ocupa tota la primera fila (abans, una quarta part).
- **El marc de focus segueix el tema.** El contorn del camp actiu (per exemple, el missatge mentre s’escriu) i el ressaltat d’escombratge i permanència prenen el color principal del tema, en lloc d’un blau fix. Sobre els botons plens del color principal, el contorn pren el color del text del botó perquè es continuï veient. El contrast del color principal amb el fons és d’almenys 4,74:1 en els 33 temes, per sobre del mínim de 3:1 per a components de la interfície (W3C, 2023, criteri 1.4.11).
- **La finestra d’Informació es desplaça** en lloc de dividir-se en pàgines, com els ajustos. També el manual d’accés amb teclat i les llicències que s’hi obren.
- Textos nous en els sis idiomes; les traduccions a euskera, gallec, anglès i francès no han estat revisades per parlants nadius.

La 0.6.2 s’obté aplicant `tools/patch-0.6.2/patch062.py` sobre l’HTML de la 0.6.1 (commit `c85ac75`):

```
python3 tools/patch-0.6.2/patch062.py UTAC_Keryx_v0.6.1_local.html UTAC_Keryx_v0.6.2_local.html
```

### Validació de la 0.6.2 (7 de novembre de 2026)

Chromium amb Playwright a 1280 × 800, 640 × 400, 768 × 1024, 390 × 844, 360 × 640 i 740 × 360, amb les tres posicions dels botons: el document no es desplaça, cap botó principal no queda tallat, Parlar té més superfície que cada un dels altres cinc i no hi ha errors de JavaScript. Esborrar paraula i Esborrar-ho tot mantenen el cursor al missatge, i Desfer recupera el text esborrat. A l’editor s’ha comprovat l’intercanvi de botons, el bloqueig de solapaments i de botons que no hi caben, la regla de Parlar i que la disposició es manté després de recarregar; amb disposicions personalitzades, cap botó no queda tallat a 1280 × 800, 390 × 844, 740 × 360 i 360 × 640. L’opció es desa i es recupera en tornar a carregar. S’ha comprovat el marc de focus amb els temes Clar, Fosc, Rosa i Alt contrast, i que la finestra d’Informació té una sola pàgina amb desplaçament. Límits: no s’ha provat en dispositius reals ni amb lectors de pantalla.

W3C. (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/

## Canvis de la versió 0.6.1

- **Pantalla fixa també amb el text ampliat.** En finestres baixes en horitzontal (mòbil de costat, o text al 200 % en un portàtil), el missatge queda a l’esquerra i el panell a la dreta. En finestres de menys de 520 px d’alçada, els botons del peu passen a la fila superior i cap botó no queda tallat.
- **Missatge llarg.** El quadre del missatge no creix: la lletra es redueix fins a 20 px perquè el text hi càpiga sencer. Si encara no hi cap, apareixen els botons «Línia amunt» i «Línia avall».
- **Més frases per pàgina en pantalles petites.** Dues columnes a partir de 260 px d’amplada i targetes més baixes; en mòbils, els botons Silenci i Mode privat pugen a la fila superior. A 360 × 640 hi caben 4 frases per pàgina (abans, 1); a 390 × 844, 10. Les respostes ràpides també es paginen quan no hi caben.
- **Panell inferior.** La barra tancada és clara, com l’oberta, i té la mateixa alçada. El botó d’amagar i mostrar té sempre la mateixa mida i és a l’extrem dret, de color verd fosc amb el text o la icona en blanc («Amagar panell» / «Mostrar panell» en pantalles amples; només la icona en pantalles de 1000 px d’amplada o menys).
- **Teclat físic.** El panell comença amagat quan hi ha un teclat físic. Cap API web no informa de si n’hi ha un, i per això s’usen dos indicis: un ratolí o un trackpad com a punter principal, o pulsacions reals al missatge sense un teclat de pantalla que ocupi part de la finestra. Si la persona torna a obrir o tancar el panell, l’app respecta aquesta tria durant la sessió. Amb escombratge o permanència, el panell no s’amaga.
- Textos nous en els sis idiomes; les traduccions a euskera, gallec, anglès i francès no han estat revisades per parlants nadius.

### Com s’ha fet la 0.6.1

Aquest repositori encara no conté les fonts de construcció (`build.py`, `src/`, proves) que descriuen les seccions següents. La 0.6.1 s’ha obtingut aplicant `tools/patch-0.6.1/patch061.py` sobre l’HTML construït de la 0.6.0, i el resultat és reproduïble:

```
python3 tools/patch-0.6.1/patch061.py UTAC_Keryx_v0.6.0_local.html UTAC_Keryx_v0.6.1_local.html
```

Quan les fonts s’afegeixin al repositori, aquests canvis s’hi han de portar.

### Validació de la 0.6.1 (7 de novembre de 2026)

Chromium amb Playwright, obrint el fitxer local, a 1280 × 800, 640 × 400 (equivalent a 1280 × 800 amb text al 200 %), 768 × 1024, 390 × 844, 360 × 640 i 740 × 360, amb un missatge de 274 caràcters i les vistes Respostes, Frases i Teclat: el document no es desplaça, cap panell de conversa no té desplaçament i no hi ha errors de JavaScript. S’ha comprovat que el panell s’amaga en escriure amb tecles reals en un dispositiu tàctil emulat, que el teclat de pantalla no l’amaga i que, després de tornar-lo a obrir, no s’amaga de nou. Límits: no s’ha provat en dispositius reals ni amb teclats Bluetooth, ni amb lectors de pantalla; amb text al 200 %, algunes tecles del teclat de pantalla fan una mica menys de 24 px d’amplada; el missatge que no hi cap pot mostrar una línia tallada a la part superior.

## Canvis de la versió 0.6.0

- El panell inferior es recull en una franja de 40 px. El missatge ocupa l’espai alliberat; la franja permet tornar al mateix apartat. Es pot accionar amb ratolí, tacte, teclat i els modes d’accés de l’aplicació.
- Camp de missatge buit, sense text de suggeriment. Els esborranys desats es conserven.
- Normalització de majúscules idèntica a `forSpeech` de LECAA Docs abans d’enviar paraules o missatges a qualsevol motor de veu. El text visible i desat es conserva. Els noms de les lletres es tracten de manera literal.
- Tots els ajustos de cada apartat són en una única pàgina amb desplaçament vertical. La capçalera, les pestanyes i el peu es mantenen visibles. Tab i l’escombratge porten el control enfocat a la zona visible; Re Pàg i Av Pàg desplacen el contingut.
- Ajustos → Escriptura → Llegir mentre escric: tres caselles independents per llegir cada lletra, cada paraula en prémer espai i cada frase en fer punt, interrogació, exclamació o Intro. Es poden activar totes o cap; inicialment estan desactivades. Es desen per perfil i s’inclouen en les còpies de seguretat.
- Les lectures d’escriptura segueixen una cua sense superposar-se. Aturar i Esc les cancel·len; Parlar té prioritat. Funciona amb el teclat físic i el de pantalla. Enganxar, desfer i inserir una frase desada no activen l’eco d’escriptura.
- Etiquetes noves en els sis idiomes de l’aplicació. Es conserven els 33 temes i el catàleg de veus.

## Canvis de la versió 0.5.0

- 33 temes: els tres originals (clar, fosc i alt contrast) més 15 paletes clares i 15 de fosques.
- Ajustos → Pantalla → Tema: desplegable amb desplaçament intern i 33 captures reals de la mateixa pantalla de l’aplicació. Cap dependència de xarxa per a les miniatures.
- Una sola parada de Tab; fletxes, Inici, Fi, Re Pàg, Av Pàg i cerca per primeres lletres; Intro/Espai confirma, Esc/Tab cancel·la. L’opció activa i la seleccionada es distingeixen. L’escombratge porta la casella activa a la part visible de la llista.
- Persistència per perfil, importació/exportació de totes les paletes i compatibilitat amb els tres identificadors originals. El manual de teclat incorpora el selector en els sis idiomes.
- Contrast mínim calculat de 4,64:1 en les parelles de text comprovades; no equival a una certificació WCAG ni a una prova amb lectors de pantalla.

## Funcions de la versió 0.4.0 conservades

- Selector com el de LECAA Docs: globus, codi curt, menú amb el nom de cada llengua i marca de selecció. Navegació amb fletxes, Inici, Fi, Intro, Espai, Tab i Esc.
- Sis idiomes, en aquest ordre: Català, Castellano, Euskara, Galego, English i Français. No s’afegeixen idiomes a partir de les veus del navegador.
- Ajustos → Veu i llengües → Idiomes del menú: selecció per perfil. Sempre en queda un d’actiu. Desactivar l’idioma actual selecciona el primer dels que continuen activats.
- Canvi de menús i de veu sense perdre el missatge. Veu desada per idioma. Les frases personals no es tradueixen automàticament; el banc inicial continua contenint 90 exemples en català i castellà.
- Mateix catàleg Piper que LECAA Docs: Ona; Davefx i les dues veus Sharvard; Maider i Antton; Davefx i Tugão com a alternatives explícites per al gallec. Anglès i francès utilitzen les veus del sistema o del navegador.
- Descàrrega amb progrés i cancel·lació. Publicació atòmica del model i la configuració a IndexedDB. Síntesi en un worker, sense enviar el missatge a cap servidor. Les descàrregues no s’inclouen als JSON de perfils.
- Les veus castellanes del navegador es limiten a `es` i `es-ES`. Les alternatives gallegues mai no es trien automàticament.

## Construcció

L’HTML resultant inclou els recursos visuals, fonts, dades, codi i motor JavaScript. El model i els binaris WASM es descarreguen només quan s’instal·la una veu.

1. Python 3 amb `fonttools`; Node.js per a les proves i la regeneració opcional del worker.
2. `python3 build.py` genera `index.html`, l’HTML local i `dist/index.html`.
3. `node test-core.cjs`, `node test-languages.cjs`, `node test-themes.cjs` i `node test-writing.cjs` executen les comprovacions.
4. `npm ci --ignore-scripts` instal·la les dependències fixades si cal modificar el worker o les traduccions.
5. `node build-i18n.cjs` regenera els diccionaris a partir dels fitxers de traducció, inclòs `translations-v06.json`.
6. Worker: `node_modules/.bin/esbuild src/neural/voice.worker.ts --bundle --platform=browser --format=iife --target=es2020 --external:fs --external:path --outfile=src/neural/worker.bundle.js --legal-comments=inline`.
7. Catàleg: `node_modules/.bin/esbuild src/neural/catalog.ts --bundle --format=iife --global-name=KeryxVoiceCatalog --outfile=src/neural/catalog.js`.

Les referències `fs` i `path` del glue Emscripten corresponen a la branca Node, que no s’executa al worker del navegador.

## Validació de la versió 0.6.0

Resultats i límits a `QA_writing_results.md`. `src/writing.js` conté les funcions de text i la cua; `src/writing-ui.js`, la integració amb els dos teclats i els ajustos. `make-writing-qa.py` crea, després de construir, una prova separada amb registre de les peticions de veu i dues variants: motor simulat i Piper real. Les pàgines de prova no s’inclouen en l’HTML distribuït.

## Validació de temes del 7 de novembre de 2026

Resultats i límits a `QA_themes_results.md`. Les captures de `assets/theme-previews` corresponen a la mateixa pantalla de 1024 × 640, reduïda a 288 × 180. La previsualització serveix per comparar colors; no representa el contingut personal ni les preferències de mida de cada perfil. `build.py` exigeix les 33 captures; `--without-previews` només serveix per preparar captures noves, no per distribuir l’aplicació.

## Validació anterior del 7 de novembre de 2026

- Proves de dades, importació, compatibilitat de còpies, teclat, cancel·lació i selecció de veus: correctes.
- Les set veus reals han generat mostres d’àudio no silencioses des d’IndexedDB, amb totes les crides de xarxa bloquejades per la prova. Resultats a `QA_neural_results.txt`.
- Cancel·lació d’una descàrrega d’Antton sense donar per instal·lat cap model parcial; la descàrrega posterior s’ha completat.
- Aturar durant la preparació impedeix que la veu comenci després.
- Menú amb sis idiomes; reducció a català i castellà; persistència després de recarregar; protecció de l’últim idioma; conservació del text i de la veu escollida per idioma: comprovats a la interfície.
- Pantalla principal 1363 × 936 i panells 1024 × 600, 820 × 1180 i 390 × 844: dimensions del document iguals al viewport i cap control visible fora de pantalla en les vistes comprovades.

Les proves de navegador s’han fet amb Chromium en una previsualització HTTP. L’entorn de prova no permet obrir `file://`; no s’ha fet una prova directa del fitxer des del disc ni una validació en tots els sistemes operatius. S’ha mantingut la càrrega de blobs i WASM utilitzada per l’edició HTML única de LECAA Docs. Les traduccions noves a euskera, gallec, anglès i francès no han estat revisades per parlants nadius. No s’ha fet una avaluació perceptiva o clínica de les veus.

## Crèdits i llicències

Copyright © UTAC (Unitat de Tècniques Augmentatives de Comunicació). El codi té la llicència GPL-3.0-or-later (fitxer [`LICENSE`](LICENSE)) i els continguts propis (frases d'exemple, ajuda i manual), la CC BY-NC-SA 4.0 (fitxer [`LICENSE-CONTINGUTS.md`](LICENSE-CONTINGUTS.md)): cal citar «UTAC Keryx, UTAC (Unitat de Tècniques Augmentatives de Comunicació)», no se'n permet l'ús comercial i les adaptacions s'han de compartir amb la mateixa llicència.

Codi d’aquesta versió: GPL-3.0-or-later. El catàleg, la fonemització i l’estructura del worker deriven de LECAA Docs, UTAC, commit `c1f870a65a35573ed66fc597834a7376269b9fae`. Adaptació a Keryx: emmagatzematge transaccional, cancel·lació, selecció de parlant Sharvard, selecció d’idiomes per perfil i integració amb l’editor. Les identitats gràfiques UTAC i Keryx es conserven amb la seva atribució.

- LECAA Docs: https://github.com/utacub/lecaa_docs/tree/c1f870a65a35573ed66fc597834a7376269b9fae
- Normalització de majúscules i noms de les lletres, consultats el 7 de novembre de 2026: https://github.com/utacub/lecaa_docs/blob/main/src/speech/text.ts (blob `129e5adaafb818cc2e888a419ec267db8b73e6c8`) i https://github.com/utacub/lecaa_docs/blob/main/src/letters.ts (blob `a7323ef5652ef3959f241ade709ad2d89efa75e9`). Es conserva l’atribució GPL a `src/writing.js`; la cua i la integració són pròpies de Keryx.
- ONNX Runtime Web 1.18.0, Microsoft, MIT: text de la llicència dins de l’HTML.
- Glue de @diffusionstudio/vits-web 1.0.3 i @diffusionstudio/piper-wasm 1.0.0: MIT, segons les declaracions dels paquets i el codi original. https://github.com/diffusionstudio/vits-web i https://github.com/diffusionstudio/piper-wasm
- espeak-ng / fonemitzador: GPL-3.0. Llicència GPL completa a `LICENSE` i dins de l’HTML.
- Ona: UPC Festcat, CC BY-SA 3.0 ES. Davefx: CC0. Sharvard: CC BY 3.0. Maider i Antton: CC BY 4.0. Tugão: CC0. El catàleg conté els enllaços originals de cada model i la interfície els mostra abans de descarregar.
- DejaVu Sans: llicència inclosa als recursos i a l’HTML.

Els perfils, les converses de prova i les veus descarregades durant la validació no formen part del fitxer distribuït.
