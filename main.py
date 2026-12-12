from os import getenv,listdir
from json import*
d={}
a,b=[getenv(f'MAKEFUN_{x}PUT_DIR',f'/{x.lower()}put')for x in('IN','OUT')]
f=listdir(a)[0]
for l in open(a+'/'+f):
 if l[1:]:r=loads(l);d.setdefault(r['k'],[]).append(r['v'])
open(b+'/'+f[:-2]+'out','w').write(''.join(f"{k} {len(v:=d[k])} {sum(v)} {min(v)} {max(v)}\n"for k in sorted(d)))
