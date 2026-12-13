"""Resolvent audit. Exact rational probability, no sampled eigenstates."""
import numpy as np
from fractions import Fraction
from math import gcd
import csv

def resolvent(g2=1):
    # Independently order the physical basis: launch chain, rotor leg, displaced leg.
    p=25;M=104;m=7
    N=p+2*(M+1)
    R=lambda j:p+j
    S=lambda j:p+M+1+j
    links=[(i,i+1,2) for i in range(p)]
    links.extend((S(i),S(i+1),2) for i in range(M))
    links.extend((R(i),R(i+1),2) for i in range(1,M))
    links.extend((R(i),S(i),g2) for i in range(M+1))
    # Faddeev-LeVerrier for A=-2H. f=det(zI-A), g and h are traces
    # of adj(zI-A) against the input and the accepted task projector.
    B=np.eye(N,dtype=object)
    f=[1];g=[];h=[]
    ii=np.arange(N)
    for j in range(1,N+1):
        g.append(B[0,0]);h.append(sum(B.diagonal()[S(m):]))
        U=np.zeros_like(B)
        for a,b,w in links:
            U[a]+=w*B[b];U[b]+=w*B[a]
        c,t=divmod(-U.trace(),j)
        assert not t
        f.append(c);U[ii,ii]+=c;B=U
    assert not np.any(B)
    assert not any(f[1::2]+g[1::2]+h[1::2]) and N%2
    # f=z F(z²). Work in y=z² modulo y F(y), which also handles z=0.
    mod=[0]+f[::2][::-1];n=len(mod)-1
    fp=[(2*i+1)*a for i,a in enumerate(mod[1:])]
    def mult_y(poly):
        high=poly[-1]
        return [a-high*b for a,b in zip([0]+poly[:-1],mod)]
    # Fraction-free polynomial Euclidean algorithm, retaining coefficient
    # of f' and dividing out common integer factors at every elimination.
    r0,b0=mod[:],[0]
    r1,b1=fp[:],[1]
    def cancel(a,b,x,y,offset):
        return [x*(a[i] if i<len(a) else 0)-
                y*(b[i-offset] if offset<=i<len(b)+offset else 0)
                for i in range(max(len(a),len(b)+offset))]
    while len(r1)>1:
        if len(r0)<len(r1):
            r0,r1,b0,b1=r1,r0,b1,b0
        offset=len(r0)-len(r1);x,y=r1[-1],r0[-1]
        r0=cancel(r0,r1,x,y,offset);b0=cancel(b0,b1,x,y,offset)
        while r0 and r0[-1]==0:r0.pop()
        assert r0, "multiple root"
        d=gcd(*r0,*b0)
        r0=[v//d for v in r0];b0=[v//d for v in b0]
        if len(r0)==1:
            r1,b1=r0,b0
            break
    den=r1[0]
    def mul(a,b):
        c=[0]*n
        for k in a:
            c=[x+k*y for x,y in zip(c,b)]
            b=mult_y(b)
        return c
    assert den and mul(b1,fp)==[den]+[0]*(n-1)
    coeff=mul(b1,g[::2][::-1])
    # Leading coeff of (u*h mod f), u*f'=g mod f, by interpolation.
    poly=h[::2][::-1]
    top=0
    for a in coeff:
        top+=a*poly[-1]
        poly=mult_y(poly)
    return Fraction(top,int(den))

if __name__=='__main__':
    with open('occupation.csv') as f:rows=list(csv.DictReader(f))
    for k in (1,16):
        value=resolvent(k)
        ref=next(float(r['blankLatch']) for r in rows if r['r']=='4' and r['d']=='3'
            and float(r['g'])==k/2 and r['kind']=='real' and float(r['shift'])==0)
        assert 0<value<1 and abs(float(value)-ref)<1e-10
        print('2g',k,'probability',float(value),'exact (hex)',hex(value.numerator),hex(value.denominator),flush=True)
