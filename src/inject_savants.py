# Ajoute la rubrique « Questions aux savants » (route #savants) dans index.html.
import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'window.SAVANTS_DATA' not in s,'déjà injecté'
data=json.load(open('src/savants.json',encoding='utf-8'))
js=open('src/savants.js',encoding='utf-8').read();css=open('src/savants.css',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
blob='<style>'+css+'</style>\n<script>window.SAVANTS_DATA='+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+';\n'+js.replace('</','<\\/')+'</script>\n'
rep("<script>\n(function(){\n const LOGO=",blob+"<script>\n(function(){\n const LOGO=")
rep("function route(){animId++;const h=(location.hash||'#accueil').slice(1);\n  if(",
    "function route(){animId++;const h=(location.hash||'#accueil').slice(1);\n  if(h.startsWith('savants')&&window.SAV)SAV.render(view,header,renderDock,h);else if(")
rep("""<span>Les 4 takbīr et les invocations, pas à pas</span></span>${ico('arrow')}</a>`:''}
  <section class="xph" aria-label="Expérience 3D">""","""<span>Les 4 takbīr et les invocations, pas à pas</span></span>${ico('arrow')}</a>`:''}
  ${window.SAV?SAV.homeCard():''}
  <section class="xph" aria-label="Expérience 3D">""")
rep("h+=`<div class=\"pager\">${prev?","h+=(window.SAV&&!P.solo?SAV.stepLink(s.id):'');h+=`<div class=\"pager\">${prev?")
rep("title:c.title,txt:[c.title,c.ph,c.fr,c.intro].join(' ')})})));return out}",
    "title:c.title,txt:[c.title,c.ph,c.fr,c.intro].join(' ')})})));(window.SAVANTS_DATA?SAVANTS_DATA.items:[]).forEach(x=>out.push({h:'#savants',jump:'sv-'+x.id,where:'Questions aux savants · '+(SAVANTS_DATA.scholars.find(y=>y.who===x.who)||{}).short,title:x.q,txt:x.q+' '+x.fr}));return out}")
rep("function renderDock(cur){const items=[['accueil','Accueil','home'],['omra','Omra','kaaba'],['medine','Médine','mosque'],['favoris','Favoris','star']];",
    "function renderDock(cur){const items=[['accueil','Accueil','home'],['omra','Omra','kaaba'],['medine','Médine','mosque'],['savants','Q&R','qa'],['favoris','Favoris','star']];if(!window.SAV)items.splice(3,1);")
rep("${i==='users'?GI.users:ico(i)}","${i==='users'?GI.users:i==='qa'?SAV.dockIcon:ico(i)}")
open(p,'w',encoding='utf-8').write(s);print('ok',len(s))
