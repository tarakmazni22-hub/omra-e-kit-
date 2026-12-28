# Mentionne une seule fois la source des invocations, en haut de la page « Les étapes de la ʿOmra ».
import re,sys
NOTE='<p class="osrc">Invocations tirées de <b>Ṣaḥīḥ al-Adhkār</b> · authentification de Cheikh al-Albānī</p>'
CSS='.osrc{font-size:13px;font-weight:500;color:var(--mousse,#2B6858);margin:6px 0 18px;padding-left:10px;border-left:2px solid #3DDC97}.osrc b{font-weight:700}'
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    s=re.sub(r';\(function\(\)\{var S="Ṣaḥīḥ al-Adhkār · authentification de Cheikh al-Albānī";.*?\}\)\(\);\n','',s,count=1,flags=re.S)
    assert 'var S="Ṣaḥīḥ' not in s
    h='<h1>Les étapes <span class="l">de la ‘Omra</span></h1>`+timeline'
    assert s.count(h)==1
    if NOTE not in s:
        s=s.replace(h,h.replace('</h1>`','</h1>'+NOTE+'`'))
        s=s.replace('</style>',CSS+'\n</style>',1)
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
