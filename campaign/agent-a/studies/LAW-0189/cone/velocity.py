"""Global stationary maxima via exact real polynomial root isolation."""
import sympy as s
import mpmath as m
b=s.symbols('b')
m.mp.dps=50
def mf(x):return m.mpf(str(s.N(x,55)))
def score(mass):
    A=1+2*mass**2/3
    assert A.is_Rational
    N=A**2*(-9*b*b+12*b-3)
    D=3*A*A-4*A*b**3+b**6
    P=s.Poly(s.diff(N,b)*D-s.diff(D,b)*N,b)
    roots=P.intervals(inf=s.Rational(1,3),sup=1,eps=s.Rational(1,10**42))
    assert len(roots)==1 and roots[0][1]==1
    l,r=roots[0][0]
    assert l>s.Rational(2,3)
    # b>2/3. Both numerator and denominator decrease on the isolating interval.
    low=N.subs(b,r)/D.subs(b,l);high=N.subs(b,l)/D.subs(b,r)
    scale=10**11
    lo=s.floor(s.sqrt(low)*scale);hi=s.ceiling(s.sqrt(high)*scale)
    assert hi-lo<=2 and (lo/scale)**2<=low<=high<=(hi/scale)**2
    v=m.sqrt(mf(low));z=mf(l)
    M=m.acosh(3*mf(A)-2)
    c=m.sqrt(M*mf(A)/m.sinh(M))
    p=m.acos(3*z-2)
    print('mass',mass,'velocity bracket',lo,hi,'/ 1e11','within 1pct',low>(s.Rational(99,100))**2)
    def fmt(y):return m.nstr(y,13)
    print(' b, k per component, rest energy, curvature c, front, linear loss/mass',
          *map(fmt,[z,p,M,c,v,(1-v)/mf(mass)]))
    if mass==s.Rational(1,10):
        print(' max pair energy',fmt(2*m.acosh(81*mf(A)-2)))
        assert hi<99*10**9
        for q in [s.Rational(1,1),s.Rational(2,1)]:
            nb=A**2*q*(-9*b*b+12*b-3)
            db=9*A**2-12*A*b**q+3*b**(2*q)
            rb=s.Poly(s.diff(nb,b)*db-s.diff(db,b)*nb,b).intervals(
                inf=s.Rational(1,3),sup=1,eps=s.Rational(1,10**35))
            assert len(rb)==1
            z=rb[0][0][0]
            print(' diagonal dimension',q,'max speed',fmt(m.sqrt(mf((nb/db).subs(b,z)))))
for t in [5,10,20,40,100,1000]:
    score(s.Rational(1,t))
y,u=s.symbols('y u',positive=True)
A=1+2*u**2/3
V=A**2*(-9*b*b+12*b-3)/(3*A**2-4*A*b**3+b**6)
print('thin-mass limit (1-v^2)/m',s.factor(s.limit((1-V.subs(b,1-u*y))/u,u,0)))
