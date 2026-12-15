"""Second, purely integer check of the gauge challenge. Outward box propagation.
Scaled Gaussian intervals have format (real lo,real hi,imag lo,imag hi)."""
import numpy as np,gzip,json
from math import factorial
from shared import get
from common import covers
S=10**13
def mul(a,b,c,d):
    t=(a*c,a*d,b*c,b*d)
    return min(t),max(t)
def times(x,y):
    a,b=mul(*x[:2],*y[:2])
    c,d=mul(*x[2:],*y[2:])
    e,f=mul(*x[:2],*y[2:])
    g,h=mul(*x[2:],*y[:2])
    return a-d,b-c,e+g,f+h
def scale(x,d):return x[0]//d,-(-x[1]//d),x[2]//d,-(-x[3]//d)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def arc(t,d):
    # Taylor through 32, exact outward division of each monomial.
    # For a real argument the integral remainder per component is <= |t/d|^33/33!
    assert abs(t)<=3*d and S*3**33<factorial(33)
    a=b=c=e=0
    p=S;q=1
    for j in range(33):
        if j%2:c+=p//q;e-=(-p)//q
        else:a+=p//q;b-=(-p)//q
        p*=t if j%2==0 else -t
        q*=d*(j+1)
    return a-1,b+1,c-1,e+1
def table(X,R,rows):
    links=covers(R)
    C={}
    P=X.tolist()
    for i,j in zip(*np.where(links)):
        t,x=P[i][:2];u,y=P[j][:2]
        C[i,j]=arc(13*(t*y-u*x),20*10**14)
    nexts=[np.flatnonzero(r) for r in links]
    tab={}
    for j,idx,_ in rows:
        w={j:(S,S,0,0)};count={j:1}
        for i in reversed(idx):
            m=[b for b in nexts[i] if b==j or R[b,j]]
            count[i]=sum(count[b] for b in m)
            a=(0,0,0,0)
            for b in m:
                a=add(a,times(C[i,b],w[b]))
            w[i]=scale(a,S)
            tab[i,j]=scale(w[i],count[i])
    return tab
