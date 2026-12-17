from roll import f,H,G,L,Nzero
from opacity import table,g
from math import sqrt,pi,exp,log,tanh
from scipy.integrate import solve_ivp
Q=60000.
m=sqrt(32)*G**2/f
gamma=m**3/(32*pi*f*f)
alpha=.06*4*pi
k=alpha**3*log(2.25/alpha)/(64*pi**5)
u=(Q/m)**2-1
p=3-2*(L/.001)*f/Q
T0=G*(30/(pi*pi*g))**.25
def rate(t,h):
    x=t/m
    glu=(.16*p/(3*pi))**2*max(0,1-x*x)**1.5
    if x<=0 or x>=u:return glu
    def fd(y):return 1/(1+exp(min(600,y/(2*x))))
    d=u*u-x*x
    return glu+h*h*12*(u+1)*sqrt(d)*(u+x*x/2)*(fd(u)-fd(u+2))*min(1,d/(.02*u*u))**2
def run(n,tol,h=1,kappa=1,bose=0):
    hot=table(n)
    def ode(N,y):
        D,v,A,I=y
        s=max(D,0)*exp(N)
        t=T0*max(v,0)**.25*exp(-N)
        z=Q/max(t,1.e-8)
        HN=H*exp(-2*N)*sqrt(s+v+A)
        V=rate(t,h)
        R=gamma*s/HN
        J=kappa*(hot(z)+k/(1+z**(-4)))*t**3/(f*f*HN)*(v/g-A)
        ta=T0*max(A,0)**.25*g**.25*exp(-N)
        S=1+bose*(1/tanh(m/(4*max(ta,1e-20)))-1)
        return [-R*(S+V)*exp(-N),R*V-J,R*S+J,s]
    r=solve_ivp(ode,[0,9],[1,0,0,0],rtol=tol,atol=tol*1e-7,max_step=.02,method='Radau')
    assert r.success,r.message
    D,v,A,I=r.y[:,-1]
    err=abs(D*exp(9)+v+A-1-I)
    shift=-log(v)/4
    print(n,tol,h,kappa,bose,*['%.9g'%x for x in [D,v,A,err,shift,32.9403971-Nzero-shift,A/v*43/7*(10.75/g)**(1/3)]])
    assert abs(D)<1e-12 and err<1e-6
    return shift
print('nodes tol h kappa bose comovingD v A workError shift residual freeDeltaN')
r1=run(64,1e-6)
r2=run(128,2e-8)
assert abs(r1-r2)<.0001
for kappa in [1,.1,.01,0]:
    sa=run(64,1e-6,0,kappa)
    sb=run(128,2e-8,0,kappa)
    assert abs(sa-sb)<.0001
for kappa,bose in [(1,1),(.1,1),(.01,1),(0,1),(1,.01)]:
    sa=run(64,1e-6,0,kappa,bose)
    sb=run(128,2e-8,0,kappa,bose)
    assert abs(sa-sb)<.0001
