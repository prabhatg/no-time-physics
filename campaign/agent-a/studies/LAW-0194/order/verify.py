"""Independent checks of moments, variance and Ward rank. No optimizer or proposal calls."""
from fractions import Fraction as F
from functools import cache
import json
import numpy as np
from shared import get
from krylov import ranktest,p

e=F(3,100)
q=1-e
@cache
def G(i,j):
    if min(i,j)<0:return 0
    return (e*e*((i==j==0)+G(i-1,j-1))+q*e*(G(i-1,j)+G(i,j-1)))/(1-q*q)

def dot(b,w):
    return sum(x*y*G(i,j) for i,x in enumerate(b) for j,y in enumerate(w))

def polynomial(w,r):
    # value and derivative of the rising polynomial without gamma functions
    x,t=1,0
    val=der=0
    for i,a in enumerate(w):
        val+=a*x
        der+=a*t
        x,t=x*(r+i)/(i+1),(t*(r+i)+x)/(i+1)
    return val,der

def check(d,a,b):
    v=[x-y for x,y in zip(a,b+[0,0],strict=True)]
    assert len(a)==d//2+4 and v[-1]!=0
    for j in range(1,d//2+2):
        f,g=polynomial(v,F(2*j,d))
        assert f==0 and (j<d//2 or g==0)
    # Multiplicities give deg(v) independent constraints, v spans differences.
    assert dot(a,v)==0 and dot(v,v)>0
    assert 0<dot(a,a)<dot(b,b)
    print('infinite variance',d,'ASS/BD',dot(a,a)/dot(b,b),float(dot(a,a)/dot(b,b)))

def tabulate(a,n):
    h=[e]+[0]*(len(a)-1)
    table=[]
    for _ in range(n):
        table.append(sum(x*y for x,y in zip(a,h)))
        h=[q*h[0]]+[q*x+e*y for x,y in zip(h[1:],h)]
    return table

def check_row(d,n,row,a,b,c):
    assert row[0]==n and len(row)==4
    X,R=get(d,n,0)
    z=np.rint(X*10**7).astype('int64')
    T=z[:,0]-z[:,0,None]
    assert np.array_equal(R,(T>0)&(T*T>sum((u-u[:,None])**2 for u in z.T[1:])))
    k=(R.astype('float64')@R.astype('float64')).astype('int64')
    hist=np.bincount(k[R])
    I=np.flatnonzero(R.any(0)&R.any(1))
    v=I[len(I)//2]
    variances=[]
    for w,stamp,label in zip([b,a,c],row[1:],['BD','ASS-U','ASS-C']):
        t=tabulate(w,len(hist))
        variances.append(sum(x*x*int(h) for x,h in zip(t,hist)))
        weights=[x.numerator*pow(x.denominator,-1,p)%p for x in t]
        B=(R*np.array(weights)[k]-np.eye(n,dtype='int64'))%p
        assert np.all(np.diag(B)==p-1) and np.all(B[R&(k==0)]!=0)
        h,r=ranktest(B,v,stamp)
        print('Ward',d,n,label,v,h,r,n-r,flush=True)
        assert n-r<20
    for v,label in zip(variances[1:],['U','C']):
        ratio=v/variances[0]
        lo=int(ratio*10**6)
        assert F(lo,10**6)<=ratio<F(lo+1,10**6)
        print('finite variance',d,n,label,'/BD floors ppm',lo)

assert all(p%i for i in range(2,1416)) and 2*1024*p*p<2**53
for (d,b),(dim,a,c,rows) in zip([(2,[2,-4,2]),(4,[1,-9,16,-8])],json.load(open('witness.json')),strict=True):
    assert d==dim
    a=list(map(F,a))
    c=list(map(F,c))
    assert c==[(5*x-y)/4 for x,y in zip(b+[0,0],a)]
    check(d,a,b)
    print("C infinite/BD",float(dot(c,c)/dot(b,b)))
    for n,row in zip((128,256,512,1024),rows,strict=True):
        check_row(d,n,row,a,b,c)
