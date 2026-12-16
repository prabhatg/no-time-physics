from flint import arb as A, acb as C, ctx
from math import comb,factorial
from fractions import Fraction as Q
from scipy.integrate import quad
import math
import z3
ctx.prec=192
g=A('.44392331348')
B0=8*A(2).log()/3
def show(*args): print(*(x.str(11) if isinstance(x,A) else x for x in args))
def mu(k,n,log=False):
    # integral y^(2k) ((1-y^2)/4)^n times optional log((1-y²)/4)
    def logterm(j): return -2*sum(Q(1,2*l+1) for l in range(j+1))
    return A(str(sum((-1)**l*comb(n,l)*Q(1,4**n*(2*(l+k)+1))*(logterm(l+k) if log else 1) for l in range(n+1))))
def zero(Q2):
    q=A(Q2)
    m=A.const_euler()+q.log()
    def J(k):
        return (mu(k,0)+q*((m-1)*mu(k,1)+mu(k,1,True))
                +sum((-1)**(n+1)*q**n*mu(k,n)/(factorial(n)*(n-1)) for n in range(2,26))+A(0,'1e-23'))
    U=-m-mu(0,0,True)+sum((-1)**(n+1)*q**n*mu(0,n)/(n*factorial(n)) for n in range(1,26))+A(0,'1e-23')
    return J(1),J(0)-2*J(1),J(1)-2*J(0)+1-q*U/2
def massive(t,q,i):
    def f(y,analytic):
        a=(1-y*y)/4
        x=t+q*a
        if not x.real>0:return C('nan')
        e=x.expint(1)
        j=(-x).exp()-x*e
        return [y*y*j,(1-2*y*y)*j,(y*y-2)*j+J(t)-q*e/2][i]
    ans=C.integral(f,0,1,abs_tol=1e-24,rel_tol=1e-24)
    assert ans.imag.contains(0) and ans.real.rad()<A('1e-17')
    return ans.real
def J(t):return (-t).exp()+t*(-t).ei()
def fields(t):
    b=[1,1,-2]
    if not t:j=A(1); low=zero('0.25'); high=zero(1)
    else:
        j=J(t)
        low=[massive(t,A(1)/4,i) for i in range(3)]
        high=[massive(t,A(1),i) for i in range(3)]
    return [(f*j/3,h-4*l+f*j,h) for f,l,h in zip(b,low,high)]
def add(*xs):return tuple(sum(w*v[i] for w,v in xs) for i in range(3))
def report(tag,F,s):
    b,n,h=F
    k=(n-b*g)/(g*s[0]-s[1])
    assert k>0
    j=round(float(k))
    b1,n1,h1=add((1,F),(j,s))
    p=n1/b1
    assert b1>0 and abs(p-g)<g/100 or b1>0 and abs(p-g)>g/100
    show(tag,b,n,n/b,k,j,p,h1/b1,'passes p,B,A(1)',abs(p-g)<g/100,abs(b1-B0)<B0/100,h1>0)
    return j
s,d,v=fields(0)
show('B*, p*, N*',B0,g,B0*g)
for tag,c in zip(['scalar','Dirac','Maxwell+ghost'],[s,d,v]):
    show(tag,'B,N,A1',*c)
assert abs(s[1]-A('.04448418495'))<A('1e-10') and abs(d[1]-A('.13011775076'))<A('1e-10') and abs(v[1]-A('.24067800562'))<A('1e-10')
for a,b,c in [(5,1,1),(4,7,1)]:
    B,N,H=add((a,s),(b,d),(c,v))
    show('trial S D V B p A1/B',a,b,c,B,N/B,H/B)
    assert abs(N/B-g)<g/100
show('content B N p continuous-extra-complex-weight rounded-complex-count p-new A1/B-new gates')
for Weyl in (45,48):
    f=add((2,s),(A(Weyl)/2,d),(12,v))
    report('Weyl'+str(Weyl),f,s)
    # R shift of two complex scalars, with scalar mass zero
    xi=(f[0]-f[1]/g)/4
    show('fit without extra species, xi A1/B',xi,(f[2]-4*xi)/(f[0]-4*xi))
# vector sector inequality
x=A(3)
y=(-x/4).exp(); z=(-x).exp()
assert x*(y-z)>3-4*y+z
lower=9*v[1]-A(15)/12
upper=B0*g*A('1.01')**2
show('joint obstruction, uh-g at 3, lower upper',x*(y-z)-(3-4*y+z),lower,upper)
assert lower>A('.916')>A('.838')>upper
M,N,P,B=z3.Reals('M N P B')
def reject(tag,*args):
    test=z3.SolverFor("QF_NRA"); test.add(*args)
    ans=test.check()
    assert ans==z3.unsat
    print(tag,ans)
reject('vector bound vs joint target',M>=0,N>=9*z3.RealVal('.24067')-z3.Q(15,12)+M,
       N==B*P,B>0,P>0,B<=z3.RealVal('1.849')*z3.RealVal('1.01'),P<=z3.RealVal('.444')*z3.RealVal('1.01'))
reject('scalar Dirac convex ceiling',B>0,N<=z3.RealVal('.391')*B,P*B==N,P>=z3.RealVal('.439'))
def pressure(t):
    # Ideal, uncut thermal pressure for complex bosons divided by Maxwell pressure
    if t==0:return 1.
    b=8*math.sqrt(float(t))
    f=lambda u:-u*u*math.log1p(-math.exp(-math.hypot(u,b)))
    val,err=quad(f,0,math.inf,epsabs=1e-12,epsrel=1e-12)
    val2=quad(f,0,60,epsabs=1e-12,epsrel=1e-12)[0]
    assert err<1e-10 and abs(val-val2)<1e-10
    return val*45/math.pi**4
heavy=fields(A(1))[0]
for label in ['.000001','.001','.01','.1','1']:
    t=A(label)
    st,dt,vt=fields(t)
    f=add((9,v),(3,vt),(2,st),(21,dt),(A(3)/2,d))
    alpha=8*(-(-t).ei())/(3*A.pi())
    show('mass², induced inverse charge from fermions',label,alpha)
    for x,w in [(0,s),(t,st),(A(1),heavy)]:
        j=report('neutral-mass²='+str(float(x)),f,w)
        print('ideal pressure ratio at T=1/8 for rounded count',format(j*pressure(x),'.9g'))
for k in (Q(0),Q(1,100),Q(1)):
    # width d=1/2. Change in V induced by H tracking visible F at entrance.
    # dP=1/20, d²=1/4, dF=2/(1+k), dH=2k/(1+k)
    dh=2*k/(1+k)
    dv=Q(1,20)-dh/48
    ratio=Q(1,20)/dv
    print('tracking k, short, finite, K ratio',k,1+k,ratio)
    assert ratio==6*(1+k)/(6+k)
