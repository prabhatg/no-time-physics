"""Exact link geometry, then rational constants in the projected single-defect bound."""
from fractions import Fraction as F
from collections import defaultdict
from math import sqrt
def shift(x,d,n):
    y=list(x);y[d]+=n;return tuple(y)
def straight(m):
    return {(0,(i,0,0)):1 for i in range(m)}
def rect(m):
    return straight(m)|{(0,(i,1,0)):-1 for i in range(m)}|{(1,(0,0,0)):-1,(1,(m,0,0)):1}
def kick(j):
    edges=defaultdict(lambda:[0]*4)
    for (a,x),v in j.items():
        b,c=(a+1)%3,(a+2)%3
        for normal,y,k,s in ((c,x,0,1),(c,shift(x,b,-1),2,-1),(b,x,3,-1),(b,shift(x,c,-1),1,1)):
            edges[normal,y][k]+=v*s
    out={}
    for u,v in edges.items():
        for i in range(4):out[u,i]=2*v[i]-v[i-1]-v[(i+1)%4]
    return out
def W(x,y):
    return F(sum(v*y.get(i,0) for i,v in x.items()),16)
for m in range(2,129):
    a,b=map(kick,[straight(m),rect(m)])
    assert W(a,a)==F(3*m,2)
    assert W(a,b)==F(13*m-4,8)
    assert W(b,b)==F(13*m+4,4)
    lower=W(a,b)**2/W(b,b)
    if m in [2,8,16,32,48,64,96,128]:
        print(m,W(a,a),W(a,b),W(b,b),lower,'overlap upper %.9f'%sqrt(22/lower))
    if m==64:assert 22/lower<F(4,9)
for energy in [0,1,2,3.5,10,100]:
    for charge in [1,.5,.25]:
        best=(0,0)
        for m in range(2,50000):
            lower=charge**2*(13*m-4)**2/(16*(13*m+4))
            gap=(1-sqrt((4*energy+8)/lower))/m**2
            best=max(best,(gap,m))
        print('E',energy,'charge',charge,'best m',best[1],'relative gap ≥ %.8g'%(best[0]*(1-1.e-7)))
