# Ajoute la fiche « La prière mortuaire » dans index.html (app compilée).
import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'window.JANAZA' not in s,'déjà injecté'
js=open('src/janaza.js',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
rep('<script type="application/json" id="aud">','<script>'+js.replace('</','<\\/')+'</script>\n<script type="application/json" id="aud">')
rep("PAR={omra:{list:S,pre:'etape',label:'Étape',back:'#omra'},medine:{list:MS,pre:'lieu',label:'Étape',back:'#medine'}};",
    "PAR={omra:{list:S,pre:'etape',label:'Étape',back:'#omra'},medine:{list:MS,pre:'lieu',label:'Étape',back:'#medine'}};if(window.JANAZA)PAR.janaza={list:[window.JANAZA],pre:'janaza',label:'Fiche',back:'#accueil',solo:1};")
rep("function parOf(id){return S.some(x=>x.id===id)?PAR.omra:PAR.medine}","function parOf(id){return id==='janaza'&&PAR.janaza?PAR.janaza:S.some(x=>x.id===id)?PAR.omra:PAR.medine}")
rep("renderDock(P===PAR.omra?'omra':'medine');const i=L.findIndex(s=>s.id===id);","renderDock(P===PAR.omra?'omra':P===PAR.medine?'medine':'accueil');const i=L.findIndex(s=>s.id===id);")
rep("""let h=settingsHTML()+`<div class="chips" aria-hidden="true">${L.map((x,k)=>`<a class="${k===i?'c':done[x.id]?'d':''}"></a>`).join('')}</div>
  <section class="shead"><div class="n">${String(i+1).padStart(2,'0')}<small>sur ${String(L.length).padStart(2,'0')}</small></div>""",
    """let h=settingsHTML()+(P.solo?'':`<div class="chips" aria-hidden="true">${L.map((x,k)=>`<a class="${k===i?'c':done[x.id]?'d':''}"></a>`).join('')}</div>`)+`
  <section class="shead">${P.solo?`<span class="sh-k">Bon à savoir · au Ḥaram</span>`:`<div class="n">${String(i+1).padStart(2,'0')}<small>sur ${String(L.length).padStart(2,'0')}</small></div>`}""")
rep("if(h.startsWith('etape-'))section(h.slice(6),PAR.omra);","if((h==='janaza'||h.startsWith('janaza-'))&&PAR.janaza)section('janaza',PAR.janaza);else if(h.startsWith('etape-'))section(h.slice(6),PAR.omra);")
rep("function index(){const out=[];[PAR.omra,PAR.medine].forEach(P=>","function index(){const out=[];[PAR.omra,PAR.medine,PAR.janaza].filter(Boolean).forEach(P=>")
rep("where:(P===PAR.omra?'Omra':'Médine')+' · '+s.title","where:(P===PAR.omra?'Omra':P===PAR.medine?'Médine':'Bon à savoir')+' · '+s.title")
rep("where:(P===PAR.omra?'Omra · ':'Médine · ')+s.title","where:(P===PAR.omra?'Omra · ':P===PAR.medine?'Médine · ':'Bon à savoir · ')+s.title")
rep("/^maqam-[23]$/","/^(maqam-[23]|janaza-3)$/",2)
# carte d'accès : accueil, Omra, Médine
card="""<a class="jz" href="#janaza"><span class="jz-i">${ico('pray')}</span><span class="jz-t"><small>Bon à savoir · au Ḥaram</small><strong>La prière mortuaire</strong><span>Les 4 takbīr et les invocations, pas à pas</span></span>${ico('arrow')}</a>"""
rep('<section class="xph" aria-label="Expérience 3D">',('${window.JANAZA?`'+card+'`:\'\'}')+'\n  <section class="xph" aria-label="Expérience 3D">')
rep("<h1>Les étapes <span class=\"l\">de la ‘Omra</span></h1>`+timeline(0,PAR.omra)}","<h1>Les étapes <span class=\"l\">de la ‘Omra</span></h1>`+timeline(0,PAR.omra)+(window.JANAZA?`"+card+"`:'')}")
rep("`+timeline(0,PAR.medine)}","`+timeline(0,PAR.medine)+(window.JANAZA?`"+card+"`:'')}")
css="""<style>
.jz{display:flex;align-items:center;gap:14px;margin:16px 0 4px;padding:14px 16px;border-radius:22px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);box-shadow:0 12px 30px -22px rgba(11,46,37,.5)}
.jz>svg{flex:none;width:20px;height:20px;color:var(--mousse)}
.jz-i{flex:none;width:48px;height:48px;border-radius:15px;display:grid;place-items:center;background:linear-gradient(135deg,#2B6858,#134337);color:var(--mint)}.jz-i svg{width:24px;height:24px}
.jz-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}.jz-t small{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mousse);font-weight:600}.jz-t strong{font-size:16px}.jz-t>span{font-size:13px;color:var(--muted)}
.sh-k{display:inline-block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mint);font-weight:600;margin-bottom:6px}
</style>
"""
rep('<script type="application/json" id="aud">',css+'<script type="application/json" id="aud">')
open(p,'w',encoding='utf-8').write(s);print('ok',len(s))
