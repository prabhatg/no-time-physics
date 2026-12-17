from math import sin,cos,sqrt,pi,log
from scipy.integrate import quad
import numpy as np
from z3 import Real, Reals, Or, Solver, sat, unsat

def out(*v): print(*(f'{float(x):.9g}' if isinstance(x,(float,np.float64)) else x for x in v),flush=True)
phase=.37
def H(x):return 12*(x*x-2+2*cos(x))/x**4
def slope(c,e):return c+e*c*c*(1.5+e*c*(1+e*c*.25))
def count(x,n,j,e=0.):
    def kernel(v):
        return 2*(1-abs(v))**3*slope(cos(phase+(2*j+n+n*v)*x),e)
    return quad(kernel,-1.,1.,points=[0],epsabs=2e-13,limit=250,epsrel=5e-13)[0]
def clk(x,n,j):
    return (sin(phase+(2*j+2*n)*x)-sin(phase+2*j*x))/(2*n*x)
def signals(x,n,e):
    return np.array([count(x,n,j,e) for j in range(11-n)])
def estimate(x,e):
    # Work only with differences. The true x is used for forward records and scoring.
    a=signals(x,1,e)
    b=signals(x,2,e)
    u,v=np.diff(a),np.diff(b)
    left,right=u[:-2]+u[2:],2*u[1:-1]
    c=left@right/(right@right)
    w=(u[1:]+u[:-1])/2
    K=4*v@w/(w@w)
    t=np.sign(K)*np.sqrt((1+c)/2)
    K*=t
    xx=sqrt(2*(1-t)+(1-t)**2/(K-1))
    clock=np.array([clk(x,1,j) for j in range(10)])
    y=np.diff(clock)-u*(sin(xx)/xx/H(xx))
    return xx,K,t,max(abs(y))
for x in (.7,2.,pi+.7,2*pi+.7,9.):
    for e in [0.,1.e-6,1.e-4]:
        y,K,c,err=estimate(x,e)
        out('x eps reconstructed K cosx clock_max_error',x,e,y,K,c,err)
        if e==0:assert abs(y-x)<1.e-7 and err<1.e-7
for x in [pi/2,pi]:
    a,b=signals(x,1,0.), signals(x,2,0.)
    out('node x max_span_1_2',x,np.ptp(a),np.ptp(b))
    if x==pi: assert np.ptp(b)<1.e-12
    else: assert np.ptp(b)>1 and np.ptp(a[1:]+a[:-1])<1.e-12
assert abs(H(1.)-count(1.,1,0)/cos(phase+1))<1.e-12
assert np.ptp(signals(0.,1,0.))<1.e-12
def moments(x):return np.array([1/x,1/x**2,1/x**4])
for d in [1,2]:
    x=.7+2*pi*d
    y=.7+2*pi*d*np.array([0.,2.,3.])
    a=np.linalg.solve(moments(y),moments(x))
    out('target alias frequencies signed amplitudes mean_kinetic_ratio',x,*y,*a,np.dot(a*y,a*y)/x**2)
    for ratio in [1.,.5,1/sqrt(2)]:
        def power(v,n,j,e):
            def kernel(t):
                z=ratio*(2*j+n+n*t)
                h=cos(phase+v*z) if v else sum(p*cos(phase+w*z) for p,w in zip(a,y))
                return 2*(1-abs(t))**3*slope(h,e)
            return quad(kernel,-1.,1.,points=[0],epsabs=2.e-12,epsrel=1e-10,limit=250)[0]
        def residual(f):
            return max(abs(f(x,n,j)-np.dot(a,[f(z,n,j) for z in y])) for n in range(1,10) for j in range(11-n))
        ec=residual(lambda z,n,j:count(ratio*z,n,j))
        et=residual(lambda z,n,j:clk(ratio*z,n,j))
        out('arm ratio count_delta clock_delta',ratio,ec,et)
        if ratio==1 or (d==2 and ratio==.5):assert max(ec,et)<1.e-8
        else:assert max(ec,et)>.001
        if ratio==1.:
            for e in [1e-4,1e-6]:
                gap=abs(power(x,1,0,e)-power(0,1,0,e))
                out('eps fractional first count gap/eps²',e,4*gap/e)
                assert gap>1.e-5*e
