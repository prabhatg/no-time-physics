from flint import arb as A,ctx
import z3 as z
ctx.prec=192
pi=A.pi()
B=8*A(2).log()/3
eps4=8*pi/3
print('B,Planck^2,epsilon^4',*(i.str(12) for i in (B,B/(2*pi),eps4)))
def val(x):
    return 3*(pi*x).sqrt()*(1-1/(2*x))*x.sqrt().erf()+3*((-x).exp()-A.const_euler()-x.log()+(-x).ei())
for s in (2,4):
    # Choose E_Palm[r^4] = 1 and e/a = s. The p band is normalized.
    a4=2/A(s**4+1)
    e4=a4*s**4
    c=4/(e4-a4)
    L=A(s).log()
    u=c*L;v=L/c
    assert (u*v-L**2).contains(0) and (c*(e4**2-a4**2)/8-1).contains(0)
    print('band ratio, a4,e4,c,count factor,row factor,product',s,*(i.str(12) for i in (a4,e4,c,u,v,u*v)))
for s in (2,4,16,256):
    # Conditional identification with clipped LAW-0214, not a normalized sharp band.
    delta=A(1)/s**4
    count=(-(-delta).ei()+(-A(1)).ei())/eps4
    clipped=((1-(-delta).exp())/delta-(-delta).ei())/eps4
    leading=4*A(s).log()/eps4
    assert count<leading<clipped
    assert leading-count<1/eps4 and clipped-leading<2/eps4
    print('exp ratio,band cost,common leading,clipped cost',s,*(i.str(12) for i in (count,leading,clipped)))
for s in (2,4,16,256):
    x=A(s**4)
    lead=3*(pi*x).sqrt()
    m=val(x)
    b=-3*x.log()
    print('diamond ratio,mean,area,log,residual',s,*(i.str(12) for i in (m,lead,b,m-lead-b)))
    assert -3<m-lead-b<-1
    assert val(16*x)>m
# Rational fourth-power constraints, fixed unit Palm fourth moment
def constraints(a,e,c):
    return z.And(a>0,e>a,c>0,c*(e-a)==4,c*(e*e-a*a)==8)
a,e,c,d,f,g=z.Reals('a e c d f g')
S=z.SolverFor('QF_NRA')
S.add(constraints(a,e,c), constraints(d,f,g), e==16*a, f==256*d)
assert S.check()==z.sat
print('two cubic bands with same normalization and fourth moment',S.check())
w=S.model()
print('a4,e4,c for both',*(w[t] for t in [a,e,c,d,f,g]))
T=z.SolverFor('QF_NRA')
T.add(constraints(a,e,c),constraints(d,f,g),e==16*a,f==256*d,e==f)
assert T.check()==z.unsat
print('same upper endpoint under these controls',T.check())
