# Applies the UTAC Keryx 0.8.0 change to index.html of 0.7.4 (2026-12-23): custom voices.
# - New "Veus personalitzades" page in Settings -> Voice and languages, to the right of "Veus del sistema":
#   message banking, voice banking, ElevenLabs, Acapela My-Own-Voice, Apple Personal Voice, instructions for users,
#   families and professionals, and APA references.
# - Recorded voice per saved phrase (record with the microphone or import a file). When Keryx has to say exactly that
#   phrase in that language, it plays the recording. Recordings stay in this browser (IndexedDB) and can be exported.
# - ElevenLabs voices with the person's own API key, kept only in this browser and sent only to api.elevenlabs.io.
#   Eleven v4 Turbo by default (Catalan, Spanish, Basque, Galician, English and French). If ElevenLabs fails
#   (no connection, no credits, invalid key) the message is spoken at once with a device voice.
#   Saved phrases are kept as audio on the device, and can be prepared in advance.
# - New per-profile setting: in private mode, speak with a device voice (default on).
# Usage: python3 patch080.py index.html index.html.new
import sys, re, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts080 import T
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8',newline='').read()
def rep(a,b,count=1):
    global s
    n=s.count(a); assert n==count,(a[:90],n); s=s.replace(a,b)
def js(x): return "'"+x.replace('\\','\\\\').replace("'","\\'")+"'"
def fill(code):
    def sub(m):
        ca,es=T[m.group(1)][:2]
        return 'tr('+js(ca)+','+js(es)+')'
    return re.sub(r'@@(\w+)@@',sub,code)

# Version and date.
s=re.sub(r'(?<!/\* )0\.7\.4(?![:\d])','0.8.0',s)
for a,b in [('Versió 0.8.0 · 8 de novembre de 2026','Versió 0.8.0 · 23 de desembre de 2026'),('Versión 0.8.0 · 8 de noviembre de 2026','Versión 0.8.0 · 23 de diciembre de 2026'),
            ('0.8.0 bertsioa · 2026ko azaroaren 8a','0.8.0 bertsioa · 2026ko abenduaren 23a'),('Versión 0.8.0 · 8 de novembro de 2026','Versión 0.8.0 · 23 de decembro de 2026'),
            ('Version 0.8.0 · 8 November 2026','Version 0.8.0 · 23 December 2026'),('Version 0.8.0 · 8 novembre 2026','Version 0.8.0 · 23 décembre 2026')]:
    s=s.replace(a,b)
s=s.replace('"Versió 0.8.0 · 23 de desembre de 2026"','"Versió 0.8.0 · 23 de desembre de 2026"')

# Content Security Policy: ElevenLabs API.
rep("connect-src 'self' blob: https://cdn.jsdelivr.net","connect-src 'self' blob: https://api.elevenlabs.io https://cdn.jsdelivr.net")

# Interface dictionaries for the new texts.
dicts={l:{} for l in ['eu','gl','en','fr']}
for k,v in T.items():
    for i,l in enumerate(['eu','gl','en','fr']): dicts[l][v[0]]=v[2+i]
i=s.index('const KeryxI18n='); j=s.index('\n',i)
s=s[:j+1]+'/* 0.8.0: custom voices. The Basque, Galician, English and French texts have not been reviewed by native speakers. */\nfor(const [lang,entries] of Object.entries('+json.dumps(dicts,ensure_ascii=False)+'))Object.assign(KeryxI18n.dictionaries[lang],entries);\n'+s[j+1:]

# New setting: private mode speaks with a device voice (default on).
rep("remote:false,","remote:false,privateLocalVoice:true,")
rep("'split','twoConversations'])","'split','twoConversations','privateLocalVoice'])")