# Stable hypothetical detector. Anchor from LAW-0243 arm, x=1, fixed halo density.
for m in [20.,5.43157422]:
    f=20./m
    eps=2.07836e-29*f
    mu=.00436*f**4
    delta=4*eps*H(1.)
    out('m eps mu peak_fraction ideal_single_snr necessary_mu_5sigma',m,eps,mu,delta,delta*sqrt(mu),25/delta**2)
def check(name,conditions,expected=unsat):
    s=Solver()
    s.set(timeout=5000)
    s.add(*conditions)
    z=s.check()
    out(name,str(z))
    assert z==expected
p,q,r,t,v,x,y,z=Reals('p q r t v x y z')
check('count ratio positive',[x>0,y>0,x>2*(1-y),y<1,(z-1)*(x-2*(1-y))==(1-y)**2,z<=1])
check('inverse square unique',[z>1,(z-1)*(x-y)==(1-r)**2,(z-1)*(t-y)==(1-r)**2,x!=t])
check('cos sign',[r*r==q*q,r*q>0,q!=r])
check('cadence uniqueness',[r!=0,p+q==2*r*t,p+q==2*r*v,t!=v])
# Rational test of the moment condition at inverse frequencies 1,1/3,1/4 for target 1/2.
for m in [2,3]:
    cond=[p+q/3**i+r/4**i==1/(2**i) for i in [1,2,4]]
    s=Solver();s.add(*cond);assert s.check()==sat
    check('moment alias '+str(m),cond+([r==0] if m==2 else []),sat if m==3 else unsat)
    if m==3:
        model=s.model()
        out('moment witness',*[str(model[u]) for u in [p,q,r]])
        for c in cond:assert bool(model.eval(c))
check('all positive alias',[x>0,x<1,y>0,y<1,x!=y,p>0,q>0,p+q==1,p*x+q*y==z,p*x*x+q*y*y==z*z])
# Same clock amplitude and count variance can be faked with a new common rate law.
check('common drift control',[x==1,y==2,p==y,q==x,r==16,t==1,p*x==q*y,r*x**4==t*y**4],sat)
# Additional total-energy and point-source normalization control.
from scipy.optimize import brentq
x=.7+6*pi
y=.7+2*pi*np.arange(3)
a=np.linalg.solve(moments(y),moments(x))
u=abs(a*y/x)
def energy(b):return np.sum(u**2/b)
b0=u/np.sum(u)
def mix(l):return b0*(1-l)+l*np.ones(3)/3
l=brentq(lambda v:energy(mix(v))-1,0,1,xtol=1.e-14)
b=mix(l)
out('matched energy x amplitudes squared couplings minimum actual',x,*a,*b,energy(b0),energy(b))
assert abs(sum(b)-1)<1.e-14 and abs(energy(b)-1)<1.e-12
for ratio in [1.,1/sqrt(2)]:
    ec=residual(lambda z,n,j:count(ratio*z,n,j))
    et=residual(lambda z,n,j:clk(ratio*z,n,j))
    out('balanced ratio count_delta clock_delta',ratio,ec,et)
    if ratio==1:assert max(ec,et)<1.e-8
    else:assert max(ec,et)>.001
def enhancement(t):return (1+t)*np.exp(-t)/3
out('acceleration fraction at one range target rival',enhancement(1.),np.dot(b,enhancement(y/x)))
x,y=Reals("x y")
check('positive alias tangent',[x>0,y>0,x!=y,x**4-3*x**2*y**2+2*x*y**3<=0])
