from fractions import Fraction as F
from math import log,pi,sqrt
import numpy as np
import z3
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
def put(*args):
    print(*(f'{x:.9g}' if isinstance(x,(float,np.floating)) else x for x in args))
p=F('.0086543123993');r=1-2*p;s=13.1779289617
y=[F(1),F('1.003')]
x=p/r*sum(a**3-1 for a in y)
P=[x+3*a*(a-1) for a in y]
J=[6*a-3+2*b/a for a,b in zip(y,P)]
A=[3*p*a*a/(r*j) for a,j in zip(y,J)]
xp=-4*sum(a*b for a,b in zip(A,P))/(1+sum(A))
N=[a-(4*b+xp)/j for a,b,j in zip(y,P,J)]
c=np.array([float(N[0]),1,float(N[1]/y[1])])
put('center cone ratios L C R',*(c/c[0]))
p,r=float(p),float(r)
y,N=np.asarray(y,float),np.asarray(N,float)
W=np.diag([p/N[0],r,p*y[1]**3/N[1]])
E=np.array([[1.,-1,0],[0,-1,1]])
M=E.T@np.diag(p*s*N*y**2)@E
U=np.diag(np.diag(W)**-.5)
print('k branch, group/L, left overlap, ideal mode selections for at least one 90%, G=1e-12 energy screen GM, temporal resolution k*lag at unit range')
for k in [10,100,425,1000,10000]:
    D,V=np.linalg.eigh(np.diag((k*c)**2)+U@M@U)
    for j in range(3):
        v=V[:,j]
        speed=k*sum((c*v)**2)/sqrt(D[j])/c[0]
        q=v[0]**2
        trials=np.ceil(log(.1)/np.log1p(-q)) if q<1 else 1
        put(k,j,speed,q,trials,trials*sqrt(D[j])/c[0]*1e-12,k*abs(1/speed-1))
def slope(_,state):
    u,v,b=state[:3]
    Y=np.array([u,v])
    x=p/r*sum(Y**3-1)
    P=x+3*Y*(Y-1);J=6*Y-3+2*P/Y
    A=3*p*Y**2/(r*J)
    X=-4*sum(A*P)/(1+sum(A))
    t=-(4*P+X)/J
    L,C=(Y+t)/Y
    H=b*sqrt(x*s/3)/L
    return [t[0]*H,t[1]*H,b*H,b*u,1/L,C/L]
def vol(a,b,scale):
    return 4*pi/3*quad(lambda t:scale(t)**4*min(t-a,b-t)**3,a,b,points=[(a+b)/2],epsabs=1e-80,epsrel=2e-8)[0]
def distance(d,scale,ref):
    S=sqrt(5)*d/2;g=d/2
    def arm(t):
        a=S-t
        if abs(a-t)>=g:return 4*pi/3*min(a,t)**3
        return pi*(S-g)**2*(g*g+2*g*S-3*(t-a)**2)/(12*g)
    def overlap(t):
        a=S-t
        end=min(a,max(0,t-g))
        x=min(end,max(0,(t*t-g*g-a*a)/(2*g)))
        return 2*pi*(a*a*x-x**3/3+t*t*(end-x)-((end+g)**3-(x+g)**3)/3)
    A,I=[quad(lambda t:scale(-t)**4*f(t),0,S,points=[g,(S-g)/2,(S+g)/2,(S*S+g*g)/(2*S)],epsabs=1e-16)[0] for f in [arm,overlap]]
    def h(z):
        q=((sqrt(z*z+4)-z)/2)**2
        return q*q*(3-q)/(1+q)
    return A,I,brentq(lambda z:h(z)-I/A,0,10)*(A/ref)**.25
for step in [.05,.025]:
    prev,next_=[solve_ivp(slope,[0,u],[*y,1,0,0,0],dense_output=True,method="DOP853",rtol=2e-13,atol=2e-15,max_step=step).sol for u in [-1.2,1.2]]
    for d in [.1,1.]:
        S=lambda t:np.prod((prev if t<0 else next_)(t)[[0,2]])
        ref=vol(brentq(lambda u:prev(u)[3]+d,-1.2,0),0,S)
        A,I,D=distance(d,S,ref)
        assert abs(distance(d,lambda t:1,pi*d**4/24)[2]-1)<1e-10
        put('step d ref/d4 A/ref I/ref d_read/d',step,d,ref/d**4,A/ref,I/ref,D)
        for idx in [4,5]:
            arr=brentq(lambda t:next_(t)[idx]-d,0,1.2,xtol=1e-15)
            lag=next_(arr)[3]-next_(d)[3]
            R=vol(*sorted([d,arr]),S)/ref
            signal=1e12*R
            exposure=3*log(400)/(.15**2*R)
            put('mode lag/d frozen/d count/d mean marks required reference',idx,lag/d,c[0]/c[idx-3]-1,np.sign(lag)*R**.25,signal,exposure)
t,speed,a,b=z3.Reals('t speed a b')
def prove(name,expect,*args):
    solver=z3.SolverFor('QF_NRA');solver.add(*args)
    res=solver.check()
    assert res==expect
    put(name,res)
    if res==z3.sat:
        model=solver.model()
        assert all(z3.is_true(model.eval(x)) for x in args)
        print(sorted((str(k),str(model[k])) for k in model))
prove('latency aliases a subluminal leg',z3.sat,speed==1,t*speed==1,a>=0,t+a==1+z3.RealVal('.012'))
prove('known latency',z3.unsat,speed==1,t*speed==1,a==0,t+a==1+z3.RealVal('.012'))
prove('density plus scale',z3.sat,t==2,b>0,b*t**4==1)
prove('half lag by thinning',z3.sat,a>0,16*a==1)
prove('fixed density',z3.unsat,t>0,t**4==1,t!=1)
