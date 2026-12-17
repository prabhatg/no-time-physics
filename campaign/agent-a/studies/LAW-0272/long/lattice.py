"""Certify exclusion by analytic and numerical necessary tests. Numerical scan uses the actual linearized leapfrog dispersion."""
import numpy as np
from flint import arb as A,ctx
ctx.prec=140
for n,L in [(56,32),(64,36)]:
    d=A(L)/n
    p=2*(A.pi()/n).sin()/d
    limit=p*p+2*p*(1+2*A(3).sqrt())/d
    assert limit<4
    print(n,'continuous-time upper',limit.str(9))
    w=lambda x:16*np.arcsin(x/16)
    x=2*n/L*np.sin(np.arange(n)*np.pi/n)
    k=np.sqrt(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)
    b=np.roll(k,-1,axis=0)
    E=w(np.sqrt(1+k*k))
    out=w(x[1])+w(k)
    lower=2*w(np.sqrt(1+b*b/4))-out
    # Find every possible violation to 0.03 after the necessary cut.
    # q in +x shifted frame. Use cubic reflections and y-z permutation only.
    i,j,h=np.ogrid[:n,:n,:n]
    candidates=np.argwhere((lower<.03)&(j<=n//2)&(h<=j))
    bound=.03
    for a,c,e in candidates:
        val=(E+np.roll(E,(a+1,c,e),axis=(0,1,2))).min()-out[a,c,e]
        bound=min(bound,val)
    print(n,'convex min, candidates, global gap lower clipped at .03, one-wave min',*(round(float(t),8) for t in [lower.min(),len(candidates),bound,abs(np.roll(E,-1,axis=0)-out).min()]))
    assert bound>.01
# Construct a specific momentum-conserving collinear pair with available energy.
for L in [32,36]:
    for n in [96,128,192,256,384,512,768,1024]:
        def k(j):return 2*n/L*np.sin(np.pi*j/n)
        j=np.arange(1,n//2,2)
        r=(j-1)//2
        diff=k(1)+k(j)-2*np.sqrt(1+k(r)**2)
        i=diff.argmax()
        print('collinear',L,n,j[i],round(float(diff[i]),8))
        if diff[i]>0:
            def kk(a):return 2*n*(A.pi()*int(a)/n).sin()/L
            gap=kk(1)+kk(j[i])-2*(1+kk(r[i])**2).sqrt()
            assert gap>0
            print('Arb excess',gap.str(9))
            break
    else:raise AssertionError
