"""Arb certification of design margins and Bayes factors in a three-port Gaussian instrument."""
from flint import arb as A, ctx
import z3 as z
ctx.prec=256
def fmt(*xs):return ' '.join('%.10g'%float(x) for x in xs)
def normal(x):return ((x/A(2).sqrt()).erf()+1)/2
def ceil(q):
    m=int(float(q))+1
    assert m-1<q<m
    return m
def bf(x,se):
    # Uniform contrast in [0,1], exact normal convolution, over q=0
    return A(2*A.pi()).sqrt()*se*((x/se)**2/2).exp()*(normal((1-x)/se)-normal(-x/se))
alpha=normal(A(-3))
print('one tail at 3 sigma',fmt(alpha))
for cs in ['.5','0','-.25']:
    c=A(cs)
    var=A('1.5')*(1-c)
    varS=(1+c)/2
    cond=1-c*c/varS
    assert cond>0
    # full covariance maximum eigenvalue and 3D chi-square radius for confidence ellipsoid
    eigen=max(1-c,1+2*c)
    radius=A(4)
    def tail(r):return 2*normal(-r)+(2/A.pi()).sqrt()*r*(-r*r/2).exp()
    assert tail(radius)<alpha
    for C in [A('.99'),A('.999')]:
        rho=C.sqrt()
        q=1-rho
        median=ceil(9*var/q**2)
        both=ceil(36*var/q**2)
        known=ceil(9*cond/q**2)
        print('c C varD varMgivenRG median both known',fmt(c,C,var,cond),median,both,known)
        print('probability reject at median, both',fmt(*(normal(q*(n/var).sqrt()-3) for n in [median,both])))
        # Normal sign z>=3 is already exact. Use a generic two-tail sub-Gaussian bound as well.
        safe=ceil(8*var*(2/alpha).log()/q**2)
        robust=ceil(8*eigen*(radius/q)**2)
        print('normal-free n (subGaussian), unequal arms normal sufficient n',safe,robust)
        print('BF10 at design alternative median, both, null at median',fmt(bf(q,(var/median).sqrt()),bf(q,(var/both).sqrt()),bf(A(0),(var/median).sqrt())))
        # q_abs = m(1-rho), profile m from S
        print('efficient I_C, apparent deficit from cross gain .999',fmt(1/(4*C*(var-2*q*(varS-c)+q*q*varS)),1-A('.999')**2))
        drift=A('.001')
        print('persistent drift max z and n50',fmt(q/drift),ceil(9*var/(q*q-9*drift**2)) if q>3*drift else 'impossible')
        if c>A(".49"):print("exceeds review rough count?",median>(540000 if C<A(".995") else 54000000))
        assert normal(q*(A(median)/var).sqrt()-3)>A('.5')
        assert normal(q*(A(both)/var).sqrt()-3)>1-alpha
print('normal concentration radius 4, chi3 upper probability',fmt(tail(A(4))))
# exact projection identity and a gain countermodel
r,g,m,c,b,a=z.Reals('r g m c b a')
def test(label,p,ans=z.unsat):
    sol=z.Solver()
    sol.add(*p)
    status=sol.check()
    assert status==ans
    print(label,status)
test('equal signal optimal split', [c<1, a*a+(1-a)**2+1+2*c*(a*(1-a)-1)<3*(1-c)/2])
test('unequal gains bias',[r>0,g>0,(r*r+g*g)/2-r*g!=(r-g)**2/2])
test('free mixed calibration',[a>0,a<1,a*a==z.RealVal('0.999'),b==a,b*1==a],z.sat)
test('constrained mixed calibration',[a>0,a<1,r>0,g>0,r*g*a==r*g])
