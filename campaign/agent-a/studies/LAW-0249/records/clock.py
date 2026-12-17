"""Exact sign-chain closure, interval uncertainty, and nuisance witnesses."""
from flint import arb as A,ctx
from fractions import Fraction as R
import z3 as z
ctx.prec=192
def show(name,*nums): print(name,*(x.str(12) if isinstance(x,A) else x for x in nums))
def test(label,*conds,verdict='unsat'):
    s=z.Solver()
    s.set(timeout=5000)
    s.add(*conds)
    ans=str(s.check())
    print(label,ans)
    assert ans==verdict
u,v,x,y,g,k,vv,w,d,dd,p,q,D,L=z.Reals('u v x y g k r w d dd p q D L')
test('ordered moments',u>=v,x>=y,u+v==x+y,u*u+v*v==x*x+y*y,z.Or(u!=x,v!=y))
test('single thinning shadow',d==z.Q(4,5),dd==1,2*u==d,4*v==d,5*u==2*dd,5*v==dd,verdict='sat')
test('two thinnings inverse',d>0,dd>0,u*d==1+g,v*d==1+2*g,u*dd==1+k,v*dd==1+2*k,z.Or(g!=k,d!=dd))
test('extra decay hides relaxation',g==1,k==1,x==z.Q(1,2),y==z.Q(1,2),x+y==g,x+y+2*k==g+2*k,k*g!=k*x,verdict='sat')
test('cell scale degeneracy',D==1,L==1,k*L*L==D,k*(2*L)**2==4*D,verdict='sat')
test('shared D fixes cell scale',L>0,vv>0,k>0,k*L*L==D,k*vv*vv==D,L!=vv)
test('time rescaling',g==1,k==2,p==2,q==4,g*q==k*p,g!=k,verdict='sat')
# Independent transfer by 4-state generator resolvent in rationals.
from sympy import Matrix, eye, Rational
states=[(i,j) for i in (-1,1) for j in (-1,1)]
def rational(kappa,nu):
    Q=Matrix.zeros(4)
    for t,(a,b) in enumerate(states):
        for dst,r in [((-a,b),R(1,2)),((a,-b),R(1,2)),((b,a),kappa)]:
            Q[t,states.index(dst)]+=r
            Q[t,t]-=r
    assert Q==Q.T
    f=Matrix([a for a,b in states])
    P=nu*(nu*eye(4)-Q).inv()
    for n in [0,1,2,5,11]:
        actual=(f.T*P**n*f)[0]/4
        ans=((nu/(nu+1))**n+(nu/(nu+1+2*kappa))**n)/2
        assert Rational(ans)==actual
for kappa in map(R,[0,1,2]):
    for nu in (R(1),R(1,2)):rational(kappa,nu)
print('30 generator comparisons exact')
amp=(A(4)/5*A(9)/10)**2
def data(eta,kappa):
    return [[amp*((eta/(1+t))**j+(eta/(1+t*(1+2*kappa)))**j)/2 for j in (0,1,2)] for t in (1,2)]
def estimate(mom,eps):
    def decode(row):
        c0,c1,c2=[x+A(0,eps) for x in row]
        h=c1/c0
        r=(c2/c0-h*h).sqrt()
        return 1/(h+r),1/(h-r)
    a,b=decode(mom[0])
    c,e=decode(mom[1])
    return 1/(2*a-c),(c-a)/(2*a-c),((e-b)/(c-a)-1)/2
for eta in (A(1),A(4)/5):
    mom=data(eta,1)
    show('sign retention',eta)
    for row in mom:show('C0 C1 C2',*row)
    for den in (10000,20000,50000,100000,200000,500000):
        eps=A(1)/den
        dde,aa,ratio=estimate(mom,eps)
        if ratio>A('.90') and ratio<A('1.10') and aa>A('.9') and aa<A('1.1'):
            break
    assert ratio>A('.90') and ratio<A('1.10') and aa>A('.9') and aa<A('1.1')
    # Null decision uses the determinant on first thinning. Combined two-sided test on 6 means.
    for label,kappa in [('null',0),('signal',1)]:
        x,y,z0=[v+A(0,eps) for v in data(eta,kappa)[0]]
        det=x*z0-y*y
        show(label+' determinant',det)
        assert (det<A('.001') if not kappa else det>A('.001'))
    n=(2*A(1200).log()/eps**2).ceil()
    assert n.is_exact() and 12*(-n*eps**2/2).exp()<A('.01')
    show('allowed mean error',eps)
    show('d gamma/nu kappa/gamma',dde,aa,ratio)
    print('trials per mean, total, expected raw reference flips',int(n.unique_fmpz()),int((6*n).unique_fmpz()),int((18*n).unique_fmpz()))
# Conditional calibration for benchmark symmetric-phase diffusion.
T=A(200)
gamma=A(79)/8*18*(A(1)/30)**5*T
show('gamma GeV, 1/gamma s, length for D=1/T in fm',gamma,A('6.582119569e-25')/gamma,(1/(T*gamma)).sqrt()*A('.1973269804'))
show('symmetric-rate bracket at fixed alpha, seconds',A('6.582119569e-25')/gamma*18/21,A('6.582119569e-25')/gamma*18/15)
# Exploratory marked-channel extension
bias=A('.1')
asym=(bias/2).tanh()
factor=(bias/2).cosh()
shift=A('.8')*A('.9')*asym
budget=(8*A(100).log()/shift**2).ceil()
assert budget.is_exact() and (-budget*shift**2/8).exp()<A('.01')
show('balanced rate multiplier, entropy per flip, noisy mark mean',factor,bias*asym,shift)
print('raw decisions sufficient for 1% one-sided errors',int(budget.unique_fmpz()))
for alpha in (A('.0335'),A('.0338')):
    rate=A(79)/8*18*alpha**5*T
    show('alpha, rate GeV, seconds',alpha,rate,A('6.582119569e-25')/rate)