# Custom voices module (storage, ElevenLabs engine, playback of recordings).
MODULE=r"""/* UTAC Keryx 0.8.0 — custom voices. GPL-3.0-or-later.
 * Recordings of the person's own voice for saved phrases (message banking) and ElevenLabs voices with the person's own API key.
 * Recordings and prepared audio are stored in this browser (IndexedDB 'utac-keryx-custom-voices'). The key is stored in
 * localStorage, outside the profile backups, and is sent only to api.elevenlabs.io. Audio is decoded and played with the
 * Web Audio API, whose context is resumed during the person's tap, so that playback also starts on iOS after a request. */
const KeryxCustom=(()=>{
 'use strict';
 const API='https://api.elevenlabs.io',CONF='utac.keryx.elevenlabs.v1',MODELS=['eleven_v4_turbo','eleven_v4'];
 const TAGS={ca:'ca-ES',es:'es-ES',eu:'eu-ES',gl:'gl-ES',en:'en-GB',fr:'fr-FR'};
 let dbPromise=null;
 function open(){return dbPromise??=new Promise((resolve,reject)=>{if(!globalThis.indexedDB){reject(Error('storage'));return;}const r=indexedDB.open('utac-keryx-custom-voices',1);r.onupgradeneeded=()=>r.result.createObjectStore('files');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);}).catch(e=>{dbPromise=null;throw e;});}
 function run(mode,fn){return open().then(db=>new Promise((resolve,reject)=>{const t=db.transaction('files',mode),req=fn(t.objectStore('files'));t.oncomplete=()=>resolve(req?.result);t.onerror=t.onabort=()=>reject(t.error);}));}
 const range=prefix=>IDBKeyRange.bound(prefix,prefix+'\uffff');
 const store={get:k=>run('readonly',s=>s.get(k)),put:(k,v)=>run('readwrite',s=>{s.put(v,k);}),del:k=>run('readwrite',s=>{s.delete(k);}),keys:prefix=>run('readonly',s=>s.getAllKeys(range(prefix))),clear:prefix=>run('readwrite',s=>{s.delete(range(prefix));})};
 class Failure extends Error{constructor(code,status=0){super(code);this.code=code;this.status=status;}}
 function read(){try{const c=JSON.parse(localStorage.getItem(CONF)||'null');if(c&&typeof c.key==='string'&&c.key)return{key:c.key,model:MODELS.includes(c.model)?c.model:MODELS[0],voices:Array.isArray(c.voices)?c.voices.filter(v=>v&&typeof v.id==='string'&&typeof v.name==='string').slice(0,500):[]};}catch{}return{key:'',model:MODELS[0],voices:[]};}
 async function call(path,key,init={},signal){
  let r;
  try{r=await fetch(API+path,{method:init.method||'GET',body:init.body,signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',headers:{'xi-api-key':key,accept:init.accept||'application/json',...(init.body?{'content-type':'application/json'}:{})}});}
  catch(e){if(signal?.aborted)throw new Failure('timeout');throw new Failure(navigator.onLine===false?'offline':'network');}
  if(r.ok)return r;let status='';try{const j=await r.json();status=String(j?.detail?.status||j?.detail?.code||'');}catch{}
  throw new Failure(status==='quota_exceeded'||r.status===402?'quota':status==='missing_permissions'?'permission':r.status===401||r.status===403?'key':r.status===429?'busy':r.status===404?'voice':'service',r.status);
 }
 async function listVoices(key){const out=[];let token='';for(let i=0;i<10;i++){const q=new URLSearchParams({page_size:'100',include_total_count:'false'});if(token)q.set('next_page_token',token);const j=await (await call('/v2/voices?'+q,key)).json();for(const v of j?.voices||[])if(typeof v?.voice_id==='string'&&typeof v.name==='string')out.push({id:v.voice_id.slice(0,64),name:v.name.trim().slice(0,80)||v.voice_id,category:typeof v.category==='string'?v.category.slice(0,30):''});if(!j?.has_more||!j.next_page_token)break;token=String(j.next_page_token);}return out;}
 async function usage(key){try{const j=await (await call('/v1/user/subscription',key)).json();if(Number.isFinite(j?.character_count)&&Number.isFinite(j?.character_limit))return{used:j.character_count,limit:j.character_limit};}catch{}return null;}
 async function digest(parts){const bytes=new TextEncoder().encode(JSON.stringify(parts));if(globalThis.crypto?.subtle){const h=await crypto.subtle.digest('SHA-256',bytes);return [...new Uint8Array(h)].map(b=>b.toString(16).padStart(2,'0')).join('');}let h=2166136261;for(const b of bytes){h^=b;h=Math.imul(h,16777619)>>>0;}return 'f'+h.toString(16)+'-'+bytes.length;}
 // ElevenLabs accepts speeds from 0.7 to 1.2; Keryx rates outside that range are brought to the nearest limit.
 const speedOf=rate=>Math.round(Math.max(.7,Math.min(1.2,Number(rate)||1))*100)/100;
 class Engine{
  constructor(onState=()=>{}){this.onState=onState;this.conf=read();this.token=0;this.ctx=null;this.source=null;this.gain=null;this.controller=null;}
  configured(){return !!this.conf.key;}
  save(conf){this.conf={...this.conf,...conf};localStorage.setItem(CONF,JSON.stringify(this.conf));}
  forget(){this.conf={key:'',model:MODELS[0],voices:[]};try{localStorage.removeItem(CONF);}catch{}}
  voices(lang){if(!this.conf.key||!TAGS[lang])return[];return this.conf.voices.map(v=>({name:v.name+' · ElevenLabs',lang:TAGS[lang],voiceURI:'elevenlabs:'+v.id,localService:false,engine:'eleven',elevenId:v.id,keryxLang:lang,category:v.category}));}
  async cacheKey(text,voice,options={}){return 'tts:'+await digest([voice.elevenId,this.conf.model,voice.keryxLang,speedOf(options.rate),text]);}
  // Audio for a text: the copy prepared on this device if there is one; otherwise ElevenLabs (kept on the device when cache is true).
  async audio(text,voice,options={},cache=false,signal){
   const key=await this.cacheKey(text,voice,options);let blob=null;try{blob=await store.get(key);}catch{}if(blob)return blob;
   if(!this.conf.key)throw new Failure('key');if(navigator.onLine===false)throw new Failure('offline');
   const body={text,model_id:this.conf.model,language_code:voice.keryxLang,voice_settings:{speed:speedOf(options.rate)}};
   const path='/v1/text-to-speech/'+encodeURIComponent(voice.elevenId)+'?output_format=mp3_44100_128';
   let r;
   try{r=await call(path,this.conf.key,{method:'POST',accept:'audio/mpeg',body:JSON.stringify(body)},signal);}
   catch(e){if(!(e instanceof Failure)||![400,422].includes(e.status))throw e;delete body.language_code;r=await call(path,this.conf.key,{method:'POST',accept:'audio/mpeg',body:JSON.stringify(body)},signal);}
   blob=await r.blob();if(!blob.size)throw new Failure('service');
   if(cache)try{await store.put(key,blob);}catch{}
   return blob;
  }
  context(){try{this.ctx??=new (globalThis.AudioContext||globalThis.webkitAudioContext)();return this.ctx;}catch{return null;}}
  // Plays the blob that getBlob returns. onFail(code) replaces the error state so that the caller can use another voice.
  play(getBlob,options={},onStarted=()=>{},onFail=null){
   this.stop(false);const token=this.token,ctx=this.context();if(!ctx){if(onFail)onFail('audio');else this.onState('error');return false;}
   const resume=ctx.resume();this.onState('preparing');
   void(async()=>{
    try{
     await resume;const blob=await getBlob(token);if(token!==this.token)return;if(!blob)throw new Failure('missing');
     const buffer=await ctx.decodeAudioData(await blob.arrayBuffer());if(token!==this.token)return;
     const source=ctx.createBufferSource(),gain=ctx.createGain();source.buffer=buffer;gain.gain.value=options.volume??1;source.connect(gain);gain.connect(ctx.destination);this.source=source;this.gain=gain;
     source.onended=()=>{source.disconnect();gain.disconnect();if(this.source===source){this.source=null;this.gain=null;this.onState('done');}};
     source.start();this.onState('speaking');onStarted();
    }catch(e){if(token!==this.token)return;const code=e instanceof Failure?e.code:'audio';if(onFail)onFail(code);else this.onState('error');}
   })();
   return true;
  }
  speak(text,voice,options={},onStarted=()=>{},onFail=null,cache=false){
   return this.play(async()=>{const controller=new AbortController();this.controller=controller;const timer=setTimeout(()=>controller.abort(),30000);try{return await this.audio(text,voice,options,cache,controller.signal);}finally{clearTimeout(timer);if(this.controller===controller)this.controller=null;}},options,onStarted,onFail);
  }
  stop(emit=true){this.token++;this.controller?.abort();this.controller=null;if(this.source){this.source.onended=null;try{this.source.stop();}catch{}this.source.disconnect();this.gain?.disconnect();this.source=null;this.gain=null;}if(emit)this.onState('idle');}
 }
 return{Engine,Failure,MODELS,TAGS,store,listVoices,usage};
})();

"""
rep("/* Single-file local prototype.",MODULE+"/* Single-file local prototype.")

