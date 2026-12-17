from bound import A,ctx,B,Z,target,families
from guard import no
from fractions import Fraction as F
from z3 import Reals
b,f,r=Reals('b f r')
no('positive common-cut inequality reversal',b>=0,r>=0,f>=r,2*b*r>2*b*f)
assert 4*F(3,2)/6==1
ctx.prec=230
Y=A(1)/16
def evaluate(fam,m):
    v=w=g=A(0)
    for n,q,l in fam:
        x=(m*l)**2
        a=x/Y
        r=A(q*q)/9
        v+=n*r*A.pi().sqrt()*a.hypgeom_u(A('1.5'),1)
        w+=n*Y*A.pi().sqrt()*a.hypgeom_u(A('0.5'),0)
        g+=2*n*r*(1-16*x).sqrt()*((x-Y)/Y).exp()
    return v,w,g*A.pi()/Z
def test(name):
    fam=families[name]
    lo,hi=A('1e-20'),A('.01')
    assert evaluate(fam,lo)[0]>target>evaluate(fam,hi)[0]
    for _ in range(108):
        m=(lo+hi)/2
        v=evaluate(fam,m)[0]
        if v>target:lo=m
        else:assert v<target;hi=m
    m=lo.union(hi)
    v,w,g=evaluate(fam,m)
    assert v.overlaps(target) and m.rad()/m<A('1e-18')
    assert w<B and g>A('.01')
    print(name,'mass,z,stress,entropy,width_over_light_mass',*[x.str(13) for x in (m,v,w,w/(8*A.pi()),g)])
for name in ['eight','one']:test(name)
