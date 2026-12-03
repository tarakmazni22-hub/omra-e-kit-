# Injecte le module de localisation dans index.html (app compilée).
import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
js=open('src/geo.js',encoding='utf-8').read();css=open('src/geo.css',encoding='utf-8').read()
assert 'window.GEO=' not in s,'déjà injecté'
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b,1)
rep('<script>window.AGENCY=','<style>'+css+'</style>\n<script>'+js.replace('</','<\\/')+'</script>\n<script>window.AGENCY=')
rep("else if(h==='groupe'&&window.AGENCY)groupe();","else if(h==='groupe'&&window.AGENCY)groupe();else if(h==='carte'&&window.AGENCY&&window.GEO){renderDock('groupe');GEO.render(view,header)}")
rep('<div class="sec-h"><h2>Programme</h2>','${window.GEO?GEO.card():\'\'}<div class="sec-h"><h2>Programme</h2>')
rep('<button type="button" data-lostx>Fermer</button>','${window.GEO?GEO.lostHTML():\'\'}<button type="button" data-lostx>Fermer</button>')
rep("document.body.appendChild(d);document.body.style.overflow='hidden';","document.body.appendChild(d);document.body.style.overflow='hidden';window.GEO&&GEO.lostInit(d);")
open(p,'w',encoding='utf-8').write(s);print('ok',len(s))
