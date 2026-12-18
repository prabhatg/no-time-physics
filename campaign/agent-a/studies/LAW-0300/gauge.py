"""Finite gauge-probe checks. Python integers and python-flint only."""
from itertools import product
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=160
def gauge(L):
    V=L**3
    xs=list(product(range(L),repeat=3))
    idx={x:i for i,x in enumerate(xs)}
    def move(x,i,s=1):
        return tuple((z+(s if i==j else 0))%L for j,z in enumerate(x))
    def edge(x,i):
        return idx[x]*3+i
    def path(x,y):
        p=[]
        for i in range(3):
            d=(y[i]-x[i]+L//2)%L-L//2
            for _ in range(abs(d)):
                if d>0:
                    p.append(edge(x,i))
                    x=move(x,i)
                else:
                    x=move(x,i,-1)
                    p.append(edge(x,i))
        assert x==y
        return p
    synd=[0]*(3*V)
    incidence=[0]*(3*V)
    f=0
    for x in xs:
        for i in range(3):
            incidence[edge(x,i)]=(1<<idx[x])^(1<<idx[move(x,i)])
            for j in range(i):
                for e in [edge(x,i),edge(x,j),edge(move(x,j),i),edge(move(x,i),j)]:
                    synd[e]|=1<<f
                f+=1
    assert all(synd) and len(set(synd))==3*V
    dtotal=0
    for x in xs:
        for y in xs:
            p=path(x,y)
            dtotal+=len(p)
            endpoints=0
            for e in p:
                endpoints^=incidence[e]
                witness=synd[e]
                for a in p:
                    if a!=e:witness&=~synd[a]
                assert witness
            assert endpoints==(1<<idx[x])^(1<<idx[y])
    avg=F(dtotal,V*V)
    assert 4*avg==3*L
    print('L paths mean_length beta0_added_variance_over_h2',L,V*V,avg,4*avg)
for L in [4,6]:gauge(L)
def Ek(q):
    k=A.pi()*q/32
    t=1-k.cos()
    return k.sin(),t**2/(1+t*t).sqrt()
for m in [2,3]:
    E,c=Ek(m)
    if m==2:delta=A(0)
    else:
        r,s=Ek(1)
        delta=(r*r+s*s).sqrt()
    assert E>delta
    line=1-2*(c/(E-delta))**2-17*(c/(A('0.2')*E))**2
    assert line>A('.98')
    print('L=32 N=2 axial pi numerator, 2E, c, delta, strength lower',m,*(a.str(13) for a in [2*E,c,delta,line]))
print('L32 quarter-turn bare projected total upper',F(1,32**3))
print('L32 h=0.01 added variance',4*F(1,100)**2*24)
