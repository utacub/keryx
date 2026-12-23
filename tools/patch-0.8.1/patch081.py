# Applies the UTAC Keryx 0.8.1 change to index.html of 0.8.0 (2026-12-23): help and information texts only.
# - The single-file local HTML edition was withdrawn in 0.7.0, but the online voices help, the voice downloads window,
#   Settings -> Data and the Information window still described it.
# - Information said that private mode does not stop texts from being sent to online voices. Since 0.8.0 Keryx speaks
#   with a device voice in private mode by default.
# - "Scope of this version" said that phrases are bilingual (six languages since 0.7.2) and that recordings are pending
#   (they are in 0.8.0).
# - Licences: adds the content licence (CC BY-NC-SA 4.0), in the repository since 2026-11-26.
# - System voices help, Android: Google's own voices and commercial engines (Acapela TTS, Vocalizer TTS).
# The Basque, Galician, English and French texts have not been reviewed by native speakers.
# Usage: python3 patch081.py index.html index.html.new
import sys, re, json
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8',newline='').read()
def rep(a,b,count=1):
    global s
    n=s.count(a); assert n==count,(a[:90],n); s=s.replace(a,b)
def js(x): return "'"+x.replace('\\','\\\\').replace("'","\\'")+"'"

# Each text: (old Catalan or None, [ca, es, eu, gl, en, fr]).
T={
'intro':('Les veus en línia es poden utilitzar des d’aquest HTML local quan el navegador les ofereix. Necessiten connexió a Internet.',[
 'Les veus en línia es poden utilitzar quan el navegador les ofereix. Necessiten connexió a Internet.',
 'Las voces en línea se pueden utilizar cuando el navegador las ofrece. Necesitan conexión a Internet.',
 'Sareko ahotsak erabil daitezke nabigatzaileak eskaintzen baditu. Interneteko konexioa behar dute.',
 'As voces en liña poden utilizarse cando o navegador as ofrece. Precisan conexión a Internet.',
 'Online voices can be used when the browser provides them. They require Internet access.',
 'Les voix en ligne peuvent être utilisées si le navigateur les propose. Elles nécessitent Internet.']),
'edge':('Obre el fitxer amb Microsoft Edge a Windows o macOS. A Ajustos → Veu i llengües, tria Català, actualitza la llista i selecciona una veu de «Veus en línia». Si hi apareixen Joana o Enric, les pots seleccionar. Prem «Provar veu» abans de tornar a la conversa.',[
 'Obre Keryx amb Microsoft Edge a Windows o macOS. A Ajustos → Veu i llengües, tria Català, actualitza la llista i selecciona una veu de «Veus en línia». Si hi apareixen Joana o Enric, les pots seleccionar. Prem «Provar veu» abans de tornar a la conversa.',
 'Abre Keryx con Microsoft Edge en Windows o macOS. En Ajustes → Voz e idiomas, elige Català, actualiza la lista y selecciona una voz de «Voces en línea». Si aparecen Joana o Enric, puedes seleccionarlas. Pulsa «Probar voz» antes de volver a la conversación.',
 'Ireki Keryx Microsoft Edgerekin Windows edo macOS sisteman. Ezarpenak → Ahotsa eta hizkuntzak atalean aukeratu Català, eguneratu zerrenda eta hautatu sareko ahots bat. Joana edo Enric agertzen badira, hauta ditzakezu. Probatu ahotsa elkarrizketara itzuli aurretik.',
 'Abre Keryx con Microsoft Edge en Windows ou macOS. En Axustes → Voz e idiomas, escolle Català, actualiza a lista e selecciona unha voz en liña. Se aparecen Joana ou Enric, podes escollelas. Proba a voz antes de volver á conversa.',
 'Open Keryx with Microsoft Edge on Windows or macOS. In Settings → Voice and languages, choose Català, refresh the list and select an online voice. If Joana or Enric appear, you can select them. Test the voice before returning to the conversation.',
 'Ouvrez Keryx avec Microsoft Edge sous Windows ou macOS. Dans Réglages → Voix et langues, choisissez Català, actualisez la liste et sélectionnez une voix en ligne. Si Joana ou Enric apparaissent, vous pouvez les choisir. Testez la voix avant de revenir à la conversation.']),
'dataTitle':('Fitxer local',[
 'Abans de canviar de navegador','Antes de cambiar de navegador','Nabigatzailea aldatu aurretik','Antes de cambiar de navegador','Before changing browsers','Avant de changer de navigateur']),
'data':('En obrir un HTML local, el desament pot variar segons el navegador i la ubicació del fitxer. Abans de moure’l, canviar de navegador o esborrar dades, exporta una còpia. L’HTML descarregat no incorpora les frases que hi afegeixis després.',[
 'Les dades es desen només en aquest navegador i en aquest dispositiu. Abans de canviar de navegador o de dispositiu, o d’esborrar les dades de navegació, exporta una còpia. Les gravacions de veu tenen una còpia pròpia, a Veu i llengües → Veus personalitzades.',
 'Los datos se guardan solo en este navegador y en este dispositivo. Antes de cambiar de navegador o de dispositivo, o de borrar los datos de navegación, exporta una copia. Las grabaciones de voz tienen una copia propia, en Voz e idiomas → Voces personalizadas.',
 'Datuak nabigatzaile eta gailu honetan bakarrik gordetzen dira. Nabigatzailea edo gailua aldatu aurretik, edo nabigazio-datuak ezabatu aurretik, esportatu kopia bat. Ahots-grabazioek beren kopia dute, Ahotsa eta hizkuntzak → Ahots pertsonalizatuak atalean.',
 'Os datos gárdanse só neste navegador e neste dispositivo. Antes de cambiar de navegador ou de dispositivo, ou de borrar os datos de navegación, exporta unha copia. As gravacións de voz teñen unha copia propia, en Voz e idiomas → Voces personalizadas.',
 'Data is stored only in this browser and on this device. Export a backup before changing browser or device, or clearing browsing data. Voice recordings have their own backup, in Voice and languages → Custom voices.',
 'Les données sont enregistrées uniquement dans ce navigateur et sur cet appareil. Exportez une sauvegarde avant de changer de navigateur ou d’appareil, ou d’effacer les données de navigation. Les enregistrements vocaux ont leur propre sauvegarde, dans Voix et langues → Voix personnalisées.']),
'infoOnline':('Pots seleccionar veus en línia a Ajustos → Veu i llengües, també des d’aquest HTML local. Microsoft Edge a Windows i macOS pot oferir les seves veus naturals a les aplicacions web, si estan disponibles i habilitades (Microsoft, 2026).',[
 'Pots seleccionar veus en línia a Ajustos → Veu i llengües. Microsoft Edge a Windows i macOS pot oferir les seves veus naturals a les aplicacions web, si estan disponibles i habilitades (Microsoft, 2026).',
 'Puedes seleccionar voces en línea en Ajustes → Voz e idiomas. Microsoft Edge en Windows y macOS puede ofrecer sus voces naturales a las aplicaciones web, si están disponibles y habilitadas (Microsoft, 2026).',
 'Sareko ahotsak Ezarpenak → Ahotsa eta hizkuntzak atalean hauta ditzakezu. Microsoft Edgek Windows eta macOS sistemetan bere ahots naturalak eskain diezazkieke web-aplikazioei, erabilgarri eta gaituta badaude (Microsoft, 2026).',
 'Podes seleccionar voces en liña en Axustes → Voz e idiomas. Microsoft Edge en Windows e macOS pode ofrecer as súas voces naturais ás aplicacións web se están dispoñibles e activadas (Microsoft, 2026).',
 'You can select online voices in Settings → Voice and languages. Microsoft Edge on Windows and macOS can provide its natural voices to web applications when available and enabled (Microsoft, 2026).',
 'Vous pouvez sélectionner des voix en ligne dans Réglages → Voix et langues. Microsoft Edge sous Windows et macOS peut proposer ses voix naturelles aux applications web lorsqu’elles sont disponibles et activées (Microsoft, 2026).']),
'scope':('Inclou l’editor, la veu del navegador i veus descarregables, la presentació del text, 90 missatges bilingües editables, categories, favorits, documents, perfils, còpies i una primera implementació de la permanència. L’escriptura es fa sempre amb el teclat físic o el teclat en pantalla del sistema. Amb teclat físic, la predicció de text opcional proposa paraules en les sis llengües i aprèn dels missatges que fas parlar.',[
 'Inclou l’editor, la veu del navegador i veus descarregables, gravacions de veu pròpies, la presentació del text, 90 frases d’exemple editables en les sis llengües, categories, favorits, documents, perfils, còpies i una primera implementació de la permanència. L’escriptura es fa sempre amb el teclat físic o el teclat en pantalla del sistema. Amb teclat físic, la predicció de text opcional proposa paraules en les sis llengües i aprèn dels missatges que fas parlar.',
 'Incluye el editor, la voz del navegador y voces descargables, grabaciones de voz propias, la presentación de texto, 90 frases de ejemplo editables en los seis idiomas, categorías, favoritos, documentos, perfiles, copias y una primera implementación de la permanencia. La escritura se hace siempre con el teclado físico o el teclado en pantalla del sistema. Con teclado físico, la predicción de texto opcional propone palabras en los seis idiomas y aprende de los mensajes que haces hablar.',
 'Editorea, nabigatzailearen ahotsa eta ahots deskargagarriak, norberaren ahots-grabazioak, testuaren aurkezpena, sei hizkuntzetan editagarri diren 90 adibide-esaldi, kategoriak, gogokoak, dokumentuak, profilak, kopiak eta pausatuz hautatzeko lehen inplementazio bat ditu. Idazketa beti teklatu fisikoarekin edo sistemaren pantailako teklatuarekin egiten da. Teklatu fisikoarekin, aukerako testu-iragarpenak sei hizkuntzetan proposatzen ditu hitzak eta ahoz esanarazten dituzun mezuetatik ikasten du.',
 'Inclúe o editor, a voz do navegador e voces descargables, gravacións de voz propias, a presentación do texto, 90 frases de exemplo editables nas seis linguas, categorías, favoritos, documentos, perfís, copias e unha primeira implementación da permanencia. A escritura faise sempre co teclado físico ou co teclado en pantalla do sistema. Con teclado físico, a predición de texto opcional propón palabras nas seis linguas e aprende das mensaxes que fas falar.',
 'Includes the editor, the browser voice and downloadable voices, recordings of your own voice, text display, 90 editable example phrases in the six languages, categories, favourites, documents, profiles, backups and a first implementation of dwell. Typing is always done with a physical keyboard or the system on-screen keyboard. With a physical keyboard, the optional text prediction suggests words in the six languages and learns from the messages you speak.',
 'Comprend l’éditeur, la voix du navigateur et des voix téléchargeables, des enregistrements de votre propre voix, l’affichage du texte, 90 phrases d’exemple modifiables dans les six langues, des catégories, des favoris, des documents, des profils, des sauvegardes et une première mise en œuvre de la temporisation. La saisie se fait toujours avec un clavier physique ou le clavier à l’écran du système. Avec un clavier physique, la prédiction de texte facultative propose des mots dans les six langues et apprend des messages que vous faites parler.']),
'pending':('Encara pendents: serveis de veu addicionals, enregistraments, plantilles i sincronització. La predicció de text en basc i gallec encara no proposa la paraula següent fins que aprèn dels missatges. No s’ha validat clínicament ni amb persones usuàries. Cal provar l’accés i la veu amb el dispositiu real abans de confiar-hi per a l’ús quotidià.',[
 'Encara pendents: altres serveis de veu, plantilles i sincronització. La predicció de text en basc i gallec encara no proposa la paraula següent fins que aprèn dels missatges. No s’ha validat clínicament ni amb persones usuàries. Cal provar l’accés i la veu amb el dispositiu real abans de confiar-hi per a l’ús quotidià.',
 'Todavía pendientes: otros servicios de voz, plantillas y sincronización. La predicción de texto en euskera y gallego todavía no propone la palabra siguiente hasta que aprende de los mensajes. No se ha validado clínicamente ni con personas usuarias. Hay que probar el acceso y la voz con el dispositivo real antes de confiar en ello para el uso cotidiano.',
 'Egiteke: beste ahots-zerbitzu batzuk, txantiloiak eta sinkronizazioa. Euskarazko eta galegozko testu-iragarpenak ez du hurrengo hitza proposatzen mezuetatik ikasi arte. Ez da klinikoki edo erabiltzaileekin baliozkotu. Probatu sarbidea eta ahotsa benetako gailuan eguneroko erabilerarako fidatu aurretik.',
 'Aínda pendentes: outros servizos de voz, modelos e sincronización. A predición de texto en éuscaro e galego aínda non propón a palabra seguinte ata que aprende das mensaxes. Non se validou clinicamente nin con persoas usuarias. Cómpre probar o acceso e a voz co dispositivo real antes de confiar nel para o uso cotián.',
 'Still to come: other voice services, templates and synchronisation. Text prediction in Basque and Galician does not suggest the next word until it learns from your messages. It has not been clinically validated or tested with users. Test access and voice on the real device before relying on it for everyday use.',
 'Encore à venir : autres services vocaux, modèles et synchronisation. En basque et en galicien, la prédiction de texte ne propose pas le mot suivant tant qu’elle n’a pas appris de vos messages. Elle n’a pas été validée cliniquement ni avec des utilisateurs. Testez l’accès et la voix sur l’appareil réel avant de vous y fier au quotidien.']),
'privacy':('El fitxer inclou el codi, els logotips, la font i les frases. No inclou analítica. En descarregar una veu, es descarreguen el model i el motor de veu; després la síntesi Piper es fa al dispositiu, sense enviar-hi el missatge. Les veus remotes del navegador, si les actives, poden enviar el text al seu proveïdor. El mode privat no impedeix aquest tractament. Les veus locals requereixen una prova real sense xarxa (MDN contributors, s. d.-b).',[
 'L’aplicació inclou el codi, els logotips, la font i les frases. No inclou analítica. En descarregar una veu, es descarreguen el model i el motor de veu; després la síntesi Piper es fa al dispositiu, sense enviar-hi el missatge. Les veus en línia del navegador i les d’ElevenLabs, si les actives, envien el text al seu proveïdor. Per defecte, en mode privat Keryx parla amb una veu del dispositiu i no l’hi envia; ho pots canviar a Ajustos → Veu i llengües. Les veus locals requereixen una prova real sense xarxa (MDN contributors, s. d.-b).',
 'La aplicación incluye el código, los logotipos, la fuente y las frases. No incluye analítica. Al descargar una voz, se descargan el modelo y el motor de voz; después la síntesis Piper se realiza en el dispositivo, sin enviar el mensaje. Las voces en línea del navegador y las de ElevenLabs, si las activas, envían el texto a su proveedor. Por defecto, en modo privado Keryx habla con una voz del dispositivo y no se lo envía; puedes cambiarlo en Ajustes → Voz e idiomas. Las voces locales requieren una prueba real sin conexión (MDN contributors, s. f.-b).',
 'Aplikazioak kodea, logotipoak, letra-tipoa eta esaldiak ditu. Ez du analitikarik. Ahots bat deskargatzean, modeloa eta motorra deskargatzen dira; ondoren Piper sintesia gailuan egiten da, mezua bidali gabe. Nabigatzailearen sareko ahotsek eta ElevenLabs-ekoek, gaitzen badituzu, testua hornitzaileari bidaltzen diote. Lehenespenez, modu pribatuan Keryxek gailuko ahots batekin hitz egiten du eta ez dio bidaltzen; Ezarpenak → Ahotsa eta hizkuntzak atalean alda dezakezu. Probatu tokiko ahotsak sarerik gabe (MDN contributors, s. d.-b).',
 'A aplicación inclúe o código, os logotipos, a fonte e as frases. Non inclúe analítica. Ao descargar unha voz, descárganse o modelo e o motor; despois Piper sintetiza no dispositivo sen enviar a mensaxe. As voces en liña do navegador e as de ElevenLabs, se as activas, envían o texto ao provedor. Por defecto, en modo privado Keryx fala cunha voz do dispositivo e non llo envía; podes cambialo en Axustes → Voz e idiomas. Proba as voces locais sen rede (MDN contributors, s. d.-b).',
 'The app includes code, logos, font and phrases, with no analytics. Downloading a voice retrieves its model and engine; Piper then synthesises on the device without sending the message. Online browser voices and ElevenLabs voices, if you enable them, send the text to their provider. By default, in private mode Keryx speaks with a device voice and does not send it; you can change this in Settings → Voice and languages. Test local voices without a network connection (MDN contributors, n.d.-b).',
 'L’application contient le code, les logos, la police et les phrases, sans analyse d’utilisation. Télécharger une voix récupère son modèle et son moteur ; Piper synthétise ensuite sur l’appareil sans envoyer le message. Les voix en ligne du navigateur et celles d’ElevenLabs, si vous les activez, envoient le texte à leur fournisseur. Par défaut, en mode privé, Keryx parle avec une voix de l’appareil et ne l’envoie pas ; vous pouvez le modifier dans Réglages → Voix et langues. Testez les voix locales sans réseau (MDN contributors, s. d.-b).']),
'storage':('El desament d’un fitxer HTML obert directament pot variar segons el navegador. Exporta còpies des d’Ajustos → Dades (MDN contributors, s. d.-c).',[
 'Les frases i els ajustos es desen només en aquest navegador (MDN contributors, s. d.-c). Exporta còpies des d’Ajustos → Dades.',
 'Las frases y los ajustes se guardan solo en este navegador (MDN contributors, s. f.-c). Exporta copias desde Ajustes → Datos.',
 'Esaldiak eta ezarpenak nabigatzaile honetan bakarrik gordetzen dira (MDN contributors, s. d.-c). Esportatu kopiak Ezarpenak → Datuak ataletik.',
 'As frases e os axustes gárdanse só neste navegador (MDN contributors, s. d.-c). Exporta copias desde Axustes → Datos.',
 'Phrases and settings are stored only in this browser (MDN contributors, n.d.-c). Export backups from Settings → Data.',
 'Les phrases et les réglages sont enregistrés uniquement dans ce navigateur (MDN contributors, s. d.-c). Exportez des sauvegardes depuis Réglages → Données.']),
'downloads':('Les veus es desen en aquest navegador i no s’inclouen en les còpies del perfil. Si esborres les dades del navegador o mous l’HTML, pot caldre tornar-les a descarregar.',[
 'Les veus es desen en aquest navegador i no s’inclouen en les còpies del perfil. Si esborres les dades del navegador, pot caldre tornar-les a descarregar.',
 'Las voces se guardan en este navegador y no se incluyen en las copias del perfil. Si borras los datos del navegador, puede ser necesario volver a descargarlas.',
 'Ahotsak nabigatzaile honetan gordetzen dira eta ez dira profilaren kopietan sartzen. Nabigatzailearen datuak ezabatzen badituzu, baliteke berriro deskargatu behar izatea.',
 'As voces gárdanse neste navegador e non se inclúen nas copias do perfil. Se borras os datos do navegador, pode ser necesario descargalas de novo.',
 'Voices are stored in this browser and are not included in profile backups. Clearing browser data may require downloading them again.',
 'Les voix sont enregistrées dans ce navigateur et ne sont pas incluses dans les sauvegardes du profil. Effacer les données du navigateur peut nécessiter un nouveau téléchargement.']),
'content':(None,[
 'Els continguts propis (frases, respostes i carpetes d’exemple, textos de l’ajuda i manual d’accés amb teclat) tenen la llicència Creative Commons Reconeixement-NoComercial-CompartirIgual 4.0 Internacional. Els logotips són marques de la UTAC i no hi estan inclosos. ',
 'Los contenidos propios (frases, respuestas y carpetas de ejemplo, textos de la ayuda y manual de acceso con teclado) tienen la licencia Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0 Internacional. Los logotipos son marcas de la UTAC y no están incluidos. ',
 'Eduki propioek (adibideko esaldiak, erantzunak eta karpetak, laguntzako testuak eta teklatu bidezko sarbidearen eskuliburua) Creative Commons Aitortu-EzKomertziala-PartekatuBerdin 4.0 Nazioartekoa lizentzia dute. Logotipoak UTACen markak dira eta ez daude barne. ',
 'Os contidos propios (frases, respostas e cartafoles de exemplo, textos da axuda e manual de acceso con teclado) teñen a licenza Creative Commons Recoñecemento-NonComercial-CompartirIgual 4.0 Internacional. Os logotipos son marcas da UTAC e non están incluídos. ',
 'Keryx’s own content (example phrases, replies and folders, help texts and the keyboard access manual) is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International. The logos are UTAC trademarks and are not included. ',
 'Les contenus propres (phrases, réponses et dossiers d’exemple, textes d’aide et manuel d’accès au clavier) sont sous licence Creative Commons Attribution - Pas d’Utilisation Commerciale - Partage dans les Mêmes Conditions 4.0 International. Les logos sont des marques de l’UTAC et ne sont pas inclus. ']),
'android':(None,[
 'El motor de Google és gratuït i té veu en català. També hi ha motors comercials, com Acapela TTS i Vocalizer TTS: s’instal·len des de Google Play i es trien aquí com a motor preferit. Prova’ls abans de comprar-los. Keryx no en treu cap benefici.',
 'El motor de Google es gratuito y tiene voz en catalán. También hay motores comerciales, como Acapela TTS y Vocalizer TTS: se instalan desde Google Play y se eligen aquí como motor preferido. Pruébalos antes de comprarlos. Keryx no obtiene ningún beneficio.',
 'Googleren motorra doakoa da eta katalanezko ahotsa du. Motor komertzialak ere badaude, hala nola Acapela TTS eta Vocalizer TTS: Google Playtik instalatzen dira eta hemen hautatzen dira motor hobetsi gisa. Probatu erosi aurretik. Keryxek ez du inolako onurarik lortzen.',
 'O motor de Google é gratuíto e ten voz en catalán. Tamén hai motores comerciais, como Acapela TTS e Vocalizer TTS: instálanse desde Google Play e escóllense aquí como motor preferido. Próbaos antes de mercalos. Keryx non obtén ningún beneficio.',
 'Google’s engine is free and has a Catalan voice. There are also commercial engines, such as Acapela TTS and Vocalizer TTS: install them from Google Play and choose them here as the preferred engine. Try them before buying. Keryx gets no benefit from them.',
 'Le moteur de Google est gratuit et dispose d’une voix en catalan. Il existe aussi des moteurs commerciaux, comme Acapela TTS et Vocalizer TTS : ils s’installent depuis Google Play et se choisissent ici comme moteur préféré. Essayez-les avant de les acheter. Keryx n’en tire aucun bénéfice.']),
}

