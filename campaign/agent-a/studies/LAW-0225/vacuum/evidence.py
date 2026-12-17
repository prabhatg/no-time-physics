"""Conditional benchmark scores. The only numerical inputs are the frozen values."""
from flint import arb as R, ctx
import z3 as z
ctx.prec=512
def show(*items):
    print(*(t.str(10) if isinstance(t,R) else t for t in items))
V=R('.1230803430709','4e-14')
H=R('1.1776e-61')
N=V/H**4
s=1/N.sqrt()
y=R('2.85e-122')/s
def tail(x):return (x/R(2).sqrt()).erfc()/2
def normal(l,h):
    if h is None:return tail(l)
    return ((h/R(2).sqrt()).erf()-(l/R(2).sqrt()).erf())/2
# LAW-0223 grid enclosure holds on both independent Poisson increments too.
delta=R('1e-110')
for mean in [N,N/2]:
    step=1/mean.sqrt()
    assert (4*10**6+100)*step+20*(-R(49)**2/3).exp()<delta
    show('mean, grid step, interval error <',mean,step,delta)
def hull(x,b):return x+R(0,b.upper())
show('supplied scale, target in sigma',s,y)
show('raw third, central third, standardized third',N**3+3*N**2+N,N,s)
def prior(l,h,a,kind):
    L=l/a
    U=None if h is None else h/a
    if kind=='normal':return normal(L,U)
    assert L<1 and L>0
    return (R(1).min(U)-L if h is not None else 1-L)/(2 if kind=='signed' else 1)
for w in ['.10','.01','.50',None]:
    l=y*(1-R(w)) if w else y
    h=y*(1+R(w)) if w else None
    p=hull(normal(l,h),delta)
    show('Observation width',w if w else 'exceedance','Poisson probability',p)
    flags=set()
    for v in [1,3,10,100,'Planck']:
        a=R(v) if v!='Planck' else 1/s
        for kind in ['signed','positive','normal']:
            q=prior(l,h,a,kind)
            assert 0<q<1
            r=p/q
            assert r.rel_accuracy_bits()>31
            show('  scale, prior, Pr_const, BF_P/C',v,kind,q,r)
            if r>10:flags.add('P')
            elif r<R('.1'):flags.add('C')
            else:
                assert R('.1')<r<10
                flags.add('weak')
            if kind=='normal' and v==1:assert r.contains(1)
    assert 'weak' in flags
    print('  robust gate fails',sorted(flags))
# Distinguish the two models using the *same* world at earlier count N/2.
l=y*R('.9'); h=y*R('1.1')
p=normal(l,h)
# For the independent Gaussian increments, at today's t the earlier
# sign probability is Phi(-t). Integrate by monotone endpoint sums.
def nested(m):
    edges=[l+(h-l)*i/m for i in range(m+1)]
    a=b=R(0)
    for u,v in zip(edges,edges[1:]):
        mass=normal(u,v)
        assert mass>0
        a+=mass*tail(v)
        b+=mass*tail(u)
    lower=(a-2*delta)/(p+delta)
    upper=(b+2*delta)/(p-delta)
    assert tail(h)-R('1e-7')<lower<upper<tail(l)+R('1e-7')
    assert lower>R('.1')
    show('Earlier negative given band, cells, lower, upper',m,lower,upper)
    return lower,upper
a,b=nested(1024); c,d=nested(4096)
assert a<c<d<b and d-c<R('1.2e-5')
def unsat(name,*conds):
    S=z.SolverFor('QF_NRA')
    S.add(*conds)
    out=S.check()
    print(name,out)
    assert out==z.unsat
n,t,e,f,A,C,alpha,P,Q=z.Reals('n t e f A C alpha P Q')
unsat('Poisson third factorial identity',
      (n**3+3*n**2+n)-3*n*(n**2+n)+3*n**3-n**3!=n)
unsat('Bernoulli correction',z.Or(
    t*(1-t)**2+(1-t)*t**2!=t*(1-t),
    t*(1-t)**3-(1-t)*t**3!=t*(1-t)*(1-2*t)))
unsat('fluctuation laws',
      e==n-t*(1-t),f==n-t*(1-t)*(1-2*t),
      2*P*C**3==f,Q*C**2==e-2*P*C**2-alpha*A**2,
      z.Or(3*e!=3*alpha*A**2+3*Q*C**2+P*(2*C**2+4*C**2),
           3*f!=P*(-2*C**3+8*C**3),P*(-2*C+2*C)!=0))
# Normalize C and A by sqrt(N) before doing interval arithmetic.
T=R('.5','.5')
a=R('.72')+R(0,s.upper())
c=R(2)+R(0,s.upper())
e=1-T*(1-T)/N
f=1-T*(1-T)*(1-2*T)/N
P=f*s/(2*c**3)
assert 0<P<R('1e-120')
assert 1/s-s-c>0 # floor N - C > 0, even under the extreme rounding
assert l>R('.6') and l<a-s and a+s<h and h<R('.9') and c-s>1
for alpha in [R(0),R('.5')]:
    Q=(e-alpha*a*a-2*P*c*c)/(c*c)
    assert 0<Q and P+Q+alpha<1
    show('matched finite-third rival alpha, skew weight, symmetric outer, central, band',
        alpha,P,Q,1-P-Q-alpha,alpha/2)
# At the signed upper threshold the heavy J^-4 witnesses from LAW-0223
# give different exceedances, though both assign zero to the 10% band.
v=(2+(R(2).zeta()+R(3).zeta())/8)/2
for positive in [1,2]:
    prob=R(1,'1e-110')/v*(R(4).zeta()/8+R(positive)/3)/2
    show('divergent third, exceedance, band',prob,0)
r,x,zeta,beta=z.Reals('r x zeta beta')
unsat('silent discrete prior',r>=0,r<=1,x>=0,r*x+(1-r)*x!=x)
unsat('shared epoch covariance',n>0,beta>0,beta<n,zeta*n*beta==beta,zeta*n!=1)
print('conditional vacuum tests passed')