# Speech: third engine, recorded phrases and the device voice used when ElevenLabs fails.
rep("const speech={stop(emit=true){typingQueue.clear();speechFinished=null;speechMode=null;browserSpeech.stop(false);neural.stop(false);if(emit)speechChanged('idle');},speak(text,voice,options,started){this.stop(false);speechMode='manual';const ok=(voice.engine==='piper'?neural:browserSpeech).speak(W.forSpeech(text),voice,options,started);if(!ok)speechMode=null;return ok;}};",
    fill("""const custom=new KeryxCustom.Engine(speechChanged);
let recordings=new Set(),privateVoiceNoticed=false;
KeryxCustom.store.keys('rec:').then(keys=>{recordings=new Set(keys);}).catch(()=>{});
const speech={stop(emit=true){typingQueue.clear();speechFinished=null;speechMode=null;browserSpeech.stop(false);neural.stop(false);custom.stop(false);if(emit)speechChanged('idle');},
 speak(text,voice,options,started,cache=false){this.stop(false);speechMode='manual';const said=W.forSpeech(text);const ok=voice.engine==='eleven'?custom.speak(said,voice,options,started,code=>cloudFailed(code,said,voice,options,started),cache):(voice.engine==='piper'?neural:browserSpeech).speak(said,voice,options,started);if(!ok)speechMode=null;return ok;},
 play(getBlob,options,started,failed){this.stop(false);speechMode='manual';const ok=custom.play(getBlob,options,started,failed);if(!ok)speechMode=null;return ok;}};"""))
