from pathlib import Path
from score import *
import sys
out=Path(sys.argv[1])
for d in [2,4]:
  for n in [81,256,625]:
    for j in ([0,-1] if n==256 else [0]):
      E,L,m=prepare(d,n,j)
      for s in ([0,1] if j==0 else [0]):
        a=(s==1)|(m==2)
        tag=f'{d}-{n}-{abs(j)}-{s}'
        with (out/(tag+'.in')).open('w') as f:
            print(len(E),a.sum(),d*10000+n*10+abs(j)*2+s,file=f)
            np.savetxt(f,np.column_stack([m[a],L[a]]),fmt='%d')
