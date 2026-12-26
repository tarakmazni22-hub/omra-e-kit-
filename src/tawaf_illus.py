# Illustration « Pendant le ṭawāf » : vue du ciel, Kaaba, 7 orbites, sens du ṭawāf, départ à la Pierre noire.
import math,random,sys
random.seed(4)
C=300
def P(r,a):return C+r*math.cos(a),C-r*math.sin(a)
o=[]
o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="720" height="720">')
o.append('''<defs>
<radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#17573F"/><stop offset=".5" stop-color="#0A2A20"/><stop offset="1" stop-color="#03120D"/></radialGradient>
<radialGradient id="mt" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#E9FFF5" stop-opacity=".14"/><stop offset="1" stop-color="#B8F5D9" stop-opacity=".03"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4DC9A"/><stop offset="1" stop-color="#B8903F"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gl2" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#3DDC97" stroke-opacity=".07" stroke-width="1.5"/></pattern>
</defs>''')
o.append('<rect width="600" height="600" rx="64" fill="url(#bg)"/><rect width="600" height="600" rx="64" fill="url(#grid)"/>')
# maṭāf
o.append(f'<circle cx="{C}" cy="{C}" r="262" fill="url(#mt)" stroke="#3DDC97" stroke-opacity=".35" stroke-width="2"/>')
# 7 orbites
for i in range(7):
    r=92+i*24
    op=.12+.06*i
    o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="#3DDC97" stroke-opacity="{op:.2f}" stroke-width="{1.5 if i!=4 else 0}" stroke-dasharray="{2 if i%2 else 6} {8 if i%2 else 10}"/>')
# pèlerins
for _ in range(260):
    r=random.uniform(78,250);a=random.uniform(0,2*math.pi);x,y=P(r,a)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.choice([1.6,2,2.4])}" fill="#E9FFF5" fill-opacity="{random.uniform(.25,.7):.2f}"/>')
# orbite mise en avant (r=188) + flèches dans le sens du ṭawāf (inverse des aiguilles d'une montre vu du ciel)
R=188
a0=math.radians(6);a1=math.radians(330)
x0,y0=P(R,a0);x1,y1=P(R,a1)
o.append(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 1 0 {x1:.1f},{y1:.1f}" fill="none" stroke="#3DDC97" stroke-width="7" stroke-linecap="round" filter="url(#gl)"/>')
for k in range(6):
    a=math.radians(40+k*52)
    x,y=P(R,a);ang=math.degrees(math.atan2(-math.cos(a),-math.sin(a)))
    o.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="M-9,-13 L9,0 L-9,13" fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" filter="url(#gl)"/></g>')
# ligne de départ (Pierre noire, à l'est)
o.append(f'<line x1="{C+52}" y1="{C}" x2="{C+262}" y2="{C}" stroke="#3DDC97" stroke-width="4" stroke-dasharray="10 9" filter="url(#gl)"/>')
# Ḥijr Ismā‘īl (côté nord-ouest)
hx,hy=C-26,C-26
o.append(f'<path d="M{C:.1f},{C-57.5:.1f} A40.7,40.7 0 1 0 {C-57.5:.1f},{C:.1f}" fill="none" stroke="#F3F1EC" stroke-opacity=".85" stroke-width="7" stroke-linecap="round"/>')
# Kaaba (coins aux points cardinaux)
k=46
pts=[P(k*math.sqrt(2)/1.0,math.radians(a)) for a in (0,90,180,270)]
pts=[(C+k*1.25,C),(C,C-k*1.25),(C-k*1.25,C),(C,C+k*1.25)]
o.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'" fill="#0B0B0C" stroke="#3DDC97" stroke-opacity=".6" stroke-width="2"/>')
inner=[(C+(x-C)*.78,C+(y-C)*.78) for x,y in pts]
o.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in inner)+'" fill="none" stroke="url(#gold)" stroke-width="3.5"/>')
# porte (face nord-est) et Maqām Ibrāhīm devant
o.append(f'<line x1="{C+18}" y1="{C-40}" x2="{C+34}" y2="{C-24}" stroke="url(#gold)" stroke-width="6" stroke-linecap="round"/>')
o.append(f'<circle cx="{C+66}" cy="{C-66}" r="9" fill="url(#gold)" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"/>')
# Pierre noire
o.append(f'<circle cx="{C+57.5}" cy="{C}" r="9" fill="#FFFFFF" filter="url(#gl2)"/><circle cx="{C+57.5}" cy="{C}" r="16" fill="none" stroke="#B8F5D9" stroke-width="2.5"/>')
o.append('</svg>')
open(sys.argv[1],'w').write('\n'.join(o))
