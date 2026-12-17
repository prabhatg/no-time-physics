from subprocess import check_output
from fractions import Fraction as Q
import sys,numpy as np
from pathlib import Path
exe,stage=sys.argv[1:]
def generate(test,plan):
 rng=np.random.Generator(np.random.PCG64(1694401+test))
 f=Path('test.csv' if test else 'cal.csv')
 with f.open('w') as out:
  header='mean,seed,n,H'
  if test:header+=',n35,h35,n60,h60,nc35,hc35,nc60,hc60'
  print(header,file=out)
  for N,t in plan:
   seeds=rng.integers(0,2**63,size=t,dtype=np.int64)
   seq=''.join(f'{test} {s} {n}\n' for s,n in zip(seeds,rng.poisson(N,size=t)))
   rows=check_output([exe],input=seq.encode()).decode().splitlines()
   assert len(rows)==t
   for s,row in zip(seeds,rows):
    assert str(s)==row.split(',')[0]
    print(f'{N},{row}',file=out)
 return np.loadtxt(f,skiprows=1,delimiter=',',dtype=np.int64)
if stage=='cal':
 c=generate(0,[(32,512),(8192,96)])
 y=[Q(int(c[c[:,0]==n,3].sum()),int((c[:,0]==n).sum())) for n in (32,8192)]
 b=(y[1]-4*y[0])/3
 print('mean heights',*y,'offset',b)
 Path('offset.txt').write_text(str(b)+'\n')
else:
 assert stage=='test'
 b=float(Q(Path('offset.txt').read_text().strip()))
 print('fixed b %.8f'%b)
 x=generate(1,[(512,192),(2048,192),(8192,192)])
 print('N setting method ratio se SD ratio35 ratio60 hit25 hit1 missing')
 for n in (512,2048,8192,0):
  a=x[x[:,0]==n] if n else x
  for i,label in ((4,'bottom'),(8,'center')):
   h=a[:,i+1:i+4:2]
   k=a[:,i:i+4:2]
   methods=[('raw',h/a[:,3:4]),('offset',(h+b)/(a[:,3:4]+b)),('count',(k/a[:,2:3])**.25)]
   for method,est in methods:
    rat=est/[.35,.60]
    ok=np.isfinite(rat)
    pair=rat.mean(axis=1)
    hits=[int(np.all(ok&(abs(rat-1)<=u+1e-12),axis=1).sum()) for u in (.25,.01)]
    print(n,label,method,*['%.6f'%v for v in [rat.mean(),pair.std(ddof=1)/np.sqrt(len(a)),rat.std(ddof=1),*rat.mean(axis=0)]],*hits,int((~ok).sum()))
