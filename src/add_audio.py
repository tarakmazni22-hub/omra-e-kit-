# Ajoute (ou remplace) un audio et ses repères de synchronisation dans index.html.
# Usage : python3 src/add_audio.py index.html <id> <fichier.mp3> <timing.json>
import sys,json,base64,subprocess,tempfile,os
p,key,mp3,tj=sys.argv[1:5]
# même format léger que le reste de l'app : mono, 32 kHz, 40 kb/s
_t=os.path.join(tempfile.mkdtemp(),'a.mp3')
subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-map_metadata','-1','-ac','1','-ar','32000','-c:a','libmp3lame','-b:a','40k',_t],check=True);mp3=_t
s=open(p,encoding='utf-8').read()
def swap(id,fn):
    global s
    tag=f'id="{id}">';i=s.index(tag)+len(tag);j=s.index('</script>',i)
    d=json.loads(s[i:j]);fn(d);s=s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[j:]
swap('aud',lambda d:d.__setitem__(key,base64.b64encode(open(mp3,'rb').read()).decode()))
swap('tim',lambda d:d.__setitem__(key,json.load(open(tj))))
open(p,'w',encoding='utf-8').write(s);print('ok',key,len(s))
