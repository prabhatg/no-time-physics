from flint import arb as A,acb as C,ctx,dirichlet_char
import z3
ctx.prec=140
pi=A.pi()
chi=dirichlet_char(4,3)
V=pi/24
def show(*xs):
    print(*[x.str(12) if isinstance(x,A) else x for x in xs])
def j(s):
    return pi**2/(4*s*(s+2)**2*(s+3)**2)
def beta(s):return s.dirichlet_l(chi)
def f(s):return j(s)*s.zeta()*beta(s+1)/((s+3).zeta()*beta(s+2))
# rectangular contour excluding denominator zeros, with finite Arb continuation.
Y=12
Q=8
def grid(a,b,n):
    for k in range(n):
        yield a+(b-a)*A(2*k+1,1)/(2*n)
def test():
    best=A(1)
    n=0
    # Bound derivative by summation by parts outside the initial block.
    sig=A(7)/8
    M=64
    bp=sum(A(k).log()/A(k)**sig for k in range(1,M,2))+(1+13*(A(M).log()+1/sig))/(sig*A(M)**sig)
    show('beta derivative bound',bp)
    assert bp<12
    for x in grid(A(1)-A(1)/Q,A(1),16):
        for y in grid(A(0),A(Y),128*Y):
            c=beta(C(x.mid(),y.mid())).abs_lower()-bp*(x.rad()+y.rad())
            n+=1
            assert c>A('.05'),(x,y,c)
            if c<best:best=c
    show('beta zero exclusion cells, smallest modulus lower bound',n,best)
    low=A(0)
    for y in grid(A(0),A(Y),256*Y):
        v=f(C(-1-A(1)/Q,y)).abs_upper()
        assert v.is_finite(),y
        low+=v/256
    hor=A(0)
    for x in grid(A(0),A(1)/Q,128):
        v=f(C(-1-x,Y)).abs_upper()
        assert v.is_finite(),x
        hor+=v/(128*Q)
    # |W(s)|²/Z ≤1 on b>=1. For (0,2] use 2^(2−a)/(2−a)≤2 for a in [0,1/8]
    T=A(10)**60
    tail=(1/(2*A(Y)**2)+2/pi/(3*A(Y)**3))/8
    fac=2/(pi*V)
    show('vertical, horizontal, tail, sum F error',fac*low/(T**2/2)**(A(1)/Q),fac*hor,fac*tail,fac*(low/(T**2/2)**(A(1)/Q)+hor+tail))
    k=1/(65*A(2).log())
    assert (A(3)/2+k/8)**2<A(19)/4 and A(2).log()>A(8)/15
    assert (5+k/2)**2 < A(19)/4*7
    hor*=7/A(Y)**2
    tail=7*(1/(4*A(Y)**4)+2/pi/(5*A(Y)**5))/8
    err=fac*(low/(T**2/2)**(A(1)/Q)+hor+tail)
    show('sharper vertical, horizontal, tail, sum F error',fac*low/(T**2/2)**(A(1)/Q),fac*hor,fac*tail,err)
    assert err<A('.0001')
    cap=6/pi**2*(A(4).log()+1)/6
    show('all-T absolute F error',cap)
    assert cap<A('.242')

def controls():
    from fractions import Fraction as R
    # Reconstruct D by elementary congruence and recover P recursively.
    P={}
    for m in range(1,65):
        k=2*m
        q=[0]*k
        for a in range(k):
            for b in range(k):q[(a*a+b*b)%k]+=1
        nr=sum(q[(a*a-b*b)%k] for a in range(k) for b in range(k))
        P[m]=R(nr,k**3)-sum(P[m//d]/d**3 for d in range(2,m+1) if m%d==0)
    def chi4(n):return [0,1,0,-1][n%4]
    # Multiply the proposed Euler quotient by both denominator series.
    for m in P:
        lhs=sum(P[m//a//b]*R(chi4(b),a**3*b**2)
                for a in range(1,m+1) if m%a==0
                for b in range(1,m//a+1) if m//a%b==0)
        rhs=sum(R(chi4(d),d) for d in range(1,m+1) if m%d==0)
        assert lhs==rhs
    show('direct congruence vs Dirichlet quotient',len(P),'P3 and P5',P[3],P[5])
    G=A.const_catalan()
    C0=3/(2*pi*G)
    lam=16*G/(pi**3*A(4).zeta())
    assert j(A(1)).overlaps(V**2)
    for t in (A('0.25'),A(1),A(3),A(12),A(50)):
        assert abs(f(C(-1,t))).overlaps(t/(8*(1+t*t)*(4+t*t)*(pi*t/2).tanh()))
    assert abs(f(C(-1))).overlaps(1/(16*pi))
    raw=C0*A(196)/135*A(2).zeta()/A(3).zeta()
    for T in (A('0.5'),1/A(2).sqrt()):
        F=1+raw*pi*T**2/12-lam*A(15)/4*V*T**4
        assert 1<F<A('1.242')
        show('small hard diamond T, F',T,F)
    N=A('5.2e243')
    goal=A('2.85e-122')
    for Z,bulk in [(A(15)/4,0),(A(4),0),(A(19)/4,0),(A(15)/4,1),(A(19)/4,1)]:
        T=(N/((lam*Z+bulk)*V)).sqrt().sqrt()
        assert T>A('1e60')
        show('Z, added Poisson rate, T',Z,bulk,T)
    m=A(2)/13+A(1)/5
    b=A(2)/7+A(1)/9
    cv=m*(2+A(1)/13)/b**2-1
    assert A('3.66698')<cv<A('3.66699')
    mixF=1+cv*N+A(0,'.242')
    show('global mixture CV², F, sqrt(F/N), F/sqrt(N)',cv,mixF,(mixF/N).sqrt(),mixF/N.sqrt())
    assert (mixF/N).sqrt()>goal and mixF/N.sqrt()>goal
    need=goal*N.sqrt()
    show('target alpha, target F if rms',need,need**2)
    assert need>2
    for label,e in [('Poisson','0'),('large','.0001'),('any size','.242')]:
        F=A(1,e)
        show(label,'rms, direct',F.sqrt()/N.sqrt(),F/N.sqrt())
        assert F.sqrt()/N.sqrt()<goal and F/N.sqrt()<goal

def solver():
    s=z3.SolverFor('QF_NRA')
    F,H,u,r,a=z3.Reals('F H u r a')
    # Uniform thinning and superposition with independent Poisson.
    s.add(F>=z3.RealVal('.758'),F<=z3.RealVal('1.242'),0<=u,u<=1,0<=r,r<=1,
          H==1+u*r*(F-1),a>=2,z3.Or(a==H,a*a==H))
    assert s.check()==z3.unsat
    show('Z3 all uniform thinning and Poisson fractions, alpha>=2 UNSAT')
controls()
solver()
test()
