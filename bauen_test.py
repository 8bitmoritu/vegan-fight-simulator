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
#home{position:fixed;inset:0;z-index:2147483640;display:none;flex-direction:column;align-items:center;justify-content:center;gap:4vh;padding:12px;box-sizing:border-box;background:#7fd0ff;overflow:hidden}
#home.auf{display:flex}
#hbg{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated;display:block}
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
<div id="home"><canvas id="hbg" width="160" height="100"></canvas><canvas id="titel" width="96" height="44"></canvas><div id="hknoepfe"><button type="button" id="hstory">Story Mode</button><button type="button" id="hmbtn" class="aus" aria-disabled="true">Minispiele</button></div><div id="hhinweis"></div>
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
const bg=document.getElementById("hbg"),bx=bg.getContext("2d");
function bgGroesse(){const ps=Math.max(3,Math.round(Math.min(innerWidth,innerHeight)/80)),h=Math.max(60,Math.round(innerHeight/ps)),w=Math.max(60,Math.round(innerWidth/ps));if(bg.width!==w||bg.height!==h){bg.width=w;bg.height=h}}
const HIMMEL=["#46b4ff","#5cc0ff","#78ccff","#98c8ff","#b4baff","#c8b0ff","#e0a8ff","#f6a0e0","#ff9cc0","#ffb09a","#ffcc7a","#ffe063"];
function zeichneBg(t){bgGroesse();const w=bg.width,h=bg.height,hz=Math.round(h*(innerHeight>innerWidth?.5:.62)),R=(x,y,a,b,c)=>{bx.fillStyle=c;bx.fillRect(Math.round(x),Math.round(y),a,b)};
 HIMMEL.forEach((c,i)=>{const y0=Math.floor(hz*i/HIMMEL.length),y1=Math.floor(hz*(i+1)/HIMMEL.length);R(0,y0,w,y1-y0+1,c)});
 const sx=w*.76,sy=hz-6;for(let y=-14;y<=14;y++)for(let x=-14;x<=14;x++){const d=Math.hypot(x,y);if(d<=9)R(sx+x,sy+y,1,1,d>7?"#ff6a4a":"#fff27a");else if(d<=11.5&&((x+y+Math.floor(t*2))&1)===0)R(sx+x,sy+y,1,1,"#ffe063")}
 [[0,14,20],[40,30,14],[90,8,24],[130,22,16]].forEach(([o,y,l],i)=>{const x=((o+t*(2+i))%(w+60))-30;R(x,y,l,4,"#fff");R(x+3,y-3,l-8,3,"#fff");R(x+2,y+4,l-4,2,"#dcd2ff");R(x+l-6,y-2,5,2,"#fff")});
 const col=(x,a,b,c)=>Math.round(a+Math.sin(x*b+c)*c*0+Math.sin(x*b)*4+Math.sin(x*b*2.3+c)*2);
 for(let x=0;x<w;x++){const f=hz-8+Math.sin(x*.07)*5+Math.sin(x*.19+1)*2;R(x,f,1,hz-f+2,"#a56cff")}
 const HAUS=[[10,"#e8403a"],[26,"#ff7a2a"],[47,"#e8403a"],[66,"#c8309a"],[88,"#e8403a"],[108,"#ff7a2a"],[128,"#e8403a"],[146,"#c8309a"]];
 HAUS.forEach(([x,rc],i)=>{if(x>w-8)return;const b=hz-4+Math.round(Math.sin(x*.07)*2);R(x,b-7,8,7,"#fff0b8");R(x+1,b-5,2,2,"#46b4ff");R(x+5,b-5,2,2,"#46b4ff");R(x-1,b-9,10,2,rc);R(x+1,b-11,6,2,rc);R(x+3,b-12,2,1,rc)});
 for(let x=0;x<w;x++){const f=hz+Math.sin(x*.11+2)*3+3;R(x,f,1,h-f,"#7a44e8")}
 for(let y=hz+4;y<h;y+=1){const k=y-hz,st=(k%6<3)?"#8a58f0":"#6a38d8";R(0,y,w,1,st)}
 R(0,hz+1,w,1,"#ffe063");
 for(let i=0;i<14;i++){const x=(i*37+Math.floor(t*14)*(i%2?1:-1)+w*4)%w,y=hz+8+((i*23)%(h-hz-10));R(x,y,2,2,i%3===0?"#ff5a4e":i%3===1?"#ffe063":"#7fd0ff")}
 /* Lilien im Vordergrund: Stiel, Blaetter, sechs Blütenblätter mit Punkten und roten Staubfäden */
 const LIL=[[.05,.9,11,"#ff7ab8","#c8186a"],[.17,.97,15,"#ff9a3c","#a8300a"],[.29,.93,9,"#ffffff","#ff7ab8"],[.43,.985,13,"#ffd54a","#e8403a"],[.58,.975,12,"#ff7ab8","#c8186a"],[.71,.93,10,"#ffffff","#ff9a3c"],[.82,.985,16,"#ff9a3c","#a8300a"],[.94,.92,12,"#ff7ab8","#c8186a"]];
 LIL.forEach(([fx,fy,hh,pc,dc],i)=>{const bx0=Math.round(w*fx),by=Math.min(h-1,Math.round(h*fy)),sw=Math.round(Math.sin(t*1.4+i*1.7)*1.4),hx=bx0+sw,hy=by-hh;
  for(let k=0;k<=hh;k++){R(bx0+Math.round(sw*k/hh),by-k,1,1,"#2f9a4a")}
  R(bx0-3,by-3,3,1,"#3fc060");R(bx0-4,by-4,1,1,"#3fc060");R(bx0+1,by-5,3,1,"#3fc060");R(bx0+4,by-6,1,1,"#3fc060");
  const L=Math.max(3,Math.round(hh/3));
  for(let a=0;a<6;a++){const an=-Math.PI/2+a*Math.PI/3+(a%2?.2:-.2);for(let r=1;r<=L;r++){const px=hx+Math.round(Math.cos(an)*r),py=hy+Math.round(Math.sin(an)*r*.85);R(px,py,1,1,pc);if(r>1&&r<L){const ox=Math.abs(Math.cos(an))>.6?0:1,oy=ox?0:1;R(px+ox,py+oy,1,1,pc)}if(r===Math.ceil(L/2)&&a%2===0)R(px,py,1,1,dc)}}
  R(hx,hy,1,1,"#ffe063");R(hx-1,hy-1,1,1,"#e8403a");R(hx+1,hy-1,1,1,"#e8403a");R(hx+1,hy+1,1,1,"#ffe063")});}
function titelLauf(){if(!home.classList.contains("auf")){hraf=0;return}const tn=performance.now()/1000;zeichneBg(tn);zeichneTitel(tn);hraf=requestAnimationFrame(titelLauf)}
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
