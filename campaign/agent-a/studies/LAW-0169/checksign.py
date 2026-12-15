from pathlib import Path
import numpy as np,subprocess as sp,tempfile
g=np.random.Generator(np.random.PCG64(169901))
seeds=g.integers(0,2**63,size=8192,dtype=np.int64)
N=g.poisson(512,size=8192)
text=''.join(f'0 {s} {n}\n' for s,n in zip(seeds,N))
source=Path('chain/clock.cpp').read_text().split('  sort(')[0]+"""
  Pt a={0,3*B/10},b={0,-3*B/10};
  int m=0,k=0;
  for(auto &i:p){
   m+=before(i,a)&&before(i,b);
   k+=before(a,i)&&before(b,i);
  }
  cout<<m<<","<<k<<endl;
 }
}
"""
with tempfile.TemporaryDirectory() as d:
 sp.run(['g++','-O3','-std=c++17','-o',d+'/sign','-x','c++','-'],input=source.encode(),check=True)
 x=sp.check_output([d+'/sign'],input=text.encode()).decode()
Path('repeat.csv').write_text(x)
m,k=np.loadtxt('repeat.csv',delimiter=',').T
z=(m-k)/np.sqrt(np.maximum(m+k,1))
print('512 repeat missing mean SE < -.10',sum(m+k==0),'%.7f %.7f'%(z.mean(),z.std(ddof=1)/np.sqrt(len(z))),z.mean()<-.1)
g=np.random.Generator(np.random.PCG64(169902))
m,k=np.loadtxt('same.csv',delimiter=',',dtype=np.int64)[:,1:3].T
for n in (192,576):
 c=m[:n]+k[:n]
 t=(2*m[:n]-c)/np.sqrt(c)
 u=sum(np.count_nonzero(abs(((2*g.binomial(c,.5,size=(500,n))-c)/np.sqrt(c)).sum(axis=1))>=abs(t.sum())) for j in range(100))
 print(n,'two-sided conditional exceedances / 50000',u)
