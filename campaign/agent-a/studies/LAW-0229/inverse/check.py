"""Exact Arb intervals throughout decisions. Displayed values are rounded."""
from flint import arb as A, ctx
import z3 as z
ctx.prec=300
P,H,J=map(A,['.443923313481635','.0296930900839314','.00189014247736816'])
def F(s):return 3/((1+s)*(1+4*s))
def L(s):return (1+s)*(1+4*s)*(1+16*s)
def w(s):return (s+A(1)/4).sqrt()
def pulse(s):
    p=A.pi(); q=w(s)
    return 3*p**4*q.sin()/(q*(q*q-p**2)*(q*q-4*p**2))
def amp(s):return s.sqrt()/w(s)*pulse(s)
def mode(s,t):
    if t==1:return sum(c*(A((-1)**j)-w(s).cos())/(w(s)**2-(A.pi()*j)**2) for j,c in enumerate([A(3)/8,-A(1)/2,A(1)/8]))
    assert t==3
    return pulse(s)*(2*w(s)).sin()/w(s)
def mat(s,t):
    v=s*mode(s,t)
    if t==1:v+=(A(1)/4-A.pi()**2)/s-1
    return v
def fmt(*xs):return ' '.join('%.10g'%float(x) for x in xs)
S=(P-H)/(16*H-P)
W=P/F(S)
B=W*amp(S)
print('S W matter(1) matter(3) mixed(3) envelope',fmt(S,W,1+W*mat(S,1),W*mat(S,3),B*(2*w(S)).sin(),B))
def double(d,b):
    x=S-d; y=S+b*d
    return x,y,W*b*L(x)/((1+b)*L(S)),W*L(y)/((1+b)*L(S))
def tail(d,b):
    x,y,U,V=double(d,b)
    return U*amp(x)*(2*w(x)).sin()-V*amp(y)*(2*w(y)).sin()
def root(d):
    lo=A('.8'); hi=A('1.2')
    for _ in range(180):
        m=(lo+hi)/2
        v=tail(d,m)
        if v>0:hi=m
        elif v<0:lo=m
        else:raise ArithmeticError('unresolved')
    assert tail(d,lo)<0 and tail(d,hi)>0
    return lo.union(hi)
def rational():
    # L(s)F(s)=3(1+16s), L(s)F(4s)=3(1+s)
    b,s,d=z.Reals('b s d')
    x=s-d; y=s+b*d
    def check(label,expression):
        solver=z.Solver()
        solver.add(b>0,s>d,d>0,expression!=0)
        ans=solver.check()
        print(label,ans)
        assert ans==z.unsat
    for v in [1,16]:check('linear '+str(v),b*(1+v*x)+(1+v*y)-(1+b)*(1+v*s))
    def Q(a):return (1+a)*(1+4*a)
    def D(a):return 1+64*a
    check('J remainder', b*Q(x)*D(y)*D(s)+Q(y)*D(x)*D(s)-(1+b)*Q(s)*D(x)*D(y)-(1+b)*3780*b*d*d)
    # For two positive rank-one residues, determinant proportional to squared area
    a,c,e,f=z.Reals('a c e f')
    check('rank gap',(a*a+c*c)*(e*e+f*f)-(a*e+c*f)**2-(a*f-c*e)**2)
rational()
X=S+A('0 +/- .0121')
assert (2*w(X)).sin()>A('.8') and S>13 and W<115
assert B>0
for j in [2,4,6,8]:
    d=A(10)**(-j)
    b=root(d)
    x,y,U,V=double(d,b)
    assert min(U,V)>0 and U+V<120
    assert abs(tail(d,b))<A('1e-45')
    for u,q in [(1,P),(4,H)]:
        assert abs(U*F(u*x)+V*F(u*y)-q)<A('1e-45')
    jd=U*F(16*x)+V*F(16*y)
    j0=W*F(16*S)
    rem=3*W/L(S)*3780*b*d*d/((1+64*x)*(1+64*y)*(1+64*S))
    assert rem>0 and abs(jd-j0-rem)<A('1e-45')
    errs=[rem/j0,abs(jd/J-1)]
    for t in [1,3]:
        for fn,c in [(mat,int(t==1)),(mode,0)]:
            base=c+W*fn(S,t)
            errs.append(abs((c+U*fn(x,t)+V*fn(y,t))/base-1))
    assert all(q<A('.01') for q in errs)
    print('d b-1 U V mixed abs <1e-45',fmt(d,b-1,U,V))
    print('relative J-to-atom J-to-benchmark m1 g1 m3 g3',fmt(*errs))
    wa,wb=w(x),w(y)
    # Schedule solely from s0,d (nominal b=1), before retrieving fitted b.
    nominal=A.pi()/(w(S+d)-w(S-d))
    n=int(float((nominal*w(S)/(2*A.pi())+A(1)/2).floor()))
    u=2*A.pi()*n/w(S)
    def late(v):return (U*amp(x)*(wa*v).sin()-V*amp(y)*(wb*v).sin())/B
    assert late(u+A('0 +/- .05'))<A('-.9')
    assert late(u+A('.5'))>0
    assert abs(late(u))>A('.9')
    assert abs((w(S)*u).sin())<A('1e-45')
    print('t, ratio nominal, +.5, relative center timing tolerance',fmt(1+u,late(u),late(u+A('.5')),A('.05')/u))
    eta=A('.8')
    gap=eta*A('.9')*B/100
    N=8*A(40).log()/gap**2
    print('separate from zero, sufficient launches',int(float(N))+1)
    T=A(100)
    M=A(10)**6
    bias=A('.27')*d*(T+A('1.5'))
    tv=(eta*M*bias*bias/2).sqrt()
    print('equal-prior lower risk at 1e6 launches through t=100',fmt(max(A(0),(1-tv)/2)))
