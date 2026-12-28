# Corrections UX : zones tactiles ≥ 44 px, petits textes agrandis, « Prochaine étape » sur 2 lignes,
# anti-chevauchement des étiquettes 3D.
import sys
CSS='''
/* UX fix 2026-12 */
.chip{min-height:44px;padding:10px 16px;font-size:13.5px}
.spd .chip{min-height:40px;padding:8px 16px}
.fav{width:44px;height:44px;border-radius:14px}
.fav svg{width:20px;height:20px}
.eyebrow,.hero4 .k,.jz-t small,.xph-txt .k,.xp-k,.res small,.im-h small,.g-entry small{font-size:12px}
.tl .t .k{font-size:11.5px}
.ring .v small,.num,.gchip,.g-list .tg{font-size:12px}
.gauge .tap small{font-size:11.5px}
.xp-chaps button small{font-size:11px}
.ml{font-size:12.5px}.ml span{font-size:11.5px}.ml.sm{font-size:11.5px}
.ml[data-ov]{opacity:0!important;pointer-events:none}
.hero4 .meta2 strong{white-space:normal;overflow:visible;text-overflow:clip;line-height:1.25;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
'''
JS='''<script>/* anti-chevauchement des étiquettes 3D */
(function(){function pass(){document.querySelectorAll('.maq,.xp').forEach(function(m){
 var L=[].slice.call(m.querySelectorAll('.ml'));
 L.sort(function(a,b){var pa=(a.classList.contains('hi')||a.classList.contains('focus'))?0:a.classList.contains('sm')?2:1,pb=(b.classList.contains('hi')||b.classList.contains('focus'))?0:b.classList.contains('sm')?2:1;return pa-pb});
 var keep=[];L.forEach(function(e){if(e.style.opacity==='0'||e.style.display==='none'){e.removeAttribute('data-ov');return}var r=e.getBoundingClientRect();if(!r.width)return;
  var hit=keep.some(function(k){return r.left<k.right+4&&r.right>k.left-4&&r.top<k.bottom+3&&r.bottom>k.top-3});
  if(hit){if(!e.hasAttribute('data-ov'))e.setAttribute('data-ov','')}else{e.removeAttribute('data-ov');keep.push(r)}})});}
 setInterval(pass,250)})();</script>
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'UX fix 2026-12' in s:print(f,'déjà');continue
    i=s.rfind('</style>',0,s.find('<body'))
    s=s[:i]+CSS+s[i:]
    k=s.rfind('<div id="pwa"');assert k>0
    s=s[:k]+JS+s[k:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
