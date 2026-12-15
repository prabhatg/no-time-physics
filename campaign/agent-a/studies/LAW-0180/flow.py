from numpy.polynomial.legendre import leggauss
import numpy as np
def compute(r,m,q,n):
    a,b=leggauss(n)
    end=np.pi/(2-r)
    h=q/2
    def axis(span):
        tmax=np.arcsinh(span/m)
        t=(a+1)*tmax/2
        return m*np.sinh(t),m*np.cosh(t)*b*tmax/(2*end)
    k,w=axis(end)
    lt,wl=axis(h)
    rt,wr=axis(end-h)
    y=np.r_[h-lt,h+rt][:,None]
    Z=k[None,:]
    wt=np.r_[wl,wr][:,None]*w[None,:]*(1 if r else .25)
    Q=4*np.sin(h)**2
    I=K=0
    for x,dx in zip(k,w):
        s,c=np.sin(x),np.cos(x)
        G=s*s+np.sin(Z)**2
        M=m+r*(3-c-np.cos(Z))
        v=c*c+r*s*s
        def energy(y):
            B=M-r*np.cos(y)
            return np.sqrt(G+np.sin(y)**2+B*B),B
        e,B=energy(y)
        F=2*(v-s*s*(c+r*B)**2/e**2)/e
        I+=dx*(wt*F/(4*e**2+Q)).sum()
        A,U=energy(y-h)
        D,V=energy(y+h)
        dot=G+np.sin(y-h)*np.sin(y+h)+U*V
        P=v+(v*dot-2*s*s*(c+r*U)*(c+r*V))/(A*D)
        K+=dx*(wt*(F-2*P/(A+D))/Q).sum()
    return I,K,np.sqrt(K/I)
for r in (1,0):
    prev=float("nan")
    for j in range(2,10):
        q=2.**(-j)
        i,k,c=compute(r,.001,q,56)
        e=abs(c-compute(r,.001,q,40)[2])
        print(r,q,'I %.8f K %.8f c %.9f change %.8g refinement %.2g'%(i,k,c,abs(c-1)-prev,e))
        assert e<1.e-8 and (j==2 or abs(c-1)<prev)
        prev=abs(c-1)
