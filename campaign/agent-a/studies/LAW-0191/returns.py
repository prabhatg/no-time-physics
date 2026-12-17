"""Integer enclosures for one-axis return probabilities. No floating sums."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
Q=10**36
L=100000
def ceil(a,b):return (a+b-1)//b
def up(a,b):return ceil(a*b,Q)
def dn(a,b):return a*b//Q
@lru_cache(None)
def prob(t):
    a,b=Q//6**t,ceil(Q,6**t)
    out=[(0,0)]*t+[(a,b)]
    for n in range(t,L):
        u=2*(n+1)*(2*n+1)
        v=n*(n+1)
        w=3*((n+1)**2-t*t)
        if n==t:
            r=Q*u//w
            s=ceil(Q*u,w)
        else:
            r=(Q*(u*r-Q*v))//(r*w)
            s=ceil(Q*(u*s-Q*v),s*w)
        assert 0<r<=s
        a=dn(a,r);b=up(b,s)
        out.append((a,b))
    return out
@lru_cache(None)
def sums(d):
    # m=1/d, D=massless, A=massive, H=D*A, B=A*A
    den=3*d*d+2
    al=Q*3*d*d//den;ah=ceil(Q*3*d*d,den)
    ql=Q*2*d*d//den;qh=ceil(Q*2*d*d,den)
    coeff=[];blo=0;bhi=0
    for n,(a,b) in enumerate(prob(0)):
        a=dn(dn(a,a),a);b=up(up(b,b),b)
        coeff.append((dn(ql,a),up(qh,b),a,b))
        blo+=(n+1)*dn(dn(dn(a,prob(0)[n][0]),ql),Q*2*d*d//den)
        bhi+=(n+1)*up(up(up(b,prob(0)[n][1]),qh),ceil(Q*2*d*d,den))
        ql=dn(ql,al);qh=up(qh,ah)
    # p_n(0)^4 <= (33/28)^2/n². Next massive coefficient <= qh/Q
    return coeff,F(blo,Q),F(bhi,Q)+F(33,28)**2*F(2,L)*F(qh,Q)*d*d
@lru_cache(None)
def box(d,t):
    coeff,bl,bh=sums(d)
    dl=dh=al=ah=0
    for (x,y,a,b),(p,q) in zip(coeff,prob(t)):
        dl+=dn(a,p);dh+=up(b,q)
        al+=dn(x,p);ah+=up(y,q)
    tail=F(2,3)*F(33,28)**2/L
    Dlo=F(2*dl,3*Q);Dhi=F(2*dh,3*Q)+tail
    Alo=F(al,Q);Ahi=min(Dhi,F(ah,Q)+tail)
    return Dlo,Dhi,Alo,Ahi,bl,bh
if __name__=='__main__':
    for d,t in [(10,5),(20,10),(40,20),(80,40)]:
        for s in [0,t,(t+1)//2]:
            print(d,s,*('%.10g'%float(z) for z in box(d,s)))
        prob.cache_clear();sums.cache_clear();box.cache_clear()
