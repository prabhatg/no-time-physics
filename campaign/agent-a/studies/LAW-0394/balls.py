"""Arb enclosure for the two fixed histories, DESI decimals treated as exact."""
from flint import ctx,arb as A,arb_mat,acb
ctx.prec=192
pi=A.pi()
o=A('.315');u0=(1-o).sqrt()
def F(u):
    return (8*(1+2*u).log()+(1-u).log())/3-(1+u).log()-2*u.log()
def distance(z,li):
    a=1/(1+z)
    if not li:
        h=1/(o/a**3+1-o).sqrt()
        r=acb.integral(lambda t,analytic: 1/(o*(1+t)**3+1-o).sqrt(analytic=analytic),0,z)
        assert r.imag.contains(0)
        return r.real,h
    target=F(u0)+(1+z).log()
    l=A('.125');r=A('.875')
    assert F(l)>target>F(r)
    for _ in range(115):
        u=(l+r)/2
        if F(u)>target:l=u
        else:
            assert F(u)<target
            r=u
    u=l.union(r)
    g=(a*(1-u*u)/o).sqrt()
    return g/u-1/u0,a*g
rows=[x.split() for x in open('desi_mean.txt') if not x.startswith('#')]
C=[[A(v) for v in line.split()] for line in open('desi_cov.txt')]
def vec(row,li):
    z,val,lab=row
    z=A(z)
    if li=='coast':return (1+z).log() if lab.startswith('DM') else 1/(1+z)
    r,h=distance(z,li)
    return r if lab.startswith('DM') else h if lab.startswith('DH') else (z*r*r*h).root(3)
def col(v):return arb_mat([[x] for x in v])
def out(name,*xs):
    assert all(v.rel_accuracy_bits()>65 for v in xs)
    print(name,*(v.str(14,radius=False) for v in xs))
out('Wtarget fraction positive_floor bonds_reduced bonds_conventional D',
    24*pi,1/(24*pi),24*pi/A(2).sqrt(),2*pi/A(3).log(),1/(4*A(3).log()),(2*pi).exp())
for d in (1,0):
    Q=arb_mat([v[d:] for v in C[d:]]).inv()
    y=col(A(t[1]) for t in rows[d:])
    def pair(a,b):return (a.transpose()*Q*b)[0,0]
    if d:
        v=col(vec(t,'coast') for t in rows[d:])
        Q=Q-Q*v*v.transpose()*Q*(1/pair(v,v))
    for li in (False,True):
        f=col(vec(t,li) for t in rows[d:])
        a=pair(f,f); k=pair(f,y)/a
        loss=pair(y-f*k,y-f*k)
        g=lambda b:((b-k)*(a/2).sqrt()).erf()
        Z=(-loss/2).exp()*(2*pi/a).sqrt()*(g(38)-g(22))/32
        if not li:ref=Z
        out(f'rank {13-2*d} Li {li} K chi2 Z rel',k,loss,Z,Z/ref)
        if li:assert ref>10*Z
