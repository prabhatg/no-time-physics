"""Independent verifier. Real balls only for free energy floors, then rational arithmetic."""
from flint import arb,ctx
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from itertools import product
import sys,csv
ctx.prec=160
@lru_cache(None)
def line(W,L):
    a=2*arb.pi()/W
    w=[F(1)]
    raw=[arb(1)]
    for i in range(1,L):
        b=3*(a.cosh()+2)/(2+(2*i*arb.pi()/L).cos())-2
        v=b.acosh()/a*10**10
        raw.append(v/10**10)
        k=int(v.floor().unique_fmpz())
        assert k<v<k+1 and k>10**10
        w.append(F(k,10**10))
    assert w[1:]==w[:0:-1]
    u=L//W
    for j in range(1,L):
        s=raw[(u+j)%L]+raw[(u-j)%L]
        assert 0<s-2*raw[u]<2*(raw[j]-1)
    return w
def root(x):
    t=10**14
    y=isqrt(int(x*t*t))
    assert 0<=y and y*y<=x*t*t<(y+1)**2
    return F(y,t),F(y+1,t)
def box(a,b,scale=10**7):
    assert 0<a<=b
    lo=a*scale//1
    hi=-((-b*scale)//1)
    assert hi-lo<=10
    return lo,hi
def label(lo,hi):
    if hi<9900000 or lo>10100000:return 0
    assert 9900000<lo<=hi<10100000
    return 1
def bubble(w,h,e,n):
    L=len(w)
    total=0
    for i in range(L):
        a=w[(n+i)%L];b=w[n-i]
        s=a+b
        assert s>e
        if h=='c':total+=s/(2*a*b*(s*s-e*e))
        elif h=='b':total+=1/(4*a*b*(s-e))
        else:total+=1/(s-e)
    return total/L
def run(rows):
    for r,(W,L,t,h) in zip(rows,product([8,16],[16,32,48,64],[100,150,180,195],'abc'),strict=True):
        assert r[:4]==[str(W),str(L),str(t),h]
        w=line(W,L)
        J=range(L)
        u=L//W
        assert W*u==L
        S=[w[(u-i)%L]+w[(u+i)%L] for i in J]
        T=min(S)
        assert T==S[0]
        assert all(S[i]-T<=2*(w[i]-1) for i in J)
        assert all(S[i]>T and S[i]-T<2*(w[i]-1) for i in range(1,L))
        def B(e,n):return bubble(w,h,e,n)
        m=F(t,100)
        lo,hi=(F(int(z),10**9) for z in r[4:])
        assert m<lo<hi<T
        assert B(lo,u)<B(m,0)<B(hi,u)
        A,B0=root(F(8));C,D=root(m*m+4)
        g=(T-hi)/(B0-C);f=(T-lo)/(A-D)
        assert 0<g<=f
        if h=='a':assert g*g>2
        p,q=box(g,f)
        l,b=box(root((lo*lo-m*m)/4)[0],root((hi*hi-m*m)/4)[1])
        yield W,L,t,h,T,p,q,l,b,label(p,q),label(l,b)
if __name__=='__main__':
    f=list(csv.reader(open(sys.argv[1] if len(sys.argv)>1 else 'brackets.csv')))
    assert f[0]==['W','L','E0','kind','lower1e9','upper1e9']
    values=list(run(f[1:]))
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('W L rest100 kind edge scoreLo1e7 scoreHi1e7 speedLo1e7 speedHi1e7 gapPass speedPass'.split())
    out.writerows(values)
