import numpy as np
from numpy.random import Generator,PCG64
from math import isqrt
rng=Generator(PCG64(216271))
# Fixed point with 18-bit phase grid. All tags lie in (1/80) Z.
B=2**18
S=80*B
def count(t,x,ph):
    # Endpoint locations (0,0) and (t,x) in the lattice chart
    st,sx,sy,sz=map(int,ph)
    # Full bounds to T=32 permit exact int64 squared Euclidean distances.
    # The two cones at fixed t',x' intersect in a y,z disk.
    tc=(np.arange(t//S+1)*S+st)[:,None]
    xc=(np.arange(-t//S-1,t//S+1)*S+sx)[None,:]
    m=np.minimum(tc**2-xc**2,(t-tc)**2-(x-xc)**2)
    m=m[(m>=0)&(tc<=t)]
    if not m.size:return 0
    top=isqrt(int(m.max()))//S
    yc=np.arange(-top-1,top+1)*S+sy
    zc=np.arange(-top-1,top+1)*S+sz
    z2=np.sort(zc**2)
    total=int(np.searchsorted(z2,m[:,None]-yc[None,:]**2,side='right').sum())
    return total-int(st==sx==sy==sz==0)-int(st==t%S and sx==x%S and sy==sz==0)
def brute(t,x,ph):
    d=t//S+1;total=0
    for a in range(d+1):
      v=a*S+int(ph[0])
      if v>t:continue
      for i in range(-d,d+1):
       w=i*S+int(ph[1])
       for j in range(-d,d+1):
        for k in range(-d,d+1):
         g=(j*S+int(ph[2]))**2+(k*S+int(ph[3]))**2
         total+=0<v<t and w*w+g<=v*v and (x-w)**2+g<=(t-v)**2
    return total
print('boost,T,tag,rep,sites,retained')
for boost in (0,1):
 for T in (4,8,16,32):
  for tag,t,x in [('C',15,5),('A',20,0),('B',24,0),('AB',24,14),('BA',20,-14)]:
    a,b=((5*t-3*x)*T*B,(5*x-3*t)*T*B) if boost else (4*t*T*B,4*x*T*B)
    assert (a+abs(b)+2*S)**2<2**63-1
    for j in range(-1,256):
        p=80*rng.integers(0,B,size=4) if j>=0 else [0]*4
        n=count(a,b,p)
        if j in (-1,0) and T==4:assert n==brute(a,b,p)
        print(boost,T,tag,j,n,rng.binomial(n,.5) if j>=0 else '',sep=',')
