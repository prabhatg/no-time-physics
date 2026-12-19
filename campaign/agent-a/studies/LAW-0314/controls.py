from fractions import Fraction as F
from itertools import permutations
from math import factorial,comb
from pathlib import Path
from flint import arb as A,ctx
ctx.prec=180
def log(*a):print(*(x.str(12) if isinstance(x,A) else format(x,'.12g') if isinstance(x,float) else x for x in a))
def projected(n,x):
    return sum((-x)**j*comb(n,j)/factorial(j) for j in range(n+1))
x=F(1,2)
for n in range(8):
    raw=[];res=[]
    for p in permutations(range(n)):
        tails=[]
        for i,j in enumerate(p):tails.append(1-x*sum(tails[k] for k in range(i) if p[k]<j))
        raw.append(1-x*sum(tails))
        res.append(projected(n,x)+x*sum(projected(sum(k<j for k in p[:i]),x) for i,j in enumerate(p))-1)
    mu=projected(n,x)
    assert sum(raw)==mu*factorial(n)
    log('n orders normalized mean, normalized variance, nonzero residuals',n,len(raw),mu,sum((v-mu)**2 for v in raw)/len(raw),sum(v!=0 for v in res))
    assert any(res)==(n>=2)
for k in range(1,9):
    # Shift algebra on a chiral band of 64 levels. Modify all middle levels in 8 independent ways.
    for j in range(8):
        occ=[1]*12+[int((i+j)%7<3) for i in range(40)]+[0]*12
        term=sum(r-s for r,s in zip(occ,occ[k:]))
        assert term==k
        assert sum(r-s for r,s in zip(occ,occ[k:]+occ[:k]))==0
    for species in range(1,5):
        for flux in (-k,k):
            # For half-odd momenta delta occupancy is counted relative to a fixed sea.
            d=sum(int(i+.5-flux<0)-int(i+.5<0) for i in range(-32,32))
            right=species*d;left=-species*d
            assert right+left==0 and right-left==2*species*flux
            log('species flux vector axial mass/e',species,flux,right+left,right-left,(A(species)/A.pi()).sqrt())
def P(L,s):
    l=(1+s*s).sqrt()
    return L*s*s/l**2+(1-(-l*L).exp())/l**3
for L in [1,2,4]:
    for r in [0,'.25','.5',1,2]:
        s=A(r)
        e=P(L,s);v=(e+P(L,2*s))/2
        if r==0:assert (v-e).contains(0)
        else:assert 0<e<v<L
        log('L rate one-speed two-speed',L,s,e,v)
# Positive quartic costs. Stationary bulk density at |h|=q, m=lambda=1.
for q in [0,F(1,10),1,2]:
    a,b=F(0),F(2)
    for _ in range(180):
        z=(a+b)/2
        if z+z**3<=q:a=z
        else:b=z
    assert a+a**3<=q<=b+b**3
    def arb(v):return A(v.numerator)/v.denominator
    z=arb(a).union(arb(b))
    V=(arb(F(q))-z)**2/2+z**4/4
    if q:assert V>0
    log('charge, equilibrium magnitude, tension',q,z,V)
for n in [2,4,8,16,32]:
    T=A(n);s=1/(4*T)
    for L in [1,2,4]:
        var=4*A(1).exp()/3*(1+A(L).sqrt())**2*L/T**2
        log('n L box bias variance Abel bias variance',n,L,L/T,var,L*s*s,L/(4*T*T))
for f in ['point','lab','sweep']:
    rows=[s.split() for s in Path(f+'.log').read_text().splitlines()]
    if f=='point':
        vals=[abs(float(s[8])) for s in rows if s[0]=='summary' and s[3]!='difference']
        log('endpoint tests max',len(vals),max(vals))
    if f=='lab':
        a=[s for s in rows if s[0]=='test']
        g=[s for s in rows if s[0]=='geometry']
        log('lab trials observations tests failed missing',len([s for s in rows if s[0]=='run'])//6,
            len(a),sum(int(s[-1]) for s in a),sum(int(s[5]) for s in g))
        zz=[abs(float(s[8])/float(s[10])) for s in a if s[6]=='3']
        log('paired tests max',len(zz),max(zz))
    if f=='sweep':
        z=[float(s[-1]) for s in rows]
        log('relative host change',len(z),min(z),max(z))
# Follow-up to the #665 comment. Two half-core matrices stripped of the same
# scalar exp(i*pi/3), which cancels from every commutator. Negative eigendirections
# are e1 and (e1+e2)/sqrt(2), both rotations of e3.
from sympy import diag,Matrix,eye
leftCore=diag(-1,1,1)
B=Matrix([[0,-1,0],[-1,0,0],[0,0,1]])
W=leftCore*B*leftCore.inv()*B.inv()
assert W==diag(-1,-1,1) and leftCore*leftCore.inv()*B*B.inv()==eye(3)
assert (leftCore*B.inv())*(B*eye(3))==leftCore
log('interleaved exact trace vs regrouped trace',W.trace(),3)
