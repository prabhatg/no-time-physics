"""Independent exact rational and Arb checker. No imports from proposal."""
from flint import arb,ctx
from fractions import Fraction as Q
from itertools import product
import csv
ctx.prec=144
assert __debug__
with open('rays.csv') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==24
u,v=arb(2).sqrt(),arb(1)
A=(1,1,-1,-1)
B=(1,-1,1,-1)
D=tuple(Q(i,5) for i in (7,-7,-1,1))
for j in [A,B,D]:
    assert sum(j)==0 and sum(x*x for x in j)==4
assert sum(x*y for x,y in zip(A,B))==sum(x*y for x,y in zip(A,D))==0
def enclose(x,t):
    assert abs(x*10**9-int(t))<arb(1)/2
def moments(Y):
    mean2=sum(v**2 for v in Y)/4
    mean4=sum(v**4 for v in Y)/4
    return mean2,mean4/mean2**2
def ball(x):
    return arb(x.numerator)/x.denominator
def tick(x):
    p=int(float(x)*10**8)
    assert p<x*10**8<p+1
    return p
cases=set()
for row in rows:
    W,L,k=map(int,[row[s] for s in ('W','L','qaxes')])
    key=(W,L,k)
    assert key not in cases
    cases.add(key)
    assert L%W==0 and L%8==0
    ca=u/2 if W==8 else (2+u).sqrt()/2
    sa=(1-ca**2).sqrt()
    cosine=(2+ca)/3*((2+u/2)/3)**k
    c=(2+(2*arb.pi()/W).cosh())/cosine-2
    def sym(C):
        return ((arb.pi()/W).sinh())**2+3*(1-cosine*(2+C)/3)/2
    E=c.acosh()
    assert E>0 and sym(E.cosh()).contains(0)
    assert sym((-E).cosh()).contains(0)
    base=sa*(2+c)/((2+ca)*(c*c-1).sqrt())
    assert base>0
    d=k*(2-u)
    e=4 if k==2 else 0
    def vector(X):
        return [1+(v*r/4+e*ball(s)/8)*d for r,s in zip(A,X)]
    tag=vector(B)
    alt=vector(D)
    for val,col in zip([E,base,base*tag[0],base*alt[0],alt[0]/tag[0]],
                       ['E','base','tagA','tagB','ratio']):
        enclose(val,row[col])
    if k<2:
        assert e==0
        assert row['tagA']==row['tagB'] and int(row['ratio'])==10**9
    else:
        assert alt[0]>tag[0]*101/100
        x,p=moments(tag)
        y,q=moments(alt)
        assert (x-y).contains(0)
        assert q>101*p/100
        assert (e*d)**2*(2-u)/(432*((arb.pi()/W).sinh()**2+arb(3)/2))>0
        if L==16: print('W',W,'floors*1e8','single ratio',tick(alt[0]/tag[0]),
            'same-flavor repeat factors',tick(p),tick(q),'ratio',tick(q/p))
assert cases==set(product((8,16),(16,32,48,64),range(3)))
print('24 ray checks, 8 axial matches, 8 planar separations')
