from bisect import*
import os
d=os.listdir('/input')[0]
g=open('/input/'+d)
o=''
for _ in range(int(next(g))):
 a=[];next(g)
 for v in map(int,next(g).split()):k=bisect_left(a,v);a[k:k+1]=v,
 o+=f'{len(a)}\n'
open('/output/'+d[:-2]+'out','w').write(o)