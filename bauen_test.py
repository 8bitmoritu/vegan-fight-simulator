import json,re
def lies(p): return open(p,encoding='utf-8',newline='').read()
def schreib(p,s): open(p,'w',encoding='utf-8',newline='').write(s)
def ers(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
R='/home/claude/vegan-fight-simulator/'
W='parent.postMessage("vfs-weiter","*")'
ZS='<script>'+r'''(function(){
var W=window,rA=W.requestAnimationFrame.bind(W),cA=W.cancelAnimationFrame.bind(W),sT=W.setTimeout.bind(W),cT=W.clearTimeout.bind(W),pn=performance.now.bind(performance),dn=Date.now.bind(Date);
var p=false,t0=0,d0=0,off=0,doff=0;
performance.now=function(){return(p?t0:pn())-off};
Date.now=function(){return(p?d0:dn())-doff};
var rid=0,pend=new Map();
function go(id){var o=pend.get(id);o.real=rA(function(t){pend.delete(id);o.cb(t-off)})}
W.requestAnimationFrame=function(cb){var id=++rid;pend.set(id,{cb:cb,real:0});if(!p)go(id);return id};
W.cancelAnimationFrame=function(id){var o=pend.get(id);if(o){cA(o.real);pend.delete(id)}};
var tid=0,tm=new Map();
function arm(id){var o=tm.get(id);o.start=pn();o.real=sT(function(){if(o.iv){o.rem=o.delay;arm(id)}else tm.delete(id);o.cb.apply(W,o.args)},o.rem)}
function mk(iv){return function(cb,delay){if(typeof cb!=="function")return(iv?W.__sI:W.__sT)(cb,delay);var a=[].slice.call(arguments,2),d=Math.max(0,+delay||0),id=++tid;tm.set(id,{cb:cb,args:a,delay:d,rem:d,iv:iv,real:0,start:0});if(!p)arm(id);else tm.get(id).start=0;return id}}
W.__sT=W.setTimeout;W.__sI=W.setInterval;
W.setTimeout=mk(false);W.setInterval=mk(true);
W.clearTimeout=W.clearInterval=function(id){var o=tm.get(id);if(o){cT(o.real);tm.delete(id)}else cT(id)};
var ACs=[];
["AudioContext","webkitAudioContext"].forEach(function(n){var C=W[n];if(!C||C.__vfs)return;var K=class extends C{constructor(){super(...arguments);ACs.push({c:this,was:false});if(p){try{this.suspend()}catch(e){}}}};K.__vfs=1;W[n]=K});
var anis=[];
W.__vfsPause=function(f){f=!!f;if(f===p)return;
 if(f){t0=pn();d0=dn();p=true;
  pend.forEach(function(o){cA(o.real)});
  tm.forEach(function(o){if(o.start){o.rem=Math.max(0,o.rem-(t0-o.start));cT(o.real);o.start=0}});
  ACs.forEach(function(a){a.was=a.c.state==="running";if(a.was)try{a.c.suspend()}catch(e){}});
  try{anis=document.getAnimations().filter(function(x){return x.playState==="running"});anis.forEach(function(x){x.pause()})}catch(e){}
 }else{var now=pn();off+=now-t0;doff+=dn()-d0;p=false;
  pend.forEach(function(o,id){go(id)});
  tm.forEach(function(o,id){arm(id)});
  ACs.forEach(function(a){if(a.was)try{a.c.resume()}catch(e){}});
  anis.forEach(function(x){try{x.play()}catch(e){}});anis=[];
 }};
try{if(parent!==W&&parent.__vfsP){t0=pn();d0=dn();p=true}}catch(e){}
/* Lautstaerke (Menue "Sounds"): alles, was zum Ausgang geht, laeuft ueber einen Regler; Knoten mit __vfsMusik ueber den fuer Musik, alles andere ueber den fuer Geraeusche */
var AN=W.AudioNode;
if(AN&&!AN.prototype.__vfsVol){var co=AN.prototype.connect;AN.prototype.__vfsVol=1;
 AN.prototype.connect=function(z){var c=this.context;
  if(c&&z===c.destination){var art=this.__vfsMusik?"musik":"fx",B=c.__vfsBus||(c.__vfsBus={});
   if(!B[art]){var g=c.createGain(),v=100;try{var x=localStorage.getItem("vfs-vol-"+art);if(x!==null&&isFinite(+x))v=Math.max(0,Math.min(100,+x))}catch(e){}g.gain.value=v*v/1e4;co.call(g,c.destination);B[art]=g}
   co.call(this,B[art]);return z}
  return co.apply(this,arguments)}}
})();'''+'</script>'
k=lies(R+'level/klassenzimmer.html')
k=ers(k,'run++;redet=false;c.style.display="none";c2.style.display="none"}','run++;redet=false;c.style.display="none";c2.style.display="none";'+W+'}')
k=k.replace('@@SND:beamer@@',lies(R+'sounds/beamer.b64').strip())
k=ers(k,'<button id="go">','<button id="go" style="display:none">')
FONT=lies(R+'fonts/pixel.b64').strip()
STORY=json.loads(lies(R+'story/texte.json'))   # Platzhalter bzw. Texte der Story-Screens
STORYJS=json.dumps(STORY,ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
k=k.replace('@@FONT@@',FONT)
f=lies(R+'level/fahrrad.html').replace('@@FONT@@',FONT)
for n_ in('rad_oben','rad_unten','rad_glitzer','rad_knall','rad_bahn','handy_an','senden','tippen_hell','rad_schloss'):f=ers(f,'@@SND:'+n_+'@@',lies(R+'sounds/'+n_+'.b64').strip())
f=ers(f,'Tippen für neuen Versuch','Tippen für weiter')
f=ers(f,'k==="enter"&&S.fertig&&S.ende>E_FERTIG)neu()','k==="enter"&&S.fertig&&S.ende>E_FERTIG)'+W)
f=ers(f,'{if(S.fertig&&S.ende>E_FERTIG)neu()});','{if(S.fertig&&S.ende>E_FERTIG)'+W+'});')
m=lies(R+'level/moritz-minigame.html').replace('@@FONT@@',FONT)   # Moritz-Minigame (noch nicht im Spiel), Hochformat
for n_ in('gras','weg','stein','wasser_plumps','kuss','ente_quack','laura_reden'):m=ers(m,'@@SND:'+n_+'@@',lies(R+'sounds/'+n_+'.b64').strip())
s=lies('spiel.html')
s=ers(s,'const SAVE="laura-save-v1";','const SAVE="laura-test-menue";')
s=ers(s,'\nload();laura();\n','\nlaura();\n')
s=ers(s,'[location.hash]','[window.VFS_HASH]')
s=ers(s,'location.hash==="#karlsaue"','window.VFS_HASH==="#karlsaue"')
s=ers(s,'location.hash==="#bahn"','window.VFS_HASH==="#bahn"')
s=ers(s,'==="#karlsaue"){showWorld(false)','==="#karlsaue"){ENEMIES.forEach(e=>e.done=true);showWorld(false)')
s=ers(s,'==="#bahn"){showWorld(false)','==="#bahn"){ENEMIES.forEach(e=>e.done=true);showWorld(false)')
s=ers(s,'else showWorld(true)}catch(e)','else{showWorld(true);if(window.VFS_HASH==="#strasse")endCut()}}catch(e)')
assert s.count('<head>')==1
k,f,s,m=[ers(x,'<head>','<head>'+ZS) for x in (k,f,s,m)]
daten=json.dumps([k,f,s,m],ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
html=r'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no,viewport-fit=cover">
<title>Vegan Fight Simulator (Testfassung mit Menü)</title>
<style>
@font-face{font-family:VFSPixel;src:url(data:font/woff;base64,@@FONT@@) format("woff");font-weight:100 900;font-display:block}
html,body{margin:0;height:100%;overflow:hidden}
body{position:fixed;inset:0;height:auto;background:#141816;font-family:VFSPixel,"Courier New",monospace}
iframe{display:block;border:0;width:100%;height:100%}
#mbtn{position:fixed;top:6px;right:6px;z-index:2147483646;background:rgba(20,24,22,.78);color:#ffd54a;border:2px solid #ffd54a;border-radius:6px;font:bold 14px VFSPixel,"Courier New",monospace;padding:4px 9px;cursor:pointer;opacity:.75}
#mbtn:hover{opacity:1}
#home{position:fixed;inset:0;z-index:2147483640;display:none;flex-direction:column;align-items:center;justify-content:center;gap:4vh;padding:12px;box-sizing:border-box;background:#7fd0ff;overflow:hidden}
#home.auf{display:flex}
#hbg{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated;display:block}
#titel{width:min(96vw,calc(36vh*2.18),900px);image-rendering:pixelated;display:block;position:relative}
#hknoepfe{display:flex;flex-direction:column;gap:14px;width:min(80vw,340px);position:relative}
#hknoepfe button{font:bold 20px VFSPixel,"Courier New",monospace;letter-spacing:.08em;color:#141816;background:#ffd54a;border:4px solid #141816;box-shadow:0 5px 0 #7a4e00,0 0 0 3px #ffd54a;padding:14px 10px;cursor:pointer;text-transform:uppercase}
#hknoepfe button:active{transform:translateY(3px);box-shadow:0 2px 0 #7a4e00,0 0 0 3px #ffd54a}
#hknoepfe button.aus{background:#6b726c;color:#3a403b;box-shadow:0 5px 0 #353a36,0 0 0 3px #6b726c;cursor:not-allowed}
#hhinweis{position:relative;min-height:1.4em;font:bold 14px VFSPixel,"Courier New",monospace;color:#eef0e8;text-align:center}
#hgate{position:fixed;inset:0;z-index:2147483641;background:#000;color:#eef0e8;display:flex;align-items:center;justify-content:center;font:bold 20px VFSPixel,"Courier New",monospace;letter-spacing:.14em;cursor:pointer;touch-action:manipulation;transition:opacity .9s ease}
#hgate span{animation:bitteT 1.2s ease-in-out infinite alternate}
@keyframes bitteT{from{opacity:.35}to{opacity:1}}
#hgate.weg{opacity:0;pointer-events:none}
#hhint{position:absolute;top:max(10px,env(safe-area-inset-top,0px));left:50%;transform:translateX(-50%);width:min(90vw,460px);text-align:center;color:#ffd54a;font:bold 13px/1.5 VFSPixel,"Courier New",monospace;letter-spacing:.06em;pointer-events:none}
#hhint svg{display:block;margin:0 auto 8px;width:40px;height:40px;fill:#ffd54a;shape-rendering:crispEdges;animation:hpfeil .9s ease-in-out infinite alternate}
#hhint b{color:#eef0e8}
@keyframes hpfeil{from{transform:translateY(6px)}to{transform:translateY(-4px)}}
#hfade{position:fixed;inset:0;z-index:2147483642;background:#000;opacity:0;pointer-events:none}
#hmini{position:absolute;inset:0;background:rgba(14,18,16,.96);display:none;flex-direction:column;align-items:center;justify-content:center;gap:14px;z-index:2}
#hmini.auf{display:flex;flex-direction:row;flex-wrap:wrap;align-content:center;padding:10px 6%;overflow:auto}
#hmini h2{width:100%;text-align:center}
#hzur{position:fixed;top:6px;right:50px;z-index:2147483646;display:none;background:rgba(20,24,22,.78);color:#eef0e8;border:2px solid #eef0e8;border-radius:6px;font:bold 14px VFSPixel,"Courier New",monospace;padding:4px 9px;cursor:pointer;opacity:.75}
@media (orientation:portrait){#hzur{right:110px}}
#hton{position:fixed;inset:0;z-index:2147483645;background:rgba(14,18,16,.96);display:none;flex-direction:column;align-items:center;justify-content:center;gap:18px;color:#eef0e8;font:bold 18px VFSPixel,"Courier New",monospace}
#hton.auf{display:flex}
#hton h2{margin:0;color:#ffd54a;font:bold 22px VFSPixel,"Courier New",monospace}
#hton label{display:flex;flex-direction:column;gap:8px;width:min(80vw,340px)}
#hton label b{align-self:flex-end;color:#ffd54a;margin-top:-1.6em}
#hton input{width:100%;height:32px;margin:0;accent-color:#ffd54a;cursor:pointer;touch-action:none}
#hton button{font:bold 18px VFSPixel,"Courier New",monospace;color:#eef0e8;background:#1f2a24;border:3px solid #eef0e8;padding:10px 22px;cursor:pointer}
@media (max-height:520px){#hton{gap:10px}}
@media (orientation:landscape) and (max-height:520px){#home{gap:2vh}#hknoepfe{flex-direction:row;width:min(88vw,640px);gap:12px}#hknoepfe button{flex:1;font-size:15px;padding:10px 6px}#titel{width:min(96vw,calc(52vh*2.18),900px)}}
#hmini h2{margin:0;color:#ffd54a;font:bold 22px VFSPixel,"Courier New",monospace}
#hmini button{font:bold 18px VFSPixel,"Courier New",monospace;color:#eef0e8;background:#1f2a24;border:3px solid #eef0e8;padding:10px 22px;cursor:pointer}
@media (orientation:landscape){iframe{width:calc(100% - 40px)}#mbtn{font-size:0;width:32px;padding:3px 0}#mbtn::before{content:"☰";font-size:16px}}
@media (orientation:portrait){iframe{height:calc(100% - 40px);margin-top:40px}}
#menue{position:fixed;inset:0;z-index:2147483647;background:rgba(14,18,16,.97);color:#eef0e8;display:none;overflow:auto;padding:18px;box-sizing:border-box}
#menue.auf{display:block}
#menue h1{margin:0 0 4px;font-size:22px;color:#ffd54a}
#menue p{margin:0 0 14px;font-size:13px;color:#9aa49c}
#menue h2{font-size:13px;color:#8ed8d0;margin:16px 0 6px;text-transform:uppercase;letter-spacing:.08em}
.raster{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;max-width:900px}
.raster button{font:bold 15px VFSPixel,"Courier New",monospace;color:#eef0e8;background:#1f2a24;border:2px solid #eef0e8;border-radius:6px;padding:10px;text-align:left;cursor:pointer}
.raster button:hover{background:#2c3d34;border-color:#ffd54a}
.raster button small{display:block;font-weight:normal;color:#9aa49c;margin-top:3px;font-size:12px}
#zhome{position:sticky;top:0;float:right;margin-right:8px;font:bold 14px VFSPixel,"Courier New",monospace;color:#ffd54a;background:#141816;border:2px solid #ffd54a;border-radius:6px;padding:6px 12px;cursor:pointer}
#zu{position:sticky;top:0;float:right;font:bold 14px VFSPixel,"Courier New",monospace;color:#141816;background:#ffd54a;border:0;border-radius:6px;padding:8px 14px;cursor:pointer}
#story{position:fixed;inset:0;z-index:2147483643;background:#000;color:#eef0e8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;padding:8vh 8vw;box-sizing:border-box;opacity:0;transition:opacity .6s ease;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none;outline:none;text-align:center;font-family:VFSPixel,"Courier New",monospace}
#story.an{opacity:1}
#story .sk,#story .sl,#story .st,#story .sw{transition:opacity .5s ease}
#story .sk{font-size:30px;font-weight:bold;color:#ffd54a;letter-spacing:.14em;text-transform:uppercase}
#story .sl{width:min(60vw,300px);height:4px;background:#ffd54a}
#story .st{max-width:min(86vw,640px);font-size:20px;font-weight:bold;line-height:1.9;min-height:3.8em;text-align:left;white-space:pre-wrap}
#story .sk:empty,#story .sk:empty+.sl{display:none}
#story .su{visibility:hidden}
#story .sc{display:inline-block;width:.55em;height:.9em;margin:0 1px;background:#eef0e8;vertical-align:-.08em;animation:storyCur .5s steps(1) infinite}
@keyframes storyCur{50%{opacity:0}}
#story.fertig .sc{visibility:hidden;animation:none}
#story .sw{position:absolute;left:0;right:0;bottom:7vh;font-size:20px;font-weight:bold;letter-spacing:.14em;color:#9aa49c;opacity:0}
#story.fertig .sw{opacity:1;animation:bitteT 1.2s ease-in-out infinite alternate}
#story.zu .sk,#story.zu .sl,#story.zu .st{opacity:0}
#story.zu .sw{animation:none;opacity:0}
@media (min-width:700px){#story .sk{font-size:40px}#story .st,#story .sw{font-size:30px}}
@media (max-height:520px){#story{gap:12px;padding:4vh 8vw}#story .sk{font-size:20px}#story .st{font-size:20px;line-height:1.6;min-height:0}#story .sw{bottom:4vh}}
#dreh{position:fixed;inset:0;z-index:2147483647;background:#000;color:#eef0e8;display:none;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;padding:0 8vw;font:bold 20px/1.5 VFSPixel,"Courier New",monospace;letter-spacing:.08em;touch-action:none}
#dreh.auf{display:flex}
#dreh span{font-size:54px;display:block;animation:drehT 1.6s ease-in-out infinite alternate}
@keyframes drehT{from{transform:rotate(0)}to{transform:rotate(-90deg)}}
#dreh.hoch span{animation-name:drehH}
@keyframes drehH{from{transform:rotate(-90deg)}to{transform:rotate(0)}}
#dreh small{display:block;font-size:13px;opacity:.6;letter-spacing:.05em}
</style><script>try{document.fonts.load("10px VFSPixel")}catch(e){}</script>
</head><body>
<button id="mbtn" type="button" title="Hauptmenü (Esc)">☰ Menü</button><button id="hzur" type="button">Zurück</button>
<div id="dreh"><span>📱</span><b id="drehT">Bitte das Handy quer halten</b><small>Das Spiel ist pausiert.</small></div>
<div id="hfade"></div><div id="hgate"><div id="hhint"><svg viewBox="0 0 9 9" aria-hidden="true"><path d="M4 0h1v1H4zM3 1h3v1H3zM2 2h5v1H2zM1 3h7v1H1zM0 4h9v1H0zM3 5h3v4H3z"/></svg>Für mehr Immersion:<br><b>Blende die Symbolleiste deines Browsers aus.</b></div><span>Bitte tippen</span></div><div id="home"><canvas id="hbg" width="160" height="100"></canvas><canvas id="titel" width="96" height="44"></canvas><div id="hknoepfe"><button type="button" id="hstory">Story Mode</button><button type="button" id="hmbtn" class="aus" aria-disabled="true">Minispiele</button><button type="button" id="htbtn">Sounds</button></div><div id="hhinweis"></div>
<div id="hmini"><h2>Minispiele</h2><button type="button" id="hfahrrad">Fahrrad</button><button type="button" data-mini="10">Moritz-Minigame</button><button type="button" data-mini="4">Kampf: Herbert</button><button type="button" data-mini="5">Kampf: Dietrich Herz</button><button type="button" data-mini="6">Kampf: Lars</button><button type="button" id="hzurueck">Zurück</button></div>
</div>
<div id="hton"><h2>Sounds</h2><label>Musik <b id="vmusikz"></b><input type="range" id="vmusik" min="0" max="100" step="5"></label><label>Geräusche <b id="vfxz"></b><input type="range" id="vfx" min="0" max="100" step="5"></label><button type="button" id="htzurueck">Zurück</button></div>
<div id="menue"><button id="zu" type="button">Weiter spielen ✕</button><button id="zhome" type="button">⌂ Startbildschirm</button>
<h1>Hauptmenü</h1><p>Testfassung: jedes Level und jeden Kampf einzeln starten. Ein Klick startet das Level neu und frisch. Tastenkürzel: Esc.</p>
<div id="liste"></div></div>
<script>
const LEVEL='''+daten+r''';
/* [Gruppe, Name, Hinweis, Quelle (Index in LEVEL), Startmarke fürs Hauptspiel] */
const EINTRAEGE=[
 ["Start","Klassenzimmer","Zwischensequenz",0,""],
 ["Start","Fahrrad","Minigame",1,""],
 ["Hauptspiel","Intro","Kassel, Beginn der Straße",2,""],
 ["Hauptspiel","Königsstraße","Straße ohne Intro",2,"#strasse"],
 ["Kämpfe","Herbert","Kampf 1",2,"#herbert"],
 ["Kämpfe","Dietrich Herz","Kampf 2",2,"#dietrich"],
 ["Kämpfe","Lars","Kampf 3",2,"#lars"],
 ["Weitere Level","Bahn","Fahrt nach der Königsstraße",2,"#bahn"],
 ["Weitere Level","Karlsaue","Park",2,"#karlsaue"],
 ["Start","Fahrrad fertig","Ankunft: Moritz schließt das Rad an, Chat mit Laura",1,"#fertig"],
 ["Noch nicht im Spiel","Moritz-Minigame","Moritz über Straßen und Schienen",3,""]];
/* Nach diesen Einträgen geht es von selbst weiter (Index in EINTRAEGE): Klassenzimmer, Fahrrad und Fahrrad fertig führen zum nächsten Level */
const WEITER={0:1,1:2,9:2};
try{if(navigator.audioSession)navigator.audioSession.type="playback"}catch(x){}
let nr=0,rahmen=null;
/* Startbildschirm */
/* Musik des Startbildschirms (Ton startet nach dem ersten Tippen, so erlaubt es der Browser) */
const MSTART="@@SND:musik_start@@";
let mAC=null,mBuf=null,mSrc=null,mGain=null,mWill=false,GATE=1;   /* GATE: der Schirm "Bitte tippen" steht noch, dann gibt es noch keine Musik */
try{if(navigator.audioSession)navigator.audioSession.type="playback"}catch(x){}
function mCtx(){if(!mAC){const C=window.AudioContext||window.webkitAudioContext;mAC=new C();mGain=mAC.createGain();mGain.__vfsMusik=1;mGain.gain.value=0;mGain.connect(mAC.destination)}return mAC}
function mLade(){if(!mBuf){const b=atob(MSTART),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);mBuf=new Promise((ok,no)=>{const p=mCtx().decodeAudioData(u.buffer,ok,no);if(p&&p.catch)p.catch(no)})}return mBuf}
async function musikAn(){if(GATE){try{mLade().catch(()=>{});kLade().catch(()=>{})}catch(x){}return}mWill=true;try{kLade().catch(()=>{});const a=mCtx();if(a.state!=="running")a.resume();const buf=await mLade();if(!mWill||mSrc)return;mSrc=a.createBufferSource();mSrc.buffer=buf;mSrc.loop=true;mSrc.connect(mGain);mSrc.start();mGain.gain.cancelScheduledValues(a.currentTime);mGain.gain.setTargetAtTime(mStumm?0:.3,a.currentTime,.4)}catch(x){}}
function musikAus(){mWill=false;if(!mSrc)return;const sr=mSrc;mSrc=null;try{mGain.gain.cancelScheduledValues(mAC.currentTime);mGain.gain.setTargetAtTime(0,mAC.currentTime,.15);setTimeout(()=>{try{sr.stop()}catch(x){}},700)}catch(x){}}
var tonAuf=false,mStumm=false;
["pointerup","touchend","click","keydown"].forEach(ev=>addEventListener(ev,e=>{if(tonAuf)return;if(mAC&&mAC.state!=="running")mAC.resume();if(document.getElementById("home").classList.contains("auf")&&!mSrc)musikAn()},{passive:true}));
/* Klick-Ton und Fremd-Ton (z. B. Beamer im Klassenzimmer) */
const MKLICK="@@SND:klick@@";let kBuf=null;
function kLade(){if(!kBuf){const b=atob(MKLICK),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);kBuf=new Promise((ok,no)=>{const p=mCtx().decodeAudioData(u.buffer,ok,no);if(p&&p.catch)p.catch(no)})}return kBuf}
async function klick(){try{const a=mCtx();if(a.state!=="running")a.resume();const buf=await kLade(),q=a.createBufferSource(),g=a.createGain();q.buffer=buf;g.gain.value=.8;q.connect(g);g.connect(a.destination);q.start()}catch(x){}}
const FREMD=[];function fremdReg(f){FREMD.push(f)}function fremdStopp(){FREMD.splice(0).forEach(f=>{try{f()}catch(x){}})}
const FERTIG="vfs-story-fertig";
function storyFertig(){try{return localStorage.getItem(FERTIG)==="1"}catch(x){return false}}
function setzeFertig(v){try{localStorage.setItem(FERTIG,v?"1":"0")}catch(x){}}
const GL={V:"10001,10001,10001,10001,10001,01010,00100",E:"11111,10000,10000,11110,10000,10000,11111",G:"01110,10001,10000,10111,10001,10001,01110",A:"01110,10001,10001,11111,10001,10001,10001",N:"10001,11001,10101,10101,10011,10001,10001",F:"11111,10000,10000,11110,10000,10000,10000",I:"01110,00100,00100,00100,00100,00100,01110",H:"10001,10001,10001,11111,10001,10001,10001",T:"11111,00100,00100,00100,00100,00100,00100",S:"01111,10000,10000,01110,00001,00001,11110",M:"10001,11011,10101,10101,10001,10001,10001",U:"10001,10001,10001,10001,10001,10001,01110",L:"10000,10000,10000,10000,10000,10000,11111",O:"01110,10001,10001,10001,10001,10001,01110",R:"11110,10001,10001,11110,10100,10010,10001"};
const TZ=["VEGAN FIGHT","SIMULATOR"],tc=document.getElementById("titel"),tg=tc.getContext("2d");let hraf=0;
function zeichneTitel(t){tg.clearRect(0,0,tc.width,tc.height);
 TZ.forEach((z,zi)=>{const breite=z.length*7-1,x0=Math.floor((tc.width-breite)/2),y0=4+zi*18;
  [...z].forEach((ch,i)=>{if(ch===" ")return;const g=GL[ch].split(","),w=Math.round(Math.sin(t*2.4+i*.7+zi*2)*1.6),x=x0+i*7+(Math.round(Math.cos(t*1.7+i*.9)*.9)),y=y0+w;
   const bits=[];g.forEach((row,r)=>[...row].forEach((v,c)=>{if(v==="1"){bits.push([c,r]);bits.push([c+1,r])}}));
   const px=(c,r,col)=>{tg.fillStyle=col;tg.fillRect(x+c,y+r,1,1)};
   bits.forEach(([c,r])=>px(c+1,r+2,"#5a3300"));
   bits.forEach(([c,r])=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)px(c+a,r+b,"#2a1600")});
   bits.forEach(([c,r])=>px(c,r,r<2?"#fff3a8":r<4?"#ffd54a":"#ff8a3c"))})})}
const bg=document.getElementById("hbg"),bx=bg.getContext("2d");
function bgGroesse(){const ps=Math.max(3,Math.round(Math.min(innerWidth,innerHeight)/80)),h=Math.max(60,Math.round(innerHeight/ps)),w=Math.max(60,Math.round(innerWidth/ps));if(bg.width!==w||bg.height!==h){bg.width=w;bg.height=h}}
const HIMMEL=["#46b4ff","#5cc0ff","#78ccff","#98c8ff","#b4baff","#c8b0ff","#e0a8ff","#f6a0e0","#ff9cc0","#ffb09a","#ffcc7a","#ffe063"];
/* Hintergrund: Landschaft wischt von rechts nach links, vier Szenerien gehen weich ineinander ueber */
const SZ=260,NS=4,SPEED=260/7,tcv=document.createElement("canvas"),tx=tcv.getContext("2d");
const hx=c=>[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)];
const P={};["sF=#a56cff","sN=#7a44e8","sA=#8a58f0","sB=#6a38d8","wF=#8fe86a","wN=#5fcf48","wA=#4fc03a","wB=#58cb44","mI=#6c5bd8","mS1=#5fd8ff","mS2=#2a86e8","mK=#d8f8ff","mG=#fff27a","bB=#6e8cff","bB2=#5a74e8","bW=#ffffff","bN=#35b07a","bA=#2fa06c","bC=#39b883"].forEach(s=>{const[k,v]=s.split("=");P[k]=hx(v)});
function setc(o,c){o[0]=c[0];o[1]=c[1];o[2]=c[2];o[3]=255}
function tri(x){x=((x%1)+1)%1;return x<.5?x*2:2-x*2}
let SUNX=0;
function pix(sc,wx,x,y,hz,h,t,o){o[3]=0;const k=y-hz;
 if(sc===0){const ft=hz-8+Math.sin(wx*.07)*5+Math.sin(wx*.19+1)*2,nt=hz+Math.sin(wx*.11+2)*3+3;if(y>=nt)setc(o,k<4?P.sN:(k%6<3?P.sA:P.sB));else if(y>=ft)setc(o,P.sF)}
 else if(sc===1){const ft=hz-10+Math.sin(wx*.05)*6+Math.sin(wx*.13)*2,nt=hz+2+Math.sin(wx*.09+1)*3;if(y>=nt)setc(o,k<5?P.wN:(k%6<3?P.wA:P.wB));else if(y>=ft)setc(o,P.wF)}
 else if(sc===2){const lx=((wx%SZ)+SZ)%SZ,d=(lx-182)/33;
  if(y<hz){if(Math.abs(d)<1&&y>=hz-Math.round(6*(1-d*d)))setc(o,P.mI)}
  else{const q=Math.min(1,k/Math.max(1,h-hz)),c=P.mS1,e=P.mS2;o[0]=c[0]+(e[0]-c[0])*q;o[1]=c[1]+(e[1]-c[1])*q;o[2]=c[2]+(e[2]-c[2])*q;o[3]=255;
   const v=Math.sin(k*.9+wx*.12+t*2.2)+Math.sin(k*.5-wx*.07+t*1.3);
   if(v>1.55||k===0)setc(o,P.mK);else if(Math.abs(x-SUNX)<8&&k<(h-hz)*.4&&((x*7+y*13+Math.floor(t*6))%5)===0)setc(o,P.mG)}}
 else{const ft=hz-8-18*tri(wx/52)-8*tri(wx/23+.3),nt=hz+Math.sin(wx*.08)*2+2;
  if(y>=nt)setc(o,k<4?P.bN:(k%6<3?P.bA:P.bC));
  else if(y>=ft){if(ft<hz-20&&y<ft+5)setc(o,P.bW);else setc(o,y>=ft+14?P.bB2:P.bB)}}}
const LC=[["#ff7ab8","#c8186a"],["#ff9a3c","#a8300a"],["#ffffff","#ff7ab8"],["#ffd54a","#e8403a"]];
function lilie(R,t,bx0,by,hh,ci,i){const[pc,dc]=LC[ci%4],sw=Math.round(Math.sin(t*1.4+i*1.7)*1.4),hx0=bx0+sw,hy=by-hh;
 for(let k=0;k<=hh;k++)R(bx0+Math.round(sw*k/hh),by-k,1,1,"#2f9a4a");
 R(bx0-3,by-3,3,1,"#3fc060");R(bx0-4,by-4,1,1,"#3fc060");R(bx0+1,by-5,3,1,"#3fc060");R(bx0+4,by-6,1,1,"#3fc060");
 const L=Math.max(3,Math.round(hh/3));
 for(let a=0;a<6;a++){const an=-Math.PI/2+a*Math.PI/3+(a%2?.2:-.2);for(let r=1;r<=L;r++){const px=hx0+Math.round(Math.cos(an)*r),py=hy+Math.round(Math.sin(an)*r*.85);R(px,py,1,1,pc);if(r>1&&r<L){const ox=Math.abs(Math.cos(an))>.6?0:1;R(px+ox,py+(ox?0:1),1,1,pc)}if(r===Math.ceil(L/2)&&a%2===0)R(px,py,1,1,dc)}}
 R(hx0,hy,1,1,"#ffe063");R(hx0-1,hy-1,1,1,"#e8403a");R(hx0+1,hy-1,1,1,"#e8403a");R(hx0+1,hy+1,1,1,"#ffe063")}
function lilien(R,t,ox,hz,h,lst,i){lst.forEach(([lx,fy,ci],n)=>{const by=Math.min(h-1,hz+Math.round((h-hz)*fy));lilie(R,t,ox+lx,by,Math.round(7+(by-hz)*.16),ci,n+i*5)})}
function baum(R,x,b,s){R(x,b-6-s,2,6+s,"#8a5a2b");const r=5+s;for(let dy=-r;dy<=r;dy++)for(let dx=-r;dx<=r;dx++){const d=Math.hypot(dx,dy*1.1);if(d<=r)R(x+1+dx,b-8-s-r+dy+r,1,1,d>r-2&&dx+dy>0?"#1f8a3a":(dx+dy<-r*.6?"#5fd860":"#2fa84a"))}}
function tanne(R,x,b,s){R(x,b-3,2,3,"#6a4a2a");for(let k=0;k<4;k++){const w=2+k*2+s,y=b-4-(3-k)*4-s;R(x+1-Math.floor(w/2),y,w,4,k%2?"#1f7a4a":"#2fa862");R(x+1-Math.floor(w/2)+1,y,2,1,"#ffffff")}}
function boot(R,x,y,s,t){R(x-6*s,y,12*s,2*s,"#e8403a");R(x-5*s,y,10*s,1,"#ffffff");R(x,y-9*s,1,9*s,"#6a4a2a");for(let k=0;k<7*s;k++){R(x+1,y-8*s+k,Math.max(1,Math.round(k*.7)),1,"#ffffff");R(x-1-Math.floor(k*.5),y-8*s+k,Math.max(1,Math.floor(k*.5)),1,"#f4f0ff")}R(x+1,y-9*s,3,1,"#ffe063")}
function moewe(R,x,y,t,i){const f=Math.sin(t*5+i*2)>0;R(x,y,1,1,"#fff");if(f){R(x-2,y-1,2,1,"#fff");R(x+1,y-1,2,1,"#fff")}else{R(x-2,y+1,2,1,"#fff");R(x+1,y+1,2,1,"#fff")}R(x-1,y,1,1,"#fff");R(x+1,y,1,1,"#fff")}
const OBJ=[
 (R,t,ox,hz,h,i)=>{[[14,"#e8403a"],[40,"#ff7a2a"],[68,"#c8309a"],[96,"#e8403a"],[126,"#ff7a2a"],[152,"#e8403a"],[178,"#c8309a"],[204,"#e8403a"]].forEach(([lx,rc])=>{const wx=i*SZ+lx,b=Math.min(Math.round(hz-8+Math.sin(wx*.07)*5+Math.sin(wx*.19+1)*2)+6,hz+1),x=ox+lx;R(x,b-7,8,7,"#fff0b8");R(x+1,b-5,2,2,"#46b4ff");R(x+5,b-5,2,2,"#46b4ff");R(x-1,b-9,10,2,rc);R(x+1,b-11,6,2,rc);R(x+3,b-12,2,1,rc)});
  lilien(R,t,ox,hz,h,[[14,.88,0],[52,.97,1],[96,.9,2],[140,.985,3],[184,.92,0],[226,.975,1]],i)},
 (R,t,ox,hz,h,i)=>{[[22,1],[58,0],[98,2],[150,0],[196,1]].forEach(([lx,s])=>baum(R,ox+lx,hz+4,s));
  lilien(R,t,ox,hz,h,[[8,.55,2],[34,.9,0],[66,.72,1],[104,.97,3],[132,.6,0],[168,.88,2],[196,.7,1],[228,.95,0]],i);
  for(let k=0;k<3;k++){const bx0=ox+60+k*70+Math.round(Math.sin(t*2+k)*7),by=hz+14+k*9+Math.round(Math.sin(t*3+k*2)*4),f=Math.sin(t*9+k)>0?2:1,c=["#ff5a4e","#ffe063","#fff"][k];R(bx0,by,f,1,c);R(bx0+f+1,by,f,1,c);R(bx0+f,by,1,1,"#2a1600")}},
 (R,t,ox,hz,h,i)=>{const lh=ox+182;R(lh-3,hz-30,6,26,"#ffffff");for(let k=0;k<4;k++)R(lh-3,hz-28+k*7,6,3,"#e8403a");R(lh-4,hz-33,8,3,"#ffe063");R(lh-5,hz-35,10,2,"#e8403a");R(lh-1,hz-37,2,2,"#e8403a");
  boot(R,ox+70,hz+8+Math.round(Math.sin(t*1.6)*1),2,t);boot(R,ox+125,hz+3+Math.round(Math.sin(t*1.3+1)),1,t);[[40,-30],[100,-40],[165,-26]].forEach(([lx,dy],n)=>moewe(R,ox+lx+Math.round(Math.sin(t*.8+n)*5),hz+dy+Math.round(Math.sin(t*1.5+n)*3),t,n))},
 (R,t,ox,hz,h,i)=>{[[12,1],[28,0],[52,1],[84,0],[102,1],[146,0],[170,1],[198,0],[220,1]].forEach(([lx,s])=>tanne(R,ox+lx,hz+4+(s?3:0),s));
  const x=ox+118,b=hz+5;R(x,b-9,14,9,"#e8403a");R(x+2,b-6,3,3,"#ffe063");R(x+8,b-7,3,7,"#6a4a2a");R(x-1,b-12,16,3,"#ffffff");R(x+2,b-14,10,2,"#ffffff");R(x+10,b-16,2,3,"#8a8a96");
  lilien(R,t,ox,hz,h,[[30,.96,3],[96,.92,0],[160,.985,2],[214,.93,1]],i)}];
const oA=[0,0,0,0],oB=[0,0,0,0];
function zeichneBg(t){bgGroesse();const w=bg.width,h=bg.height,hz=Math.round(h*(innerHeight>innerWidth?.5:.62)),R=(x,y,a,b,c)=>{bx.fillStyle=c;bx.fillRect(Math.round(x),Math.round(y),a,b)},scroll=Math.floor(t*SPEED);
 HIMMEL.forEach((c,i)=>{const y0=Math.floor(hz*i/HIMMEL.length),y1=Math.floor(hz*(i+1)/HIMMEL.length);R(0,y0,w,y1-y0+1,c)});
 R(0,hz,w,h-hz,HIMMEL[HIMMEL.length-1]);
 SUNX=Math.round(w*.76);const sx=SUNX,sy=hz-6;for(let y=-14;y<=14;y++)for(let x=-14;x<=14;x++){const d=Math.hypot(x,y);if(d<=9)R(sx+x,sy+y,1,1,d>7?"#ff6a4a":"#fff27a");else if(d<=11.5&&((x+y+Math.floor(t*2))&1)===0)R(sx+x,sy+y,1,1,"#ffe063")}
 [[0,14,20],[40,30,14],[90,8,24],[130,22,16]].forEach(([o,y,l],i)=>{const per=w+60,x=((((o-scroll*(.25+.08*i))%per)+per)%per)-30;R(x,y,l,4,"#fff");R(x+3,y-3,l-8,3,"#fff");R(x+2,y+4,l-4,2,"#dcd2ff");R(x+l-6,y-2,5,2,"#fff")});
 if(tcv.width!==w||tcv.height!==h){tcv.width=w;tcv.height=h}
 const im=tx.createImageData(w,h),d=im.data,y0=Math.max(0,hz-42);
 for(let x=0;x<w;x++){const wx=x+scroll,i=Math.floor(wx/SZ),sc=((i%NS)+NS)%NS,f=(wx-i*SZ)/SZ,q=(f-.84)/.16,m=f>.84?q*q*(3-2*q):0,sB=(sc+1)%NS;
  for(let y=y0;y<h;y++){pix(sc,wx,x,y,hz,h,t,oA);let r=oA[0],g=oA[1],b=oA[2],a=oA[3];
   if(m>0){pix(sB,wx,x,y,hz,h,t,oB);const wa=(1-m)*oA[3]/255,wb=m*oB[3]/255,at=wa+wb;if(at>0){r=(oA[0]*wa+oB[0]*wb)/at;g=(oA[1]*wa+oB[1]*wb)/at;b=(oA[2]*wa+oB[2]*wb)/at}a=at*255}
   const p=(y*w+x)*4;d[p]=r;d[p+1]=g;d[p+2]=b;d[p+3]=a}}
 tx.putImageData(im,0,0);bx.drawImage(tcv,0,0);
 for(let i=Math.floor(scroll/SZ)-1;i<=Math.floor((scroll+w)/SZ)+1;i++){const ox=i*SZ-scroll;if(ox>w+10||ox+SZ<-10)continue;OBJ[((i%NS)+NS)%NS](R,t,ox,hz,h,i)}}

function titelLauf(){if(!home.classList.contains("auf")){hraf=0;return}const tn=performance.now()/1000;zeichneBg(tn);zeichneTitel(tn);hraf=requestAnimationFrame(titelLauf)}
const home=document.getElementById("home"),hmbtn=document.getElementById("hmbtn"),hhinweis=document.getElementById("hhinweis"),hmini=document.getElementById("hmini");
function aktualisiereMini(){const ok=storyFertig();hmbtn.classList.toggle("aus",!ok);hmbtn.setAttribute("aria-disabled",ok?"false":"true");const t=document.getElementById("testfrei");if(t)t.innerHTML=(ok?"Minispiele: freigeschaltet":"Minispiele: gesperrt")+"<small>antippen zum Umschalten (nur Test)</small>"}
let modus="story",hhT=0;
function zeigeHome(){document.getElementById("hzur").style.display="none";storyAbbruch();fremdStopp();if(rahmen){rahmen.remove();rahmen=null}drehPruefen();menue.classList.remove("auf");hmini.classList.remove("auf");tonZu();hhinweis.textContent="";aktualisiereMini();home.classList.add("auf");if(!hraf)titelLauf();musikAn()}
home.addEventListener("click",e=>{if(e.target.closest&&e.target.closest("button"))klick()},true);
/* Story Mode: Startseite blendet aus (Bild und Musik), danach blendet das Klassenzimmer noch langsamer ein */
document.getElementById("hstory").onclick=()=>{if(modus==="gehe")return;modus="gehe";const f=document.getElementById("hfade");f.style.transition="opacity .9s ease";f.style.pointerEvents="auto";f.style.opacity="1";
 try{if(mAC&&mSrc)mGain.gain.setTargetAtTime(0,mAC.currentTime,.3)}catch(x){}
 setTimeout(()=>{modus="story";storyZeige("prolog").then(ok=>{if(ok)oeffne(0,true,true)})},4000)};
hmbtn.onclick=()=>{if(storyFertig()){hmini.classList.add("auf")}else{hhinweis.textContent="Spiel zuerst die Story durch, dann geht es hier weiter.";clearTimeout(hhT);hhT=setTimeout(()=>hhinweis.textContent="",3500)}};
document.getElementById("hzurueck").onclick=()=>hmini.classList.remove("auf");
document.getElementById("hfahrrad").onclick=()=>{modus="mini";oeffne(1)};
hmini.querySelectorAll("[data-mini]").forEach(x=>x.onclick=()=>{modus="mini";oeffne(+x.dataset.mini)});

/* Menue "Sounds": Lautstaerke fuer Musik und Geraeusche, gilt fuer alle Level (wird im Browser gemerkt) */
const hton=document.getElementById("hton");let probeUhr=0;/* Beispiel fuer die Geraeusche: der Klick der Knoepfe */
function volLies(art){try{const x=localStorage.getItem("vfs-vol-"+art);if(x!==null&&isFinite(+x))return Math.max(0,Math.min(100,+x))}catch(x){}return 100}
function volSetze(art,v){try{localStorage.setItem("vfs-vol-"+art,v)}catch(x){}
 try{const g=mAC&&mAC.__vfsBus&&mAC.__vfsBus[art];if(g)g.gain.setTargetAtTime(v*v/1e4,mAC.currentTime,.03)}catch(x){}}
["musik","fx"].forEach(art=>{const r=document.getElementById("v"+art),z=document.getElementById("v"+art+"z"),zeig=()=>z.textContent=r.value+" %";r.value=volLies(art);zeig();
 r.addEventListener("input",()=>{zeig();volSetze(art,+r.value);if(art==="fx"&&performance.now()-probeUhr>180){probeUhr=performance.now();probe()}});
 /* nach dem Loslassen noch einmal mit der endgueltigen Lautstaerke */
 if(art==="fx")r.addEventListener("change",()=>{if(performance.now()-probeUhr>120){probeUhr=performance.now();probe()}})});
const htz=document.getElementById("htzurueck");
document.getElementById("htbtn").onclick=()=>{htz.textContent="Zurück";hton.classList.add("auf")};
htz.onclick=()=>{if(tonAuf)tonZu();else{klick();hton.classList.remove("auf")}};
/* Dieselben Regler im Level (Knopf "♪ Menü"): Spiel und Musik stehen, bis "Weiter spielen" gedrueckt wird */
let probeT=0;
function busStand(){["musik","fx"].forEach(art=>{try{const g=mAC.__vfsBus[art],v=volLies(art);g.gain.cancelScheduledValues(0);g.gain.value=v*v/1e4}catch(x){}})}
function tonPause(an){const p=an||drehAn;try{rahmen.contentWindow.__vfsPause(p)}catch(x){}try{if(mAC){if(p)mAC.suspend();else mAC.resume()}}catch(x){}}
function tonMenue(){if(tonAuf||!rahmen)return;tonAuf=true;try{if(document.fullscreenElement)document.exitFullscreen()}catch(x){}htz.textContent="Weiter spielen";hton.classList.add("auf");tonPause(true)}
function tonZu(){hton.classList.remove("auf");if(!tonAuf)return;tonAuf=false;clearTimeout(probeT);busStand();tonPause(false);try{rahmen.focus();rahmen.contentWindow.focus()}catch(x){}}
/* Probe-Klick fuer die Geraeusche: waehrend der Pause kurz den Ton oeffnen, die Musik bleibt dabei stumm */
function probe(){if(!tonAuf){klick();return}try{const g=mAC.__vfsBus.musik;g.gain.cancelScheduledValues(0);g.gain.value=0}catch(x){}klick();clearTimeout(probeT);
 probeT=setTimeout(()=>{if(tonAuf)mAC.suspend().then(()=>{if(tonAuf)busStand()})},220)}

/* Story-Screens: Titelkarte mit Schreibmaschinen-Text zwischen den Levels (Texte: story/texte.json, hier als STORY eingebaut) */
const STORY=@@STORY@@;
const STORY_WO={prolog:"Vor dem Klassenzimmer (direkt nach Story Mode)",klassenzimmer:"Nach dem Klassenzimmer, vor dem Fahrrad",fahrrad:"Nach dem Fahrrad, vor der Königsstraße",karlsaue:"Nach der Bahn, vor der Karlsaue"};
/* nach diesen Menüpunkten (Index in EINTRAEGE) erscheint beim Weitergehen ein Story-Screen; der Screen vor der Karlsaue kommt direkt aus der Bahn (bahn.txt) */
const SCREEN_NACH={0:"klassenzimmer",1:"fahrrad",9:"fahrrad"};
let ST=null;
const MTIPP="@@SND:schreibmaschine@@";let tBuf=null;
function tippLade(){if(!tBuf){const b=atob(MTIPP),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);tBuf=new Promise((ok,no)=>{const p=mCtx().decodeAudioData(u.buffer,ok,no);if(p&&p.catch)p.catch(no)})}return tBuf}
async function tippKlack(){try{const a=mCtx();const buf=await tippLade();if(a!==mAC||a.state!=="running")return;const q=a.createBufferSource(),g=a.createGain();q.buffer=buf;q.playbackRate.value=.92+Math.random()*.16;g.gain.value=.3;q.connect(g);g.connect(a.destination);q.start()}catch(x){}}
/* Nach der Bahn blieb der Ton auf dem iPhone weg, obwohl die Ausgabe "laeuft" meldet. Deshalb gibt es vor der Karlsaue beim naechsten Tippen eine ganz neue Ausgabe (nur im Tippen selbst erlaubt); die Level wechseln in actx() mit */
let tonFrisch=false;
function tonErneuern(){if(!tonFrisch||tonAuf||!mAC)return;tonFrisch=false;const alt=mAC;mAC=null;mSrc=null;
 try{const a=mCtx();a.resume();const q=a.createBufferSource();q.buffer=a.createBuffer(1,1,22050);q.connect(a.destination);q.start(0)}catch(x){}
 try{alt.close()}catch(x){}try{rahmen.contentWindow.actx()}catch(x){}}
["touchend","click","keydown"].forEach(ev=>addEventListener(ev,tonErneuern,true));
function storyZeige(id,beiVoll){return new Promise(ok=>{storyAbbruch();
 const d=STORY[id]||{kapitel:"",text:""},text=d.text||"",el=document.createElement("div");el.id="story";el.tabIndex=-1;
 el.innerHTML='<div class="sk"></div><div class="sl"></div><div class="st"><span class="sv"></span><i class="sc"></i><span class="su"></span></div><div class="sw">Tippen für weiter</div>';
 const sv=el.querySelector(".sv"),su=el.querySelector(".su");el.querySelector(".sk").textContent=d.kapitel||"";su.textContent=text;
 const S={el,T:[],n:0,tippt:true,fertig:false,t0:performance.now(),ok,kd:null};ST=S;
 const T=(f,ms)=>{S.T.push(setTimeout(f,ms))},stopp=()=>{S.T.forEach(clearTimeout);S.T=[]};
 function tipp(){if(ST!==S)return;if(S.n>=text.length){getippt();return}S.n++;sv.textContent=text.slice(0,S.n);su.textContent=text.slice(S.n);const c=text[S.n-1];if(c.trim())tippKlack();T(tipp,".!?".includes(c)?330:",;:".includes(c)?130:42)}
 function getippt(){stopp();S.tippt=false;sv.textContent=text;su.textContent="";el.classList.add("fertig");T(ende,7000+text.length*55)}
 function ende(){if(ST!==S||S.fertig)return;S.fertig=true;stopp();removeEventListener("keydown",S.kd);el.classList.add("zu");T(()=>ok(true),650)}
 function weiter(){if(ST!==S||S.fertig||performance.now()-S.t0<500)return;try{if(mAC&&mAC.state!=="running")mAC.resume()}catch(x){}/* Ton nach der Story sicher wieder frei (iPhone) */if(S.tippt)getippt();else ende()}
 S.kd=e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.key==="Shift"||e.key==="Escape"||e.key==="Tab")return;if(document.getElementById("menue").classList.contains("auf"))return;weiter()};
 addEventListener("keydown",S.kd);el.addEventListener("click",weiter);
 document.body.appendChild(el);void el.offsetWidth;el.classList.add("an");try{el.focus({preventScroll:true})}catch(x){}
 T(()=>{if(beiVoll)beiVoll()},700);T(tipp,950)})}
/* sanft ausblenden (Level dahinter läuft schon) bzw. sofort entfernen (z. B. wenn im Menü etwas anderes gewählt wird) */
function storyAus(){const S=ST;if(!S)return;ST=null;S.T.forEach(clearTimeout);removeEventListener("keydown",S.kd);S.el.style.pointerEvents="none";S.el.classList.remove("an");setTimeout(()=>S.el.remove(),700);try{if(rahmen){rahmen.focus();rahmen.contentWindow.focus()}}catch(x){}}
function storyAbbruch(){const S=ST;if(!S)return;ST=null;S.T.forEach(clearTimeout);removeEventListener("keydown",S.kd);S.el.remove();S.ok(false)}
const menue=document.getElementById("menue");
let KETTE=false;
function quelle(e){let q=LEVEL[e[3]];
 /* alle Level nutzen die eine Ton-Ausgabe der Startseite (mehrere eigene bringen iPhones durcheinander); VFS_KETTE ueberspringt zusaetzlich "Bitte tippen" */
 if(mAC){try{if(mAC.state!=="running")mAC.resume()}catch(x){}if(e[3]!==0)q=q.replace("<head>","<head><script>window.VFS_TON=1<\/script>")}if(e[3]===2)q=q.replace("<head>","<head><script>window.VFS_STORY=1;window.VFS_HASH="+JSON.stringify(e[4])+";window.VFS_KETTE="+(KETTE&&!!mAC&&mAC.state==="running")+"<\/script>");if(e[3]===1)q=q.replace("<head>","<head><script>window.VFS_HASH="+JSON.stringify(e[4])+";window.VFS_KETTE="+(KETTE&&!!mAC&&mAC.state==="running")+"<\/script>");return q}
function oeffne(i,ein,kette){document.getElementById("hzur").style.display=modus==="mini"?"block":"none";tonZu();if(ST&&!ST.fertig)storyAbbruch();KETTE=!!kette;musikAus();fremdStopp();const hf=document.getElementById("hfade");if(!ein){hf.style.transition="none";hf.style.opacity="0";hf.style.pointerEvents="none"}home.classList.remove("auf");nr=i;const e=EINTRAEGE[i],n=document.createElement("iframe");n.scrolling="no";n.allow="autoplay; fullscreen; accelerometer; gyroscope";n.title="Level "+(i+1)+": "+e[1];n.srcdoc=ein?quelle(e).replace("<head>","<head><script>window.VFS_EIN=1<\/script>"):quelle(e);
 if(ein)n.addEventListener("load",()=>setTimeout(()=>{hf.style.transition="opacity 10s ease";hf.style.opacity="0";hf.style.pointerEvents="none";try{n.contentWindow.vfsEin&&n.contentWindow.vfsEin(10)}catch(x){}},3300));
 n.onload=()=>{n.focus();try{n.contentWindow.focus();n.contentWindow.addEventListener("keydown",k=>{if(k.key==="Escape")umschalten()})}catch(x){}};
 if(rahmen)rahmen.replaceWith(n);else document.body.insertBefore(n,document.getElementById("mbtn"));rahmen=n;drehPruefen();menue.classList.remove("auf");if(ST){const S=ST,weg=()=>{if(ST===S)storyAus()};n.addEventListener("load",()=>setTimeout(weg,300));setTimeout(weg,5000)}}
function umschalten(){const auf=menue.classList.toggle("auf");if(!auf&&rahmen)rahmen.focus()}
let gruppe="",r=null;const liste=document.getElementById("liste");
{const h=document.createElement("h2");h.textContent="Startbildschirm";liste.appendChild(h);const rr=document.createElement("div");rr.className="raster";liste.appendChild(rr);
 const b1=document.createElement("button");b1.type="button";b1.innerHTML="Startbildschirm<small>Titel mit Story Mode und Minispielen</small>";b1.onclick=()=>zeigeHome();rr.appendChild(b1);
 const b2=document.createElement("button");b2.type="button";b2.id="testfrei";b2.onclick=()=>{setzeFertig(!storyFertig());aktualisiereMini()};rr.appendChild(b2)}
{const h=document.createElement("h2");h.textContent="Story-Screens";liste.appendChild(h);const rr=document.createElement("div");rr.className="raster";liste.appendChild(rr);
 Object.keys(STORY).forEach(id=>{const b=document.createElement("button");b.type="button";b.innerHTML=STORY[id].kapitel+"<small>"+(STORY_WO[id]||"")+"</small>";b.onclick=()=>{menue.classList.remove("auf");storyZeige(id).then(ok=>{if(!ok)return;storyAus();menue.classList.add("auf")})};rr.appendChild(b)})}
[...new Set(EINTRAEGE.map(e=>e[0]))].forEach(gr=>{gruppe=gr;const h=document.createElement("h2");h.textContent=gr;liste.appendChild(h);r=document.createElement("div");r.className="raster";liste.appendChild(r);
 EINTRAEGE.forEach((e,i)=>{if(e[0]!==gr)return;const b=document.createElement("button");b.type="button";b.innerHTML=e[1]+"<small>"+e[2]+"</small>";b.onclick=()=>{modus="story";oeffne(i)};r.appendChild(b)})});
document.getElementById("hzur").onclick=()=>zeigeHome();document.getElementById("mbtn").onclick=umschalten;document.getElementById("zu").onclick=umschalten;document.getElementById("zhome").onclick=()=>zeigeHome();
addEventListener("keydown",e=>{if(e.key==="Escape")umschalten()});
/* Nach Klassenzimmer und Fahrrad geht es von selbst weiter, wie im normalen Spiel */
addEventListener("message",e=>{if(!rahmen||e.source!==rahmen.contentWindow)return;if(e.data==="vfs-story-ende"){setzeFertig(true);zeigeHome();/* Startbildschirm weich aus dem Schwarz einblenden */const f=document.getElementById("hfade");f.style.transition="none";f.style.opacity="1";void f.offsetWidth;f.style.transition="opacity 1.8s ease";f.style.opacity="0";f.style.pointerEvents="none";return}if(e.data&&e.data.vfs==="story"){const f=rahmen;if(e.data.id==="karlsaue")tonFrisch=true;storyZeige(e.data.id).then(ok=>{if(ok&&rahmen===f){try{f.contentWindow.postMessage("vfs-story-weiter","*")}catch(x){}storyAus()}});return}if(e.data!=="vfs-weiter")return;if(modus==="mini"){zeigeHome();return}const nx=WEITER[nr];if(nx===undefined)return;const sid=SCREEN_NACH[nr];if(!sid){oeffne(nx,false,true);return}storyZeige(sid,()=>{fremdStopp();if(rahmen){rahmen.remove();rahmen=null}}).then(ok=>{if(ok)oeffne(nx,false,true)})});
const hgate=document.getElementById("hgate");
/* Dreh-Hinweis: falsche Haltung (nur Touchgeräte) -> Hinweis ueber allem, Spiel/Timer/Ton stehen. Moritz-Minigame = hochkant, alles andere inkl. Startbildschirm = quer. */
const dreh=document.getElementById("dreh"),MQT=matchMedia("(pointer:coarse)"),MQH=matchMedia("(orientation:portrait)");
let drehAn=false;
function drehPruefen(){const hoch=!!rahmen&&EINTRAEGE[nr][3]===3;const falsch=MQT.matches&&(hoch?!MQH.matches:MQH.matches);
 document.getElementById("drehT").textContent=hoch?"Bitte das Handy hochkant halten":"Bitte das Handy quer halten";dreh.classList.toggle("hoch",hoch);
 if(falsch===drehAn)return;drehAn=falsch;dreh.classList.toggle("auf",falsch);window.__vfsP=falsch;
 try{window.__vfsPause(falsch)}catch(x){}try{if(rahmen&&rahmen.contentWindow.__vfsPause)rahmen.contentWindow.__vfsPause(falsch)}catch(x){}
 if(tonAuf)tonPause(true)}
MQH.addEventListener("change",drehPruefen);MQT.addEventListener("change",drehPruefen);addEventListener("resize",drehPruefen);addEventListener("orientationchange",drehPruefen);
drehPruefen();

/* Startschirm "Bitte tippen": zuerst geht der Schirm ganz weg, erst danach beginnt die Musik. Das Tippen gehoert nur dem Schirm. */
{let weg=0;const gg=e=>{if(weg)return;if(e.type==="keydown"&&(e.ctrlKey||e.metaKey||e.altKey||e.key==="Shift"||e.key==="Escape"))return;weg=1;e.stopPropagation();if(e.type!=="keydown"&&e.cancelable)e.preventDefault();
 ["click","touchend","keydown"].forEach(v=>removeEventListener(v,gg,true));try{const a=mCtx();if(a.state!=="running")a.resume()}catch(x){}   /* Ton freischalten: nur direkt im Tippen */
 hgate.classList.add("weg");setTimeout(()=>{hgate.remove();GATE=0;if(home.classList.contains("auf")&&!mSrc)musikAn()},950)};["click","touchend","keydown"].forEach(v=>addEventListener(v,gg,true))}
zeigeHome();
</script>
</body></html>
'''
html=html.replace('<head>','<head>'+ZS,1)
html=html.replace('@@FONT@@',FONT)
html=html.replace('@@STORY@@',STORYJS)
html=html.replace('@@SND:schreibmaschine@@',lies(R+'sounds/schreibmaschine.b64').strip())
html=html.replace('@@SND:klick@@',lies(R+'sounds/klick.b64').strip())
html=html.replace('@@SND:musik_start@@',lies(R+'sounds/musik_start.b64').strip())
import sys
# Ton-Anzeige (nur test): erscheint ab dem Story-Screen vor der Karlsaue, fuer einen Screenshot
DIAG=r"""<script>(function(){let box=null,an={},vor={};
function pegel(c,art){try{const g=c.__vfsBus[art];if(!g)return "-";let a=an[art];if(!a||a.context!==c){a=an[art]=c.createAnalyser();a.fftSize=2048;g.connect(a)}const d=new Float32Array(2048);a.getFloatTimeDomainData(d);return Math.sqrt(d.reduce((s,v)=>s+v*v,0)/2048).toFixed(3)}catch(e){return "?"}}
function zeig(){let z=["TON-ANZEIGE (Screenshot an Claude)"];try{const c=mAC;z.push("Rahmen: "+(c?c.state+" zeit "+c.currentTime.toFixed(1)+(vor.c===c&&c.currentTime===vor.t?" STEHT":"")+" rate "+c.sampleRate:"keine"));vor={c:c,t:c&&c.currentTime};
if(c){const B=c.__vfsBus||{};z.push("Regler musik/fx: "+(B.musik?B.musik.gain.value.toFixed(2):"-")+" / "+(B.fx?B.fx.gain.value.toFixed(2):"-"));z.push("Signal musik/fx: "+pegel(c,"musik")+" / "+pegel(c,"fx"))}}catch(e){z.push("Fehler Rahmen: "+e.message)}
try{z.push("Level: "+rahmen.contentWindow.eval('MODE+" ac="+(AC?AC.state+(AC===parent.mCtx()?" geteilt":" EIGEN/ALT"):"keine")+" MG="+(MG?MG.gain.value.toFixed(2):"-")+" MM="+(MM?MM.gain.value.toFixed(2):"-")+" musik="+!!MUS'))}catch(e){z.push("Level: "+e.message)}
z.push(navigator.userAgent);box.textContent=z.join("\n")}
addEventListener("message",e=>{if(box||!e.data||e.data.vfs!=="story"||e.data.id!=="karlsaue")return;box=document.createElement("div");box.id="tondiag";box.style.cssText="position:fixed;left:4px;top:4px;max-width:70%;z-index:2147483647;pointer-events:none;background:rgba(0,0,0,.8);color:#7f7;font:11px/1.35 monospace;white-space:pre-wrap;padding:4px 6px";document.body.appendChild(box);setInterval(zeig,700)})})()</script>
"""
html=ers(html,'</body></html>',DIAG+'</body></html>')   # auch auf main: mit diesem Mitlesen blieb der Ton nach der Bahn da
if 'spiel' in sys.argv[1:]:   # beim Spieler unsichtbar
    html=ers(html,'</style><script>try{document.fonts','#tondiag{display:none!important}\n</style><script>try{document.fonts')
if 'spiel' in sys.argv[1:]:   # Spielerfassung fuer main: dasselbe Spiel ohne das Test-Sprungmenue
    html=ers(html,' (Testfassung mit Menü)</title>','</title>')
    html=ers(html,'</style><script>try{document.fonts','#mbtn{display:none!important}\n</style><script>try{document.fonts')
    html=ers(html,'function umschalten(){const auf=menue.classList.toggle("auf");if(!auf&&rahmen)rahmen.focus()}','function umschalten(){}')
if 'bahnsprung' in sys.argv[1:]:   # vorübergehend zum Testen: Knopf im Startbildschirm, ab der Bahn wie im Story Mode
    html=ers(html,'</body></html>','<script>{const k=document.createElement("button");k.type="button";k.textContent="Zur Bahn (Test)";k.style.cssText="position:absolute;left:8px;top:8px;z-index:50;font:bold 14px VFSPixel,monospace;padding:8px 12px;background:#1f2a24;color:#eef0e8;border:2px solid #eef0e8";k.onclick=()=>{if(modus==="gehe")return;modus="story";oeffne(7,false,true)};home.appendChild(k)}</script>\n</body></html>')
schreib('/home/claude/neu/index_test.html',html)
