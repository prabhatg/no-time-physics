"""Integer unbounded-lattice insertion test. No fitted propagation speed."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial
def shift(a,i,s):
    b=list(a);b[i]+=s;return tuple(b)
def edges(x):
    d,p=x
    a,b=(d+1)%3,(d+2)%3
    return [((a,p),1),((b,shift(p,a,1)),1),((a,shift(p,b,1)),-1),((b,p),-1)]
def incidence(e):
    a,p=e
    b,c=(a+1)%3,(a+2)%3
    return [((c,p),0,1),((c,shift(p,b,-1)),2,-1),((b,p),3,-1),((b,shift(p,c,-1)),1,1)]
def lift(j):
    f=defaultdict(lambda:[0]*4)
    for e,val in j.items():
        if val:
            for g,k,s in incidence(e):f[g][k]+=s*val
    return f
def collect(f):
    j=defaultdict(int)
    for g,vec in f.items():
        for (e,s),val in zip(edges(g),vec):j[e]+=s*val
    return j
def B(v):return [v[1]-v[0],v[2]-v[1],v[3]-v[2],v[0]-v[3]]
def Bt(v):return [v[3]-v[0],v[0]-v[1],v[1]-v[2],v[2]-v[3]]
def L(v):return Bt(B(v))
def square(i):return dict(edges((2,(i,0,0))))
n={g:Bt(v) for g,v in lift(square(0)).items()}
total=F(0)
for m in range(13):
    y={g:B(L(v)) for g,v in n.items()}
    j=collect(y)
    def measure(i):return F(sum(v*j[e] for e,v in square(i).items()),8*4**m)
    coeff=(measure(6)+measure(7))/2
    total+=coeff*F(1,16**m*factorial(2*m))
    print(m,measure(0),measure(6),measure(7),coeff,'partial %.14g'%float(total))
    if m==0:assert measure(0)==9
    if m<12:
        z=lift(j)
        for g,v in y.items():
            z[g]=[a-4*b for a,b in zip(z[g],v)]
        n={g:Bt(v) for g,v in z.items() if any(v)}
err=F(9,factorial(26))*F(28*27,28*27-1)
print('tail bound',err,'%.9g'%float(err))
assert F(27,10**13)<total-err<total+err<F(29,10**13)
