"""Six chord calibration, deterministic bounds and counterexamples."""
from flint import arb as A, arb_poly as P, ctx
import mpmath as mp
import z3 as Z
ctx.prec=420
mp.mp.dps=40
X=P([0,1])
def I(f):
    return f.integral()(A(1))
def inv(D,m):
    a=(1+D*X if m==0 else 1+(D*X)**2*A('0.5'))
    end=a(A(1))/(1+m*D)
    def power(k):
        h=a**k
        if m==0:
            return h,A(0)
        # Binomial expansion about endpoint x=1.
        w=(1-X)*D*(1/(1+D)); term=P([1]); acc=term
        for j in range(1,91):
            term=term*w*A(k+j-1)*(A(1)/j)
            acc=acc+term
        # Bound uniform remainder by the value at x=0.
        assert D/(1+D)*A(94)/91 < A('.45')
        err=4*term(A(0))/(1-A('.45'))
        assert err<A('1e-24')
        return h*acc*(1/(1+D)**k),err
    h,e=power(4)
    f,em=power(2)
    W=I(6*X*(1-X)*h)+A(0,e.upper())
    p=I(12*(1-X)*h*(X*(X*h).integral()-(X*X*h).integral()))
    c=(p+A(0,(10*e).upper()))/W**2
    mass=(I(f)+A(0,em.upper()))/end
    ratio=end/W.sqrt()
    assert all(v.rad()<A('1e-20') for v in [ratio,mass,c])
    return c,ratio,mass
def show(v):
    return '%.10g'%float(v)
rows=[]
for m in (0,1):
    for j in range(1,4):
        c,ratio,mass=inv(A(j)/4,m)
        rows.append((c,ratio,mass))
        # Independent direct quadrature and physical field evaluation.
        D=mp.mpf(j)/4
        a=lambda x:1+D*x if not m else (1+(D*x)**2/2)/(1+D*x)
        W=mp.quad(lambda x:6*x*(1-x)*a(x)**4,[0,1])
        M=mp.quad(lambda x:a(x)**2,[0,1])
        assert abs(A(str(a(1)/mp.sqrt(W)))-ratio)<A('1e-20')
        print('profile j c A neutral',m,j,*map(show,[c,ratio,mass]))
        for k in [0,1,4,8]:
            r=mp.mpf(k)/8
            b=mp.sqrt(12*M*r)/D
            T=lambda n:(M+(n*b*D)**2/12)/a(1)
            p=T(1)**2/(T(0)**2+T(1)**2)
            probability=A(str(p))
            inferred=(probability/(1-probability)).sqrt()-1
            single=mass*(1+inferred)
            double=mass*(1+4*inferred)
            assert abs(single/A(str(T(1)))-1)<A('1e-20')
            assert abs(double/A(str(T(2)))-1)<A('1e-20')
            print('R q-channel P single doubled',*map(show,[r,p,single,double]))
eps=A(1)/2000
gap=min(abs(l[0]-r[0]) for i,l in enumerate(rows) for r in rows[:i])
assert gap>A('.0006')
mgap=(1-eps)*gap-eps*A('.3')
print('minimum gap and mixed separation',show(gap), show(mgap))
for n in (6,8,10,12,14,16):
    N=10**n
    u=(A(5)/N).sqrt()
    assert 24*(6*A(-10).exp()+2*A(-N//4).exp())<A('.05')
    for name,g,e in [('labels',gap,u),('one tally',mgap,u/eps)]:
        a=2*u<g
        b=25*e<A('.01')
        print('log10 N protocol shape_certified T2_error_if_shape_known joint_certified',
              n,name,a,show(25*e),a and b)
        assert (a and b)==(n>=(8 if name=='labels' else 16))
# The information is local to each known chord. R=0 and 1 are boundaries.
for r in [A(1)/8,A(1)/2]:
    y=1+r
    p=y*y/(1+y*y)
    info=4/(1+y*y)**2
    for c,_,_ in rows:
        m=(1-eps)*c+eps*p
        im=(2*eps*y/(1+y*y)**2)**2/(m*(1-m))
        print('R c I_label I_mixed',*map(show,[r,c,info,im]))
# Formal algebra checks. Chart factor f' > 0, scale ratio s > 0.
r,s,u,v,w,c,p,q,t=Z.Reals('r s u v w c p q t')
def test(name,asm,state):
    z=Z.SolverFor('QF_NRA')
    z.add(*asm)
    result=z.check()
    print(name,result)
    assert result==state
    if state==Z.sat:
        print(z.model())
test('charge monotonicity',[r>=0,s>=0,r<s,p*(1+(1+r)**2)==(1+r)**2,p*(1+(1+s)**2)==(1+s)**2],Z.unsat)
test('gain confounder',[r==0,s==1,q==4,(1+s)**2==q*(1+r)**2],Z.sat)
test('projective endpoint product',[s>0,u*s==1,v==s,u*v!=1],Z.unsat)
test('absolute magnitude confounder',[s==2,u==1,v==2,q==4,s*u==v,v*v==q*u*u],Z.sat)
test('derivative cap',[p>=Z.RealVal('0.5'),p<=Z.RealVal('0.8'),q>=0,q*q*(1-p)==p,
                         2*q>25*p*(1-p)],Z.unsat)
