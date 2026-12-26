import re,base64,sys
f,key,img=sys.argv[1:4]
s=open(f,encoding='utf-8').read()
b=base64.b64encode(open(img,'rb').read()).decode()
s2,n=re.subn(r'("%s": "data:image/webp;base64,)[^"]+"'%key,lambda m:m.group(1)+b+'"',s)
assert n==1,n
open(f,'w',encoding='utf-8').write(s2);print(f,'ok')
