"""Independent equilibrium and ensemble controls at fixed bath temperatures."""
import math, os, sys
from scipy.optimize import brentq
from flint import arb as A, ctx
import z3 as z
sys.path.insert(0,os.path.abspath('../eos'))
os.chdir('../eos')
from eos import bath
tr,_,rho,_=bath()
os.chdir('../pressure')
epsilon=math.sqrt(.938272/2.435e18/6)
def y(t):
    return epsilon*float(tr(rho(t))) if t else 0.
Y=y(6)
def g(t):
    return 1/(1+(t/.155)**8)
d=.005
def shape(x,u):
    return math.sin(x)/math.sqrt(1-u*math.sin(x/2)**2)
def ratio(t,m):
    return (Y+y(t))/((m/1000)**4*g(t))
def u(z):
    return 4*z/(1+z)**2
U=u(.472)
def level(x,h):
    return shape(x,h)/math.cos(x)
def key(t,m=75.5,h=U):
    r=ratio(t,m)
    return brentq(lambda x:level(x,h)-r,0,math.pi/2)/d
def first(t):
    return 1000*((Y+y(t))/g(t)/level(d,U))**.25
def ext(x):
    return (7*math.sin(7*x)+8*math.sin(8*x))/2
def K(x):
    return 1-(math.cos(7*x)+math.cos(8*x))/2
roots=[brentq(ext,j*math.pi/8,(j+1)*math.pi/8) for j in range(1,8)]
assert len(set(roots))==7
maxK=max(K(j) for j in roots)
print('Y and reference ratio %.13g %.13g'%(Y,ratio(0,75.5)))
print('MeV switch %.10f visible trace fractional increase %.10f'%(first(0),level(d,U)/ratio(0,75.5)-1))
for k in [1,*sorted(K(j) for j in roots if K(j)>1)]:
    t=brentq(lambda t:ratio(t,75.5)-level(d*k,U),0,.25)
    print('critical K Tprime Tprime/T rhoPrime/rho %.10g %.10g %.10g %.10g'%(k,t,t/6,rho(t)/rho(6)))
print('Tprime Kcos Kchiral cosTheta chiralTorque massGeV hRatio energyRatio')
for t in [0,.05,.08,.09,.10,.12,.15,.155,.2,.3,.5,1,6]:
    a=g(6)*.0755**4
    b=g(t)*.0755**4
    x=brentq(lambda x:(a+b)*shape(x,U)-(Y+y(t))*math.cos(x),0,math.pi/2)
    m=math.sqrt(a*d*56.5*shape(x,U))/1180484.28888
    e=rho(t)/rho(6) if t else 0.
    H=math.sqrt(rho(6)*(1+e)/3)/2.435e18
    print(*['%.10g'%j for j in (t,key(t,h=0),key(t),math.cos(x),shape(x,U),m,m/H,e)])
a,b,c,p,q,r=z.Reals('a b c p q r')
def check(tag,expected,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==expected
    print(tag,expected)
    if expected==z.sat: print(s.model())
check('positive_cost',z.unsat,a>0,b>0,c>=0,p>0,q>0,a*p+b*q+c<=0)
check('ensemble_flip',z.sat,a<0,c>0,c*a+p*p>0)
check('no_ensemble_flip',z.unsat,a<0,c>0,p==0,c*a+p*p>=0)
check('conformal_term',z.unsat,a>0,b>=0,c>=0,p>0,p*(4*a+b)*c<0)
check('invisible_heat',z.sat,a>0,b>a,c>0,c<a,b>2*c)
check('extremum_hessian',z.unsat,a>0,b>0,p!=0,(a+b)*a*p*p-(a*p)**2<=0)
check('critical_hessian',z.sat,a>0,b>0,p==0,(a+b)*a*p*p-(a*p)**2==0)
def poly(x):
    p,q,dp,dq=A(1),x,A(0),A(1)
    for _ in range(7):
        p,q,dp,dq=q,2*x*q-p,dq,2*q+2*x*dq-dp
    return 1-(p+q)/2,-(dp+dq)/2
# Degree-7 derivative, seven disjoint sign brackets.
for ctx.prec in (160,256):
    knots=[A(0)]
    last=A(1)
    for j in roots:
        x=A('%.14f'%math.cos(j))
        dx=A('1e-10')
        assert x+dx<last and poly(x-dx)[1]*poly(x+dx)[1]<0
        last=x-dx
        knots.append(poly(x+A('0','1e-10'))[0])
    assert last>-1
    knots.append(A(1))
    print(ctx.prec,'knots',*(x.str(10) for x in knots))
    # Conditional input. Cover both chiral and cosine, u from 0 to 1.
    R=A('.004974809236','.000000000002')
    assert R.contains(A(str(ratio(0,75.5))))
    def L(k):
        X=k*A('.005')
        return X.tan()/(1-A('.5','.5')*(X/2).sin()**2).sqrt()
    crit=A('75.5')*(R/L(A(1))).sqrt().sqrt()
    print(ctx.prec,'critical MeV',crit.str(10))
    assert crit>A('75.404') and crit<A('75.405')
    for mass,n in [('75',16),('75.1',16),('75.44',14),('75.5',14),('76',14)]:
        rr=R*(A('75.5')/A(mass))**4
        signs=[L(k)-rr for k in knots]
        assert all(not x.contains(0) for x in signs)
        count=2*sum(x*y<0 for x,y in zip(signs,signs[1:]))
        assert count==n
        print(ctx.prec,'conditional count',mass,count)
from scipy.integrate import quad
def one_loop(t,cap):
    pion=.135*(1-U*math.sin(d/2)**2)**.25
    def integrand(q):
        e=math.hypot(q,pion/t)
        return q*q/e/math.expm1(e)
    J=quad(integrand,0,cap,epsabs=1e-13,epsrel=1e-13)[0]/(2*math.pi**2)
    return 1-1.5*(t/.09221)**2*J
def solve(f):
    return brentq(lambda t:(Y+y(t))/.0755**4-f(t),.005,.1,xtol=1e-15)
for cap in (50,100):
    temp=solve(lambda t:level(d,U)*one_loop(t,cap))
    print('pions cap Tprime energyRatio',cap,'%.12g %.12g'%(temp,rho(temp)/rho(6)))
Fd=4*math.sin(d/2)**2/(1+math.sqrt(1-U*math.sin(d/2)**2))
bare=solve(lambda t:g(t)*level(d,U))
dressed=solve(lambda t:g(t)*(level(d,U)-epsilon*(4+8*(1-g(t)))*Fd))
print('power-law switch by angular trace shift GeV %.6g'%(dressed-bare))
