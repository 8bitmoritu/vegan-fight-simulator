import json,re
def lies(p): return open(p,encoding='utf-8',newline='').read()
def schreib(p,s): open(p,'w',encoding='utf-8',newline='').write(s)
def ers(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
R='/home/claude/vegan-fight-simulator/'
W='parent.postMessage("vfs-weiter","*")'
k=lies(R+'level/klassenzimmer.html')
k=ers(k,'run++;redet=false;c.style.display="none";c2.style.display="none"}','run++;redet=false;c.style.display="none";c2.style.display="none";'+W+'}')
k=ers(k,'<button id="go">','<button id="go" style="display:none">')
f=lies(R+'level/fahrrad.html')
f=ers(f,'Tippen für neuen Versuch','Tippen für weiter')
f=ers(f,'k==="enter"&&S.fertig&&S.ende>E_FERTIG)neu()','k==="enter"&&S.fertig&&S.ende>E_FERTIG)'+W)
f=ers(f,'{if(S.fertig&&S.ende>E_FERTIG)neu()});','{if(S.fertig&&S.ende>E_FERTIG)'+W+'});')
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
daten=json.dumps([k,f,s],ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
html=r'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no,viewport-fit=cover">
<title>Vegan Fight Simulator (Testfassung mit Menü)</title>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{position:fixed;inset:0;height:auto;background:#141816;font-family:"Courier New",monospace}
iframe{display:block;border:0;width:100%;height:100%}
#mbtn{position:fixed;top:6px;right:6px;z-index:2147483646;background:rgba(20,24,22,.78);color:#ffd54a;border:2px solid #ffd54a;border-radius:6px;font:bold 14px "Courier New",monospace;padding:4px 9px;cursor:pointer;opacity:.75}
#mbtn:hover{opacity:1}
#home{position:fixed;inset:0;z-index:2147483640;display:none;flex-direction:column;align-items:center;justify-content:center;gap:4vh;padding:12px;box-sizing:border-box;background:linear-gradient(#27414a 0 58%,#41603a 58% 100%);overflow:hidden}
#home.auf{display:flex}
#home::before{content:"";position:absolute;left:0;right:0;top:58%;height:6px;background:#365232}
#titel{width:min(96vw,calc(36vh*2.18),900px);image-rendering:pixelated;display:block;position:relative}
#hknoepfe{display:flex;flex-direction:column;gap:14px;width:min(80vw,340px);position:relative}
#hknoepfe button{font:bold 20px "Courier New",monospace;letter-spacing:.08em;color:#141816;background:#ffd54a;border:4px solid #141816;box-shadow:0 5px 0 #7a4e00,0 0 0 3px #ffd54a;padding:14px 10px;cursor:pointer;text-transform:uppercase}
#hknoepfe button:active{transform:translateY(3px);box-shadow:0 2px 0 #7a4e00,0 0 0 3px #ffd54a}
#hknoepfe button.aus{background:#6b726c;color:#3a403b;box-shadow:0 5px 0 #353a36,0 0 0 3px #6b726c;cursor:not-allowed}
#hhinweis{position:relative;min-height:1.4em;font:bold 14px "Courier New",monospace;color:#eef0e8;text-align:center}
#hmini{position:absolute;inset:0;background:rgba(14,18,16,.96);display:none;flex-direction:column;align-items:center;justify-content:center;gap:14px;z-index:2}
#hmini.auf{display:flex}
@media (orientation:landscape) and (max-height:520px){#home{gap:2vh}#hknoepfe{flex-direction:row;width:min(88vw,640px);gap:12px}#hknoepfe button{flex:1;font-size:15px;padding:10px 6px}#titel{width:min(96vw,calc(52vh*2.18),900px)}}
#hmini h2{margin:0;color:#ffd54a;font:bold 22px "Courier New",monospace}
#hmini button{font:bold 18px "Courier New",monospace;color:#eef0e8;background:#1f2a24;border:3px solid #eef0e8;padding:10px 22px;cursor:pointer}
@media (orientation:landscape){iframe{width:calc(100% - 40px)}#mbtn{font-size:0;width:32px;padding:3px 0}#mbtn::before{content:"☰";font-size:16px}}
@media (orientation:portrait){iframe{height:calc(100% - 40px);margin-top:40px}}
#menue{position:fixed;inset:0;z-index:2147483647;background:rgba(14,18,16,.97);color:#eef0e8;display:none;overflow:auto;padding:18px;box-sizing:border-box}
#menue.auf{display:block}
#menue h1{margin:0 0 4px;font-size:22px;color:#ffd54a}
#menue p{margin:0 0 14px;font-size:13px;color:#9aa49c}
#menue h2{font-size:13px;color:#8ed8d0;margin:16px 0 6px;text-transform:uppercase;letter-spacing:.08em}
.raster{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;max-width:900px}
.raster button{font:bold 15px "Courier New",monospace;color:#eef0e8;background:#1f2a24;border:2px solid #eef0e8;border-radius:6px;padding:10px;text-align:left;cursor:pointer}
.raster button:hover{background:#2c3d34;border-color:#ffd54a}
.raster button small{display:block;font-weight:normal;color:#9aa49c;margin-top:3px;font-size:12px}
#zhome{position:sticky;top:0;float:right;margin-right:8px;font:bold 14px "Courier New",monospace;color:#ffd54a;background:#141816;border:2px solid #ffd54a;border-radius:6px;padding:6px 12px;cursor:pointer}
#zu{position:sticky;top:0;float:right;font:bold 14px "Courier New",monospace;color:#141816;background:#ffd54a;border:0;border-radius:6px;padding:8px 14px;cursor:pointer}
</style>
</head><body>
<button id="mbtn" type="button" title="Hauptmenü (Esc)">☰ Menü</button>
<div id="home"><canvas id="titel" width="96" height="44"></canvas><div id="hknoepfe"><button type="button" id="hstory">Story Mode</button><button type="button" id="hmbtn" class="aus" aria-disabled="true">Minispiele</button></div><div id="hhinweis"></div>
<div id="hmini"><h2>Minispiele</h2><button type="button" id="hfahrrad">Fahrrad</button><button type="button" id="hzurueck">Zurück</button></div></div>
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
 ["Weitere Level","Karlsaue","Park",2,"#karlsaue"]];
try{if(navigator.audioSession)navigator.audioSession.type="playback"}catch(x){}
let nr=0,rahmen=null;
/* Startbildschirm */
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
function titelLauf(){if(!home.classList.contains("auf")){hraf=0;return}zeichneTitel(performance.now()/1000);hraf=requestAnimationFrame(titelLauf)}
const home=document.getElementById("home"),hmbtn=document.getElementById("hmbtn"),hhinweis=document.getElementById("hhinweis"),hmini=document.getElementById("hmini");
function aktualisiereMini(){const ok=storyFertig();hmbtn.classList.toggle("aus",!ok);hmbtn.setAttribute("aria-disabled",ok?"false":"true");const t=document.getElementById("testfrei");if(t)t.innerHTML=(ok?"Minispiele: freigeschaltet":"Minispiele: gesperrt")+"<small>antippen zum Umschalten (nur Test)</small>"}
let modus="story",hhT=0;
function zeigeHome(){if(rahmen){rahmen.remove();rahmen=null}menue.classList.remove("auf");hmini.classList.remove("auf");hhinweis.textContent="";aktualisiereMini();home.classList.add("auf");if(!hraf)titelLauf()}
document.getElementById("hstory").onclick=()=>{modus="story";oeffne(0)};
hmbtn.onclick=()=>{if(storyFertig()){hmini.classList.add("auf")}else{hhinweis.textContent="Spiel zuerst die Story durch, dann geht es hier weiter.";clearTimeout(hhT);hhT=setTimeout(()=>hhinweis.textContent="",3500)}};
document.getElementById("hzurueck").onclick=()=>hmini.classList.remove("auf");
document.getElementById("hfahrrad").onclick=()=>{modus="mini";oeffne(1)};

const menue=document.getElementById("menue");
function quelle(e){let q=LEVEL[e[3]];if(e[3]===2)q=q.replace("<head>","<head><script>window.VFS_HASH="+JSON.stringify(e[4])+"<\/script>");return q}
function oeffne(i){home.classList.remove("auf");nr=i;const e=EINTRAEGE[i],n=document.createElement("iframe");n.scrolling="no";n.allow="autoplay; fullscreen; accelerometer; gyroscope";n.title="Level "+(i+1)+": "+e[1];n.srcdoc=quelle(e);
 n.onload=()=>{n.focus();try{n.contentWindow.focus();n.contentWindow.addEventListener("keydown",k=>{if(k.key==="Escape")umschalten()})}catch(x){}};
 if(rahmen)rahmen.replaceWith(n);else document.body.insertBefore(n,document.getElementById("mbtn"));rahmen=n;menue.classList.remove("auf")}
function umschalten(){const auf=menue.classList.toggle("auf");if(!auf&&rahmen)rahmen.focus()}
let gruppe="",r=null;const liste=document.getElementById("liste");
{const h=document.createElement("h2");h.textContent="Startbildschirm";liste.appendChild(h);const rr=document.createElement("div");rr.className="raster";liste.appendChild(rr);
 const b1=document.createElement("button");b1.type="button";b1.innerHTML="Startbildschirm<small>Titel mit Story Mode und Minispielen</small>";b1.onclick=()=>zeigeHome();rr.appendChild(b1);
 const b2=document.createElement("button");b2.type="button";b2.id="testfrei";b2.onclick=()=>{setzeFertig(!storyFertig());aktualisiereMini()};rr.appendChild(b2)}
EINTRAEGE.forEach((e,i)=>{if(e[0]!==gruppe){gruppe=e[0];const h=document.createElement("h2");h.textContent=gruppe;liste.appendChild(h);r=document.createElement("div");r.className="raster";liste.appendChild(r)}
 const b=document.createElement("button");b.type="button";b.innerHTML=e[1]+"<small>"+e[2]+"</small>";b.onclick=()=>oeffne(i);r.appendChild(b)});
document.getElementById("mbtn").onclick=umschalten;document.getElementById("zu").onclick=umschalten;document.getElementById("zhome").onclick=()=>zeigeHome();
addEventListener("keydown",e=>{if(e.key==="Escape")umschalten()});
/* Nach Klassenzimmer und Fahrrad geht es von selbst weiter, wie im normalen Spiel */
addEventListener("message",e=>{if(!rahmen||e.source!==rahmen.contentWindow)return;if(e.data==="vfs-story-ende"){setzeFertig(true);zeigeHome();return}if(e.data!=="vfs-weiter")return;if(modus==="mini"){zeigeHome();return}if(nr>=2)return;oeffne(nr+1)});
zeigeHome();
</script>
</body></html>
'''
schreib('/home/claude/neu/index_test.html',html)
