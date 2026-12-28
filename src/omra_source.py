# Ajoute la source « Ṣaḥīḥ al-Adhkār » sous chaque invocation des étapes de la Omra (hors sourates).
import sys
JS=('\n;(function(){var S="Ṣaḥīḥ al-Adhkār · authentification de Cheikh al-Albānī";'
    '(window.SECTIONS||[]).forEach(function(s){(s.cards||[]).forEach(function(c){'
    'if(c.ph&&!c.src&&!/^Sourate/.test(c.title||"")&&c.kind!=="quran")c.src=S})})})();\n')
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'Ṣaḥīḥ al-Adhkār · ' in s:print(f,'déjà');continue
    k=s.find('window.MEDINE');assert k>0
    s=s[:k]+JS.lstrip('\n')+s[k:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
