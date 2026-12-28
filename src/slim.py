# Allègement : audios réencodés (mono 32 kHz, 40 kb/s) et chargés en fin de page,
# pour que l'interface s'affiche avant la fin du téléchargement des sons.
# Usage : python3 src/slim.py <dossier_mp3_reencodes> index.html [autres.html]
import re,sys,os,json,base64
D=sys.argv[1]
OLD_AUD="const AUD=(()=>{try{return JSON.parse(document.getElementById('aud').textContent)}catch(e){return{}}})(),BLOB={};"
NEW_AUD=("let AUD={};const BLOB={};function loadAud(){const e=document.getElementById('aud');if(!e)return false;"
         "try{AUD=JSON.parse(e.textContent)}catch(x){}return true}loadAud();")
OLD_OEK="window.OEK={audUrl:id=>audUrl(id),"
NEW_OEK=("window.OEK={audReady:()=>{if(!loadAud())return;try{if(audio&&!audio.paused)return}catch(e){}rerender()},"
         "audUrl:id=>audUrl(id),")
TAIL='<script>window.OEK&&OEK.audReady&&OEK.audReady()</script>\n'
for f in sys.argv[2:]:
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<script type="application/json" id="aud">(.*?)</script>\n?',s,re.S)
    d=json.loads(m.group(1))
    for k in d:
        p=os.path.join(D,k+'.mp3')
        if os.path.exists(p):d[k]=base64.b64encode(open(p,'rb').read()).decode()
    blk='<script type="application/json" id="aud">'+json.dumps(d,separators=(',',':'))+'</script>\n'
    s=s[:m.start()]+s[m.end():]
    if OLD_AUD in s:s=s.replace(OLD_AUD,NEW_AUD)
    assert NEW_AUD in s
    if 'audReady:' not in s:
        assert s.count(OLD_OEK)==1;s=s.replace(OLD_OEK,NEW_OEK)
    k=s.rfind('<div id="pwa"');assert k>0
    s=s[:k]+blk+TAIL+s[k:]
    open(f,'w',encoding='utf-8').write(s);print(f,len(s.encode()))
