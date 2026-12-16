# Ajoute (ou remplace) un audio et ses repères de synchronisation dans index.html.
# Usage : python3 src/add_audio.py index.html <id> <fichier.mp3> <timing.json>
import sys,json,base64
p,key,mp3,tj=sys.argv[1:5]
s=open(p,encoding='utf-8').read()
def swap(id,fn):
    global s
    tag=f'id="{id}">';i=s.index(tag)+len(tag);j=s.index('</script>',i)
    d=json.loads(s[i:j]);fn(d);s=s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[j:]
swap('aud',lambda d:d.__setitem__(key,base64.b64encode(open(mp3,'rb').read()).decode()))
swap('tim',lambda d:d.__setitem__(key,json.load(open(tj))))
open(p,'w',encoding='utf-8').write(s);print('ok',key,len(s))
