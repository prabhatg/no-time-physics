from math import sin,cos,sqrt,pi,exp,log
import cmath,numpy as np,z3
from scipy.integrate import solve_ivp,quad
B=8*log(2)/3
s=13.2910390806844
W=114.541400359016
C=W/s
rows=[(.5,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]
def pair(x):
    J=H=0
    for t,n,m in rows:
        b=sqrt(max(0,1-4*t/x))
        H+=n*b**5+m*b**3*(5-2*b*b)
        J+=n*b**3+m*(6*b-2*b**3)
    return J,H
def pressure(T):
    P=0
    for t,n,m in rows:
        def fn(y):
            e=sqrt(y*y+t/T**2)
            r=exp(-e)
            return y**4/e*r*(2*n/(1-r)+4*m/(1+r))
        P+=quad(fn,0,100,epsabs=1e-11)[0]
    return P*45/(6*pi**4)
print('B G M_Pl',B,2*pi/B,sqrt(B/(2*pi)))
for x in [1,3,6,12,20,40]:
    J,H=pair(x)
    print('S J H neutral-J',x,'%.9g %.9g 0'%(J,H))
for T in [.125,.5,1]:print('T P/Pphoton',T,'%.9g'%pressure(T))
Q=(-1+cmath.sqrt(1-4*C*s))/(2*C)
print('inverse pole Re Im; growth k0','%.9g %.9g %.9g'%(Q.real,Q.imag,cmath.sqrt(-Q).real))
for k in [0,.25,.5,1]:
    for T in [.5,1,2]:
        w=sqrt(k*k+s)
        f=lambda t:sin(pi*t/T)**4 if 0<=t<=T else 0.
        a=2*pi/T
        co=[.375,-.5,.125]
        def mode(t):
            if t<0:return 0.
            u=min(t,T)
            y=sum(b*(cos(j*a*u)-cos(w*u))/(w*w-(j*a)**2) for j,b in enumerate(co))
            yp=sum(b*(-j*a*sin(j*a*u)+w*sin(w*u))/(w*w-(j*a)**2) for j,b in enumerate(co))
            return y*cos(w*(t-u))+yp/w*sin(w*(t-u))
        def signal(t):
            f2=a*a*(cos(a*t)-cos(2*a*t))/2 if 0<t<T else 0
            return f(t)+C*(f2+(k*k-s)*f(t)+s*s*mode(t))
        vals=solve_ivp(lambda t,y:(y[1],f(t)-w*w*y[0]),[0,T+10],[0.,0.],
              rtol=2e-12,atol=1e-14,method='DOP853',max_step=T/64,dense_output=True)
        err=max(C*s*s*abs(mode(t)-vals.sol(t)[0]) for t in np.linspace(0,T+10,201))
        tail=C*s*s*3*T/(8*w)
        assert err<1e-7 and signal(-1)==0 and abs(signal(T+1e5))<=tail
        print('k T mid after1 tail_bound ode_error_lt_1e-7',k,T,'%.10g %.10g %.10g'%(signal(T/2),signal(T+1),tail))
# Five-mass postpulse integral in frequency space
def tail5(T,k,t,M):
    a=2*pi/T
    def integrand(w):
        u=w*w-k*k
        if w<3*a:
            r=w*T/(2*pi)
            amp=T*sum(b*(np.sinc(r-j)+np.sinc(r+j))/2 for j,b in enumerate([.375,.5,.125]))
        else:
            amp=3*a**4*sin(w*T/2)/(w*(w*w-a*a)*(w*w-4*a*a))
        return pair(u)[1]*u*amp*sin(w*(t-T/2))/(15*B)
    edges=[sqrt(k*k+4*m) for m,n,d in rows]+[3*a]
    edges+=list(np.arange(10,M,25))+[M]
    val=0.
    for lo,hi in zip(edges,edges[1:]):
        val+=quad(integrand,lo,hi,epsabs=1e-13,epsrel=1e-11)[0]
    return val,12.5*243/40*a**4/(B*(M*M-k*k))
for M in [100,1000,10000]:
    r,b=tail5(2,.5,3,M)
    print('continuum M result tail bound',M,'%.9g %.9g'%(r,b))
for n in [2,3]:
    for x in [1,3/n]:
        a=n*x-3
        g=n*(2*x-x-3-x+3)+2*(-3)+6
        mix=n*(2*x**3-(x+3)**3-(x-3)**3)+2*(-3)**3+6**3
        print('rank, 6Yq, mixed, grav, cubic, doublet parity',n,x,a,g,mix,(n+1)%2)
        assert abs(mix+54*a)<1e-9
    print('vectorlike cubic residual',n,1-1)
n,x=z3.Ints('rank hypercharge6')
for name,clauses,ans in [
    ('fixed',[n>=2,n<=3,x==1,n*x==3,n!=3],z3.unsat),
    ('vectorlike',[n>=2,n<=3,x==1,x**3+(-x)**3==0,n!=3],z3.sat)]:
    m=z3.Solver();m.add(*clauses)
    print(name,m.check())
    assert m.check()==ans
