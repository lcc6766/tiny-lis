import os,sys
from bisect import*
t=os.listdir('/input')[0]
sys.stdout=open('/output/'+t[:-2]+'out','w')
for s in list(open('/input/'+t))[2::2]:
 i=[]
 for n in map(int,s.split()):y=bisect_left(i,n);i[y:y+1]=n,
 print(len(i))