# Version (the changelog comments "/* 0.8.0: ..." keep their number; the date does not change).
s=re.sub(r'(?<!/\* )0\.8\.0(?![:\d])','0.8.1',s)

# Replace the Catalan and Spanish pair in each tr() call. The Spanish text is read from the page.
i=s.index('const KeryxI18n='); j=s.index('\n',i)
def find_pair(old):
    q=re.compile(r"tr\("+re.escape(js(old))+r",'((?:[^'\\]|\\.)*)'\)")
    hits=list(q.finditer(s)); assert len(hits)==1,(old[:60],len(hits)); return hits[0].group(0)
for key,(old,new) in T.items():
    if old: rep(find_pair(old),'tr('+js(new[0])+','+js(new[1])+')')
rep("tr('Veus en línia amb l’HTML local','Voces en línea con el HTML local')","tr('Veus en línia','Voces en línea')")

# Content licence, below the code licence.
rep("link('GNU GPL 3.0','https://www.gnu.org/licenses/gpl-3.0.html')),","link('GNU GPL 3.0','https://www.gnu.org/licenses/gpl-3.0.html')),el('p',{},tr("+js(T['content'][1][0])+","+js(T['content'][1][1])+"),link('CC BY-NC-SA 4.0','https://creativecommons.org/licenses/by-nc-sa/4.0/')),")

# Android engines, at the end of the system voices help (Android is the last entry).
rep(" body.push(el('p',{class:'notice'},tr('Els noms dels menús i les veus disponibles"," body.push(el('p',{class:'prose'},tr("+js(T['android'][1][0])+","+js(T['android'][1][1])+")));\n body.push(el('p',{class:'notice'},tr('Els noms dels menús i les veus disponibles")

# Interface dictionaries: the old keys go away and the new ones are added.
line=s[i:j]
def dictionary_line(text):
    start=text.index('{"eu"'); d,end=json.JSONDecoder().raw_decode(text[start:])
    olds=[old for old,_ in T.values() if old]+['Veus en línia amb l’HTML local']
    for n,l in enumerate(['eu','gl','en','fr']):
        for old in olds: assert old in d[l],(l,old[:60]); del d[l][old]
        for _,new in T.values(): d[l][new[0]]=new[2+n]
    return text[:start]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+text[start+end:]
i=s.index('const KeryxI18n='); j=s.index('\n',i)
s=s[:i]+dictionary_line(s[i:j])+s[j:]
open(dst,'w',encoding='utf-8',newline='').write(s)
print('ok')
