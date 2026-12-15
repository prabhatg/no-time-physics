from pathlib import Path
import subprocess as sp, tempfile
import numpy as np
source=Path('chain/clock.cpp').read_text()
addon="""
  int c=0,f=0,d=0;
  Pt X={0,3*B/10}, Y={0,-3*B/10};
  for(auto &q:p){
   bool j=before(q,X),k=before(q,Y),l=before(X,q),m=before(Y,q);
   c+=j&&k; f+=l&&m; d+=(j!=k)+(l!=m);
   assert(!((j||k)&&(l||m)));
  }
  cout<<","<<c<<","<<f<<","<<d;
"""
assert source.count('  cout<<seed;')==1
with tempfile.TemporaryDirectory() as td:
 exe=td+'/same'
 sp.run(['g++','-O3','-std=c++17','-o',exe,'-x','c++','-'],input=source.replace('  cout<<seed;', '  cout<<seed;'+addon).encode(),check=True)
 rows=np.loadtxt('chain/test.csv',skiprows=1,delimiter=',',dtype=np.int64)
 text=''.join(f'1 {s} {n}\n' for _,s,n,*_ in rows)
 lines=sp.check_output([exe],input=text.encode()).decode()
 ar=np.loadtxt(lines.splitlines(),delimiter=',',dtype=np.int64)
 assert np.array_equal(ar[:,0],rows[:,1]) and np.array_equal(ar[:,4:],rows[:,2:])
np.savetxt('same.csv',ar[:,:4],fmt='%d',delimiter=',',header='seed,past,future,xor')
def stats(x):return '%.6f se %.6f'%(x.mean(),x.std(ddof=1)/np.sqrt(len(x)))
for n in [512,2048,8192,0]:
 I=rows[:,0]==n if n else slice(None)
 P,F,D=ar[I,1:4].T
 N=rows[I,0]
 C=P+F
 ok=(C>0)&(D>0)
 assert np.all((C-(P-F))%2==0)
 def read(p,f):
  a=(2*(p+f)+D)/(4*N)
  b=(p+f)/(2*N)
  lo=np.zeros_like(b);hi=lo+1
  for _ in range(55):
   u=(lo+hi)/2
   i=a*u*u*(3-u)<b*(1+u)
   lo[i]=u[i];hi[~i]=u[~i]
  return a**.25*(1-lo)/np.sqrt(np.where(ok,lo,1)),(p-f)/np.sqrt(np.maximum(C,1))
 S,Z=read(P,F);r,t=read(F,P)
 assert np.array_equal(r,S) and np.array_equal(t,-Z)
 H=rows[I,3];b=61/72
 clock=np.ones(len(N),dtype=bool)
 for idx,y in [(5,.35),(7,.6)]:clock&=abs((rows[I,idx]+b)/(H+b)/y-1)<=.25
 dist=ok&(abs(S/.3-1)<=.25)
 print(n,'missing positive zero negative distance clock joint',sum(~ok),sum(P>F),sum(P==F),sum(P<F),sum(dist),sum(clock),sum(clock&dist))
 print('Z',stats(Z),'Z2',stats(Z*Z),'Z*(s/.3-1)',stats(Z*(S/.3-1)))
