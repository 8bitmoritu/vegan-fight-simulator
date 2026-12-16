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
#zu{position:sticky;top:0;float:right;font:bold 14px "Courier New",monospace;color:#141816;background:#ffd54a;border:0;border-radius:6px;padding:8px 14px;cursor:pointer}
</style>
</head><body>
<button id="mbtn" type="button" title="Hauptmenü (Esc)">☰ Menü</button>
<div id="menue"><button id="zu" type="button">Weiter spielen ✕</button>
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
const menue=document.getElementById("menue");
function quelle(e){let q=LEVEL[e[3]];if(e[3]===2)q=q.replace("<head>","<head><script>window.VFS_HASH="+JSON.stringify(e[4])+"<\/script>");return q}
function oeffne(i){nr=i;const e=EINTRAEGE[i],n=document.createElement("iframe");n.scrolling="no";n.allow="autoplay; fullscreen; accelerometer; gyroscope";n.title="Level "+(i+1)+": "+e[1];n.srcdoc=quelle(e);
 n.onload=()=>{n.focus();try{n.contentWindow.focus();n.contentWindow.addEventListener("keydown",k=>{if(k.key==="Escape")umschalten()})}catch(x){}};
 if(rahmen)rahmen.replaceWith(n);else document.body.insertBefore(n,document.getElementById("mbtn"));rahmen=n;menue.classList.remove("auf")}
function umschalten(){const auf=menue.classList.toggle("auf");if(!auf&&rahmen)rahmen.focus()}
let gruppe="",r=null;const liste=document.getElementById("liste");
EINTRAEGE.forEach((e,i)=>{if(e[0]!==gruppe){gruppe=e[0];const h=document.createElement("h2");h.textContent=gruppe;liste.appendChild(h);r=document.createElement("div");r.className="raster";liste.appendChild(r)}
 const b=document.createElement("button");b.type="button";b.innerHTML=e[1]+"<small>"+e[2]+"</small>";b.onclick=()=>oeffne(i);r.appendChild(b)});
document.getElementById("mbtn").onclick=umschalten;document.getElementById("zu").onclick=umschalten;
addEventListener("keydown",e=>{if(e.key==="Escape")umschalten()});
/* Nach Klassenzimmer und Fahrrad geht es von selbst weiter, wie im normalen Spiel */
addEventListener("message",e=>{if(e.data!=="vfs-weiter"||!rahmen||e.source!==rahmen.contentWindow||nr>=2)return;oeffne(nr+1)});
oeffne(0);
</script>
</body></html>
'''
schreib('/home/claude/neu/index_test.html',html)
