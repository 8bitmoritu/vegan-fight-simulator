# Setzt aus den Level-Dateien wieder eine spielbare HTML-Datei zusammen.
# Aufruf: python3 bauen.py <ordner_level_dateien> <ordner_sounds> <ausgabe.html>
import re,sys,glob,os
src,snd,out=sys.argv[1:4]
teile={}
for f in glob.glob(os.path.join(src,'*.txt')):
    s=open(f,encoding='utf-8',newline='').read()
    p=re.split(r'(?:^|\n)//@@TEIL (\d+)\n',s)
    for n,t in zip(p[1::2],p[2::2]):
        assert int(n) not in teile; teile[int(n)]=t
html='\n'.join(teile[n] for n in sorted(teile))
html=re.sub(r'@@SND:(\w+)@@',lambda m:open(os.path.join(snd,m[1]+'.b64')).read(),html)
open(out,'w',encoding='utf-8',newline='').write(html)
