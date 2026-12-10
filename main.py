import os
from bisect import*
I,O=map(os.getenv,('MAKEFUN_INPUT_DIR','MAKEFUN_OUTPUT_DIR'))
f=os.listdir(I)[0]
d=[*map(int,open(I+'/'+f).read().split())]
i=1;w=open(O+'/'+f[:-2]+'out','w')
for _ in[0]*d[0]:
 n=d[i];i+=1;s=[]
 for x in d[i:i+n]:j=bisect_left(s,x);s[j:j+1]=x,
 i+=n;w.write(f'{len(s)}\n')
