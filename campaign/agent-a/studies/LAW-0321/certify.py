"""Independent occupation-string implementation with real Arb enclosures."""
from itertools import product
from flint import arb,arb_mat,ctx
import numpy as np
from functools import lru_cache
ctx.prec=160
bits=[x for x in product((0,1),repeat=4) if sum(x)==2]
@lru_cache(None)
def logz(ns,q,s):
    w=[arb(int(i))/5 for i in ns]
    a=[x.sqrt() for x in w]
    v=[(x+y)/2 for x,y in zip([0]+a,a+[0])]
    lapse=[a[0],v[1],v[2],a[-1]]
    B=arb_mat(6,6)
    for i,x in enumerate(bits):
        l=0;u=arb(0)
        for j,r in enumerate(x):
            l+=r-j%2
            u+=lapse[j]*((-1)**j)*(r-j%2)
            if j==3:break
            Y=l-arb((-1)**j)/4+[q,0,s][j]
            u+=w[j]*Y*Y/2
            if x[j]!=x[j+1]:
                k=bits.index(x[:j]+(x[j+1],x[j])+x[j+2:])
                B[i,k]=a[j]/(v[j]*v[j+1]).sqrt()
        assert l==0
        B[i,i]=-2*u
    A=B.exp()
    return sum(A[i,i] for i in range(6)).log()
data=np.loadtxt('mixed.dat')
for strength,sign in product((1,.5),(1,-1)):
    zs=[]
    for row in data[(data[:,3]==strength)&(data[:,4]==sign)]:
        n=tuple(row[:3]);q=strength
        z=logz(n,q,sign*q)+logz(n,0,0)-logz(n,q,0)-logz(n,0,sign*q)
        assert sign*z>0 and abs(z-row[9])<arb('1e-11') and z.rad()<arb('1e-30')
        zs.append(z)
    assert len(zs)==125
    print(strength,sign,'125 signed, radius <1e-30; reference',zs[62].str(16))