rep("function allVoices(lang=prefs().lang){return [...neural.voices(lang),...voices];}","function allVoices(lang=prefs().lang){return [...neural.voices(lang),...voices,...custom.voices(lang)];}")
rep("else if(v&&!v.localService&&!navigator.onLine)message=tr(",fill("else if(v&&!v.localService&&!navigator.onLine)message=v.engine==='eleven'?@@offline_status@@:tr("))
rep("const disabled=chosenVoice()?.engine==='piper';control.querySelector('input').disabled=disabled;control.title=disabled?tr('Les veus Piper no admeten canvis de to.','Las voces Piper no admiten cambios de tono.'):'';",
    fill("const engine=chosenVoice()?.engine,disabled=engine==='piper'||engine==='eleven';control.querySelector('input').disabled=disabled;control.title=engine==='eleven'?@@pitch_eleven@@:disabled?tr('Les veus Piper no admeten canvis de to.','Las voces Piper no admiten cambios de tono.'):'';"))

# speakText: recording first, then the chosen voice (a device voice in private mode, if the setting is on).
a=s.index("const voice=chosenVoice(lang);if(!voice){speech.stop(false);const online=")
b=s.index("addHistory(text,lang);});}",a)+len("addHistory(text,lang);});}")
old=s[a:b]
novoice=old[len("const voice=chosenVoice(lang);"):old.index("return;}")+len("return;}")]
offline=old[old.index("if(!voice.localService&&!navigator.onLine){"):]
offline=offline[:offline.index("return;}")+len("return;}")]
assert novoice.startswith("if(!voice){") and offline.startswith("if(!voice.localService")
new=fill("""const phrase=test?null:profile().phrases.find(p=>(p.texts[lang]||'').trim()===text),recKey=phrase?recordingKey(db.active,phrase.id,lang):'',recorded=!!recKey&&recordings.has(recKey);
let voice=chosenVoice(lang);
if(voice&&!voice.localService&&privateMode&&prefs().privateLocalVoice){const local=localVoice(lang);if(!recorded){if(!local){speech.stop(false);notify(@@priv_none@@);return;}if(!privateVoiceNoticed){privateVoiceNoticed=true;notify(@@priv_notice@@);}}voice=local;}
if(!recorded){"""+novoice+"""}
if(!recorded&&voice.engine!=='eleven'){"""+offline+"""}
const originProfile=db.active,originConversation=getSession().index;
if(!test){conversation().confirmed=text;renderConfirmed();if(!quick||!conversation().last)conversation().last={text,lang};updateTextUI();}
const started=()=>{if(!test&&db.active===originProfile&&getSession().index===originConversation)addHistory(text,lang);};
if(recorded){speech.play(()=>KeryxCustom.store.get(recKey),prefs(),started,()=>{if(voice){notify(@@r_play_fallback@@);speech.speak(text,voice,prefs(),started,!!phrase);}else{speechChanged('error');notify(@@r_play_error@@);}});return;}
speech.speak(text,voice,prefs(),started,!!phrase);}""")
s=s[:a]+new+s[b:]

# Typing feedback (letters and words while typing) never uses ElevenLabs, and uses a device voice in private mode.
rep("const voice=chosenVoice(item.lang);if(!voice||!voice.localService&&!navigator.onLine){finish(false);return false;}",
    "let voice=chosenVoice(item.lang);if(voice&&(voice.engine==='eleven'||!voice.localService&&privateMode&&prefs().privateLocalVoice))voice=localVoice(item.lang);if(!voice||!voice.localService&&!navigator.onLine){finish(false);return false;}")

# Private mode: notice once each time it is turned on.
rep("function togglePrivacy(){privateMode=!privateMode;","function togglePrivacy(){privateMode=!privateMode;privateVoiceNoticed=false;")

# Settings -> Voice and languages: new button and private-mode setting.
rep("button(tr('Veus del sistema','Voces del sistema'),systemVoicesHelp)",fill("button(tr('Veus del sistema','Voces del sistema'),systemVoicesHelp),button(@@btn@@,()=>customVoicesDialog())"))
rep("()=>onlineVoiceHelp(),'flat','info')),remoteToggle);",fill("()=>onlineVoiceHelp(),'flat','info')),remoteToggle,check(@@priv_check@@,p.privateLocalVoice,v=>set('privateLocalVoice',v),@@priv_hint@@));"))
rep("tr('En seleccionar una veu en línia, actives el seu ús en aquest perfil. El navegador envia el text que fas parlar al proveïdor de la veu. El mode privat de Keryx no evita aquest enviament. Pots desactivar les veus en línia o triar-ne una del dispositiu.','Al seleccionar una voz en línea, activas su uso en este perfil. El navegador envía el texto que haces hablar al proveedor de la voz. El modo privado de Keryx no evita este envío. Puedes desactivar las voces en línea o elegir una del dispositivo.')",
    fill("@@online_notice@@"))

