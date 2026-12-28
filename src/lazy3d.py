# Fluidité : la maquette 3D se construit après l'affichage de la page (et seulement quand elle approche de l'écran).
import sys
OLD=("window.mountMaps=function(root){(root||document).querySelectorAll('[data-maq]').forEach(el=>{if(el._on)return;el._on=1;\n"
" if(OK){try{build(el,el.dataset.maq||'baqi',{});return}catch(e){console.warn(e)}}\n"
" const cv=document.createElement('canvas');cv.className='map3d';el.replaceWith(cv);window.mountMap2D&&mountMap2D(cv)})};")
NEW=("window.mountMaps=function(root){(root||document).querySelectorAll('[data-maq]').forEach(el=>{if(el._on)return;el._on=1;\n"
" const go=()=>{if(!el.isConnected)return;if(OK){try{build(el,el.dataset.maq||'baqi',{});return}catch(e){console.warn(e)}}\n"
" const cv=document.createElement('canvas');cv.className='map3d';el.replaceWith(cv);window.mountMap2D&&mountMap2D(cv)};\n"
" const later=()=>setTimeout(()=>requestAnimationFrame(go),80);\n"
" if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){io.disconnect();later()}},{rootMargin:'250px'});io.observe(el)}else later()})};")
CSS=('.maq:not(:has(canvas)){background:radial-gradient(60% 50% at 50% 50%,rgba(61,220,151,.18),transparent 70%),#0B2A20;'
     'animation:maqp 1.4s ease-in-out infinite alternate}@keyframes maqp{from{opacity:.65}to{opacity:1}}\n')
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'const later=()=>' in s:print(f,'déjà');continue
    assert s.count(OLD)==1;s=s.replace(OLD,NEW)
    i=s.rfind('</style>',0,s.find('<body'));s=s[:i]+CSS+s[i:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
