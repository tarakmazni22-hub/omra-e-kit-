# Construit src/savants.json + savants/*.mp3 à partir des téléchargements officiels.
# Usage : python3 src/build_savants.py <dossier_fatwa_scratch>
import json,sys,re,subprocess,os
sys.path.insert(0,'src');from savants_fr import ITEMS,CATS,FZ_AR,FZ_EP
# Savants affichés dans l'app (Ibn Bāz retiré à la demande du propriétaire, 2026-12-30).
ACTIVE=['bo','fz']
SCHOLARS={'bo':dict(who='bo',short='Ibn ʿUthaymīn',full='Muḥammad Ibn Ṣāliḥ Ibn ʿUthaymīn',letter='ع',hon='رحمه الله'),
 'fz':dict(who='fz',short='al-Fawzān',full='Ṣāliḥ al-Fawzān',letter='ف',hon='حفظه الله'),
 'bb':dict(who='bb',short='Ibn Bāz',full='ʿAbd al-ʿAzīz Ibn Bāz',letter='ب',hon='رحمه الله')}
P=sys.argv[1]
bb={x['id']:x for x in json.load(open(P+'/bb.json'))+json.load(open(P+'/bb_med.json'))}
bo={x['id'][:8]:x for x in json.load(open(P+'/bo_sel.json'))}
fz=json.load(open(P+'/fz/sel.json'))
CATAR=set()
for x in bb.values():pass
def clean_bb(a):
    src=''
    m=re.search(r'\((دروس[^)]*)\)',a)
    if m:src=m.group(1);a=a.replace(m.group(0),'')
    out=[]
    for l in a.split('\n'):
        l=l.strip()
        if l.startswith('المقدم') or l.startswith('مراد الشيخ'):break
        if re.fullmatch(r'\[\d+\]',l) or not l:continue
        out.append(l)
    while out and len(out[-1])<40 and not re.search(r'[.،؟!:]',out[-1]):out.pop()
    t=' '.join(out);t=re.sub(r'\s+([،.:؛])',r'\1',t);t=re.sub(r'\s*\[\d+\]','',t)
    return t.strip(),src
def clean_bo(x):
    t=x['full'];t=t.split('الجواب:',1)[-1]
    t=re.sub(r'(الشيخ|الشيخ :)\s*:?','',t,count=1) if t.strip().startswith('الشيخ') else t
    t=t.split('إلى هنا ننتهي')[0]
    t=re.sub(r'\s+',' ',t).strip();t=re.sub(r'\s*نعم\.?$','',t).strip()
    return t
SER={'لقاء الباب المفتوح':'Liqāʾ al-Bāb al-Maftūḥ','اللقاء الشهري':'al-Liqāʾ ash-Shahrī','الشريط رقم':'enregistrement n°','المرأة':'Fatwas sur la femme'}
def src_bo(s):
    s=s.strip()
    for k,v in SER.items():
        if s.startswith(k):
            n=re.search(r'\[(\d+)\]',s);return v.replace(' n°','')+(f' n° {n.group(1)}' if n else '')
    return s
os.makedirs('savants',exist_ok=True)
out=[]
for it in ITEMS:
    who,key,cat,q,fr=it[:5];note=it[5] if len(it)>5 else ''
    if who not in ACTIVE:continue
    if who=='bb':
        x=bb[key];ar,ss=clean_bb(x['a']);mp=f'{P}/bb_mp3/{key}.mp3'
        src='Site officiel du Cheikh Ibn Bāz'+(' · Cours sur Bulūgh al-Marām' if ss else '');url=x['url'];name='Cheikh ʿAbd al-ʿAzīz Ibn Bāz'
    elif who=='fz':
        x=fz[key];ar=FZ_AR[key];mp=f'{P}/fz/mp4/{key}.mp4'
        ep=FZ_EP.get(key);src='Émission « Nūr ʿalā ad-Darb »'+(f' · épisode n° {ep}' if ep else '')+' · extrait par le projet Kibār al-ʿUlamāʾ';url=f'https://archive.org/details/{key}_202012';name='Cheikh Ṣāliḥ al-Fawzān'
    else:
        x=bo[key];ar=clean_bo(x);mp=f'{P}/bo_mp3/{key}.mp3'
        src='Site officiel du Cheikh Ibn ʿUthaymīn · '+src_bo(x['src']);url='https://binothaimeen.net/';name='Cheikh Muḥammad Ibn ʿUthaymīn'
    fid=f'{who}-{key}';dst=f'savants/{fid}.mp3'
    if not os.path.exists(dst):
        subprocess.run(['ffmpeg','-v','error','-y','-i',mp,'-vn','-map_metadata','-1','-af','highpass=f=70,loudnorm=I=-17:TP=-1.5','-ac','1','-ar','22050','-b:a','32k',dst],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dst],capture_output=True,text=True).stdout)
    out.append(dict(id=fid,who=who,name=name,cat=cat,q=q,fr=fr,note=note,ar=ar,title_ar=x['title'],src=src,url=url,dur=round(d,1)))
CATS=[c for c in CATS if any(o['cat']==c[0] for o in out)]
ORD=[c[0] for c in CATS];out.sort(key=lambda o:ORD.index(o['cat']))
for o in out:o['arl']='Transcription arabe (automatique, à vérifier)' if o['who']=='fz' else 'Texte arabe original'
json.dump(dict(cats=CATS,scholars=[SCHOLARS[w] for w in ACTIVE],items=out),open('src/savants.json','w'),ensure_ascii=False,indent=1)
print(len(out),'fiches',sum(o['dur'] for o in out)/60,'min')