# Phrase editor: recorded voice.
rep("const error=el('p',{class:'error-text',role:'alert'});const body=[field(tr('Text de la frase','Texto de la frase')+' · '+lang,area)",
    "const error=el('p',{class:'error-text',role:'alert'}),recBox=recordingSection(original.id,lang);const body=[field(tr('Text de la frase','Texto de la frase')+' · '+lang,area)")
rep("check(tr('Resposta ràpida (màxim 8)','Respuesta rápida (máximo 8)'),quick,v=>quick=v),error];","check(tr('Resposta ràpida (màxim 8)','Respuesta rápida (máximo 8)'),quick,v=>quick=v),...recBox.nodes,error];")
rep("if(!prefs().enabledCategories.includes(category))prefs().enabledCategories.push(category);persist();closeDialog();renderQuick();renderWorkspace();notify(tr('Frase desada.','Frase guardada.'));};",
    "if(!prefs().enabledCategories.includes(category))prefs().enabledCategories.push(category);persist();recBox.commit();closeDialog();renderQuick();renderWorkspace();notify(tr('Frase desada.','Frase guardada.'));};")
rep("profile().phrases=profile().phrases.filter(f=>f.id!==id);profile().quick=profile().quick.filter(x=>x!==id);","profile().phrases=profile().phrases.filter(f=>f.id!==id);profile().quick=profile().quick.filter(x=>x!==id);forgetRecordings(id);")
rep("openDialog(p?tr('Editar frase','Editar frase'):tr('Nova frase','Nueva frase'),body,actions);activeTarget=area;}",
    "openDialog(p?tr('Editar frase','Editar frase'):tr('Nova frase','Nueva frase'),body,actions,'',()=>recBox.dispose());recBox.init();activeTarget=area;}")

