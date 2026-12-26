import sys
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    a='<img src="${IMGS[c.img]}" alt="" width="260">';b='<img src="${IMGS[c.img]}" alt="" width="260" data-img="${c.img}">'
    c='<img src="${IMGS[c.img]}" alt="">';d='<img src="${IMGS[c.img]}" alt="" data-img="${c.img}">'
    n1=s.count(a);s=s.replace(a,b);n2=s.count(c);s=s.replace(c,d)
    css='.card img{display:block;max-width:100%;height:auto;margin:2px auto}'
    assert css in s
    s=s.replace(css,css+'\nimg[data-img="tawaf_cercle"]{width:100%;max-width:100%;border-radius:22px;margin:14px 0 6px}',1)
    open(f,'w',encoding='utf-8').write(s);print(f,n1,n2)