# Dialogs: custom voices page, ElevenLabs set-up, recordings backup, recorded-voice section.
REFS=[
 ("Acapela Group. ({nd}). My-Own-Voice. ","https://mov.acapela-group.com/"),
 ("Apple. (2023). Extend speech synthesis with personal and custom voices [Vídeo]. WWDC23. ","https://developer.apple.com/videos/play/wwdc2023/10033/"),
 ("Apple. ({nd}). iOS and iPadOS 26: Feature availability. ","https://www.apple.com/ios/feature-availability/"),
 ("ElevenLabs. (2025, 15 d’octubre). Expanding access: Patients and clinicians can now apply directly on the ElevenLabs website. ","https://elevenlabs.io/blog/expanding-access-patients-and-clinicians-can-now-apply-directly-on-the-elevenlabs-website"),
 ("ElevenLabs. (2026a). ElevenLabs terms of service (EEA) (darrera actualització: 9 d’octubre de 2026). ","https://elevenlabs.io/terms-of-use-eu"),
 ("ElevenLabs. (2026b, 28 d’octubre). ElevenLabs y adELA ofrecen restauración de voz gratuita en España. ","https://elevenlabs.io/es/blog/elevenlabs-adela"),
 ("ElevenLabs. ({nd}-a). Models. ","https://elevenlabs.io/docs/overview/models"),
 ("ElevenLabs. ({nd}-b). API pricing. ","https://elevenlabs.io/pricing/api"),
 ("ElevenLabs. ({nd}-c). Voice cloning. ","https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning"),
 ("Mills, T., Bunnell, H. T., & Patel, R. (2014). Towards personalized speech synthesis for augmentative and alternative communication. Augmentative and Alternative Communication, 30(3), 226–236. ","https://doi.org/10.3109/07434618.2014.924026"),
 ("Pullin, G., & Hennig, S. (2015). 17 ways to say yes: Toward nuanced tone of voice in AAC and speech technology. Augmentative and Alternative Communication, 31(2), 170–180. ","https://doi.org/10.3109/07434618.2015.1037930"),
 ("Tobii Dynavox. (2026, 15 de juliol). Acapela My-Own-Voice now included at no additional cost with qualifying TD devices. ","https://uk.tobiidynavox.com/blogs/product-news/acapela-my-own-voice-now-included-at-no-additional-cost-with-qualifying-td-devices"),
 ("Tobii Dynavox. ({nd}). How to install your dedicated Acapela My Own Voice package on a Windows computer. ","https://es.tobiidynavox.com/blogs/support-articles/how-to-install-your-dedicated-acapela-my-own-voice-package-on-a-windows-computer"),
]
DIALOGS=r"""/* 0.8.0: custom voices — information page, ElevenLabs set-up, recordings backup and the recorded voice of a phrase. */
const recordingKey=(profileId,phraseId,lang)=>'rec:'+profileId+':'+phraseId+':'+lang;
function forgetRecordings(phraseId){const prefix='rec:'+db.active+':'+phraseId+':';for(const k of [...recordings])if(k.startsWith(prefix)){recordings.delete(k);KeryxCustom.store.del(k).catch(()=>{});}}
function localVoice(lang){return C.resolveVoice(allVoices(lang).filter(v=>v.engine!=='eleven'),lang,null);}
function cloudMessage(code){return({quota:@@e_quota@@,key:@@e_key@@,permission:@@e_perm@@,busy:@@e_busy@@,voice:@@e_voice@@,offline:@@e_offline@@})[code]||@@e_service@@;}
function cloudFailed(code,said,voice,options,started){const local=localVoice(voice.keryxLang||prefs().lang);notify(cloudMessage(code)+' '+(local?@@f_local@@:@@f_none@@));if(local)(local.engine==='piper'?neural:browserSpeech).speak(said,local,options,started);else speechChanged('error');}
const CUSTOM_REFS=__REFS__;
function customVoicesDialog(){
 const back=()=>settingsDialog('voice'),nd=@@nd@@,h=x=>el('h3',{},x),p=x=>el('p',{class:'prose'},x),link=u=>el('a',{href:u,target:'_blank',rel:'noopener noreferrer'},u);
 const body=[el('p',{class:'welcome-intro'},@@intro@@),
  h(@@h_what@@),p('• '+@@what_rec@@),p('• '+@@what_eleven@@),p('• '+@@what_system@@),
  el('div',{class:'button-row'},button(@@btn_config@@,elevenDialog,'primary'),button(@@btn_backup@@,recordingsDialog)),
  h(@@h_rec@@),p(@@rec_how@@),p(@@rec_tips@@),el('p',{class:'notice'},@@rec_store@@),
  h('ElevenLabs'),p(@@el_what@@),p(@@el_cost@@),p(@@el_impact@@),p(@@el_clone@@),el('p',{class:'notice'},@@el_privacy@@),
  h(@@h_steps@@),p(@@s1@@),p(@@s2@@),p(@@s3@@),p(@@s4@@),p(@@s5@@),p(@@s6@@),
  h(@@h_other@@),p(@@acapela@@),p(@@apple@@),p(@@others@@),
  h(@@h_who@@),el('h4',{},@@h_user@@),p(@@who_user@@),el('h4',{},@@h_family@@),p(@@who_family@@),el('h4',{},@@h_pro@@),p(@@who_pro@@),
  el('p',{class:'notice'},@@checked@@),h(@@h_refs@@),...CUSTOM_REFS.map(([t,u])=>el('p',{class:'ref'},t.replace('{nd}',nd),link(u)))];
 openDialog(@@btn@@,body,[button(@@btn_config@@,elevenDialog),button(tr('Tornar','Volver'),back,'primary')]);dialogBack=back;
}
function elevenDialog(){
 const back=customVoicesDialog,locale=prefs().ui;
 const key=el('input',{type:'password',autocomplete:'off',spellcheck:'false',maxlength:200,placeholder:custom.configured()?'••••'+custom.conf.key.slice(-4):''});
 const model=selectControl([['eleven_v4_turbo',@@m_turbo@@],['eleven_v4',@@m_v4@@]],custom.conf.model,v=>{if(custom.configured()){custom.save({model:v});updateCache();}});
 const status=el('p',{class:'notice',role:'status'}),error=el('p',{class:'error-text',role:'alert'});let usageText='',cacheCount=null;
 const forget=button(@@btn_forget@@,()=>confirmDialog(@@btn_forget@@,@@forget_text@@,()=>{speech.stop();custom.forget();loadVoices();notify(@@msg_forgot@@);elevenDialog();},elevenDialog),'danger');
 const prepare=button(@@btn_prepare@@,()=>prepareAll(),'','download'),clearCache=button(@@btn_clearcache@@,()=>KeryxCustom.store.clear('tts:').then(()=>{notify(@@msg_cache_cleared@@);updateCache();}).catch(()=>{}));
 function renderStatus(){if(!status.isConnected)return;status.textContent=custom.configured()?[@@st_saved@@+' (…'+custom.conf.key.slice(-4)+')',@@st_voices@@+': '+custom.conf.voices.length,usageText,cacheCount==null?'':@@st_cache@@+': '+cacheCount].filter(Boolean).join(' · '):@@st_none@@;forget.hidden=!custom.configured();prepare.hidden=!custom.configured();clearCache.hidden=!cacheCount;if($('dialog').open)reflowDialog();}
 function updateCache(){KeryxCustom.store.keys('tts:').then(k=>{cacheCount=k.length;renderStatus();}).catch(()=>{});}
 async function refreshUsage(){const u=await KeryxCustom.usage(custom.conf.key);usageText=u?@@st_usage@@+': '+u.used.toLocaleString(locale)+' / '+u.limit.toLocaleString(locale):'';renderStatus();}
 async function save(){const value=key.value.trim()||custom.conf.key;error.textContent='';if(!value){error.textContent=@@msg_empty@@;return;}status.textContent=@@msg_checking@@;
  try{const voices=await KeryxCustom.listVoices(value);custom.save({key:value,model:model.value,voices});key.value='';key.placeholder='••••'+value.slice(-4);loadVoices();notify(@@msg_saved@@);renderStatus();refreshUsage();}
  catch(e){error.textContent=cloudMessage(e?.code);renderStatus();}}
 function prepareAll(){
  const lang=prefs().lang,voice=chosenVoice(lang);if(voice?.engine!=='eleven'){notify(@@msg_novoice@@);return;}
  const texts=[...new Set(profile().phrases.filter(x=>!recordings.has(recordingKey(db.active,x.id,lang))).map(x=>(x.texts[lang]||'').trim()).filter(Boolean))];if(!texts.length){notify(@@msg_nophrases@@);return;}
  const chars=texts.reduce((n,x)=>n+x.length,0);
  confirmDialog(@@btn_prepare@@,@@prep_phrases@@+': '+texts.length+' · '+@@prep_chars@@+': '+chars.toLocaleString(locale)+'. '+@@prep_spend@@,async()=>{
   elevenDialog();let done=0;notify(@@msg_preparing@@);
   for(const x of texts){try{await custom.audio(W.forSpeech(x),voice,prefs(),true);done++;}catch(e){notify(cloudMessage(e?.code)+' '+@@msg_prepared@@+': '+done+' / '+texts.length);return;}}
   notify(@@msg_prepared@@+': '+done+' / '+texts.length);if($('dialog').open&&$('dialog-title').textContent==='ElevenLabs')elevenDialog();
  },elevenDialog);
 }
 const body=[el('p',{class:'notice'},@@cfg_intro@@),field(@@cfg_key@@,key,@@cfg_key_hint@@),field(@@cfg_model@@,model),status,error,el('div',{class:'button-row'},button(@@btn_save@@,save,'primary','check'),forget),el('p',{class:'prose'},@@prep_hint@@),el('div',{class:'button-row'},prepare,clearCache)];
 openDialog('ElevenLabs',body,[button(tr('Tornar','Volver'),back,'primary')]);dialogBack=back;renderStatus();updateCache();if(custom.configured())refreshUsage();
}
function blobBase64(blob){return new Promise((resolve,reject)=>{const r=new FileReader();r.onload=()=>resolve(String(r.result).slice(String(r.result).indexOf(',')+1));r.onerror=()=>reject(r.error);r.readAsDataURL(blob);});}
function recordingsDialog(){
 const back=customVoicesDialog,prefix='rec:'+db.active+':',count=el('p',{class:'notice',role:'status'});
 const mine=()=>[...recordings].filter(k=>k.startsWith(prefix));
 const update=()=>{count.textContent=@@b_count@@+': '+mine().length;};
 async function exportAll(){
  const keys=mine();if(!keys.length){notify(@@b_none@@);return;}const items=[];
  for(const k of keys){const cut=k.lastIndexOf(':'),phrase=k.slice(prefix.length,cut),lang=k.slice(cut+1);try{const blob=await KeryxCustom.store.get(k);if(!blob)continue;const ph=profile().phrases.find(x=>x.id===phrase);items.push({phrase,lang,text:ph?.texts[lang]||'',type:blob.type||'audio/webm',data:await blobBase64(blob)});}catch{}}
  const out=JSON.stringify({format:'utac-keryx-recordings',version:1,created:new Date().toISOString(),profile:profile().name,items});
  const a=el('a',{href:URL.createObjectURL(new Blob([out],{type:'application/json'})),download:('keryx-gravacions-'+profile().name).replace(/[\\/:*?"<>|]+/g,'-').slice(0,60)+'.json'});document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},1000);
 }
 function importAll(){
  const input=el('input',{type:'file',accept:'.json,application/json',hidden:true});document.body.append(input);
  input.addEventListener('change',async()=>{
   const f=input.files[0];input.remove();if(!f)return;let raw;
   try{if(f.size>200e6)throw Error('size');raw=JSON.parse(await f.text());if(raw?.format!=='utac-keryx-recordings'||raw.version!==1||!Array.isArray(raw.items))throw Error('format');}catch{notify(@@b_bad@@);return;}
   let done=0,skipped=0;
   for(const it of raw.items.slice(0,5000)){
    try{
     if(!C.LANGUAGE_IDS.includes(it?.lang)||typeof it.data!=='string'||typeof it.type!=='string'||!/^audio\/[\w.+-]+(;.*)?$/.test(it.type))throw Error('item');
     const ph=profile().phrases.find(x=>x.id===it.phrase)||(typeof it.text==='string'&&it.text.trim()?profile().phrases.find(x=>(x.texts[it.lang]||'').trim()===it.text.trim()):null);if(!ph){skipped++;continue;}
     const bin=atob(it.data),bytes=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);if(!bytes.length||bytes.length>10e6)throw Error('size');
     const k=recordingKey(db.active,ph.id,it.lang);await KeryxCustom.store.put(k,new Blob([bytes],{type:it.type}));recordings.add(k);done++;
    }catch{skipped++;}
   }
   notify(@@b_done@@+': '+done+(skipped?' · '+@@b_skipped@@+': '+skipped:''));update();
  });input.click();
 }
 openDialog(@@btn_backup@@,[el('p',{class:'prose'},@@b_intro@@),count,el('div',{class:'button-row'},button(@@b_export@@,exportAll,'primary','download'),button(@@b_import@@,importAll,'','upload'))],[button(tr('Tornar','Volver'),back,'primary')]);dialogBack=back;update();
}
function recordingSection(phraseId,lang){
 const key=recordingKey(db.active,phraseId,lang),st={blob:null,removed:false,recorder:null,stream:null,timer:null,watch:null,commit:false};
 const status=el('p',{class:'muted',role:'status'}),has=()=>!st.removed&&!!(st.blob||recordings.has(key));
 const start=async()=>{
  if(!navigator.mediaDevices?.getUserMedia||!globalThis.MediaRecorder){notify(@@r_unsupported@@);return;}speech.stop();
  try{st.stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});}catch{notify(@@r_mic_error@@);return;}
  const chunks=[],r=new MediaRecorder(st.stream);st.recorder=r;
  r.ondataavailable=e=>{if(e.data?.size)chunks.push(e.data);};
  r.onstop=()=>{clearTimeout(st.timer);clearInterval(st.watch);st.stream?.getTracks().forEach(t=>t.stop());st.stream=null;st.recorder=null;const blob=new Blob(chunks,{type:r.mimeType||chunks[0]?.type||'audio/webm'});if(blob.size){st.blob=blob;st.removed=false;}if(st.commit)persistRec();else update();};
  r.start();st.timer=setTimeout(halt,60000);st.watch=setInterval(()=>{if(!status.isConnected&&!st.commit)release();},1000);update();
 };
 const halt=()=>{if(st.recorder?.state==='recording')st.recorder.stop();};
 const pick=()=>{const input=el('input',{type:'file',accept:'audio/*',hidden:true});document.body.append(input);input.addEventListener('change',()=>{const f=input.files[0];input.remove();if(!f)return;if(f.size>10e6||!(/^audio\//.test(f.type)||/\.(mp3|m4a|aac|wav|ogg|oga|opus|webm|flac)$/i.test(f.name))){notify(@@r_bad_file@@);return;}st.blob=f;st.removed=false;update();});input.click();};
 // Stops the microphone without keeping the recording (the dialog was closed or replaced).
 const release=()=>{clearTimeout(st.timer);clearInterval(st.watch);if(st.recorder){st.recorder.onstop=null;try{st.recorder.stop();}catch{}st.recorder=null;}st.stream?.getTracks().forEach(t=>t.stop());st.stream=null;};
 const persistRec=()=>{if(st.blob){KeryxCustom.store.put(key,st.blob).then(()=>recordings.add(key)).catch(()=>notify(@@r_save_error@@));}else if(st.removed){recordings.delete(key);KeryxCustom.store.del(key).catch(()=>{});}};
 const rec=button(@@r_record@@,()=>start(),'soft'),stop=button(@@r_stop@@,halt,'danger','stop'),
  listen=button(@@r_listen@@,()=>speech.play(()=>st.blob||KeryxCustom.store.get(key),prefs(),()=>{},()=>{speechChanged('error');notify(@@r_play_error@@);}),'','speak'),
  imp=button(@@r_import@@,pick,'','upload'),del=button(@@r_delete@@,()=>{speech.stop();st.blob=null;st.removed=true;update();},'danger');
 function update(){status.textContent=st.recorder?@@r_recording@@:st.blob?@@r_new@@:st.removed&&recordings.has(key)?@@r_removed@@:has()?@@r_saved@@:@@r_none@@;rec.hidden=!!st.recorder;stop.hidden=!st.recorder;listen.hidden=!has()||!!st.recorder;imp.hidden=!!st.recorder;del.hidden=!has()||!!st.recorder;if(status.isConnected&&$('dialog').open)reflowDialog();}
 return{nodes:[el('h3',{},@@r_title@@),el('p',{class:'muted'},@@r_hint@@),status,el('div',{class:'button-row'},rec,stop,listen,imp,del)],init:update,
  commit(){if(st.recorder){st.commit=true;halt();}else persistRec();},
  dispose(){if(!st.commit)release();}};
}
"""
DIALOGS=fill(DIALOGS).replace('__REFS__',json.dumps(REFS,ensure_ascii=False))
rep("function galicianNotice(){",DIALOGS+"function galicianNotice(){")

open(dst,'w',encoding='utf-8',newline='').write(s)
print('ok',dst)
