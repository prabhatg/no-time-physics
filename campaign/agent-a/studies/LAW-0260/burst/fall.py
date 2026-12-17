from math import sqrt,log,exp,pi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
M=2.435e18;G=1552498.707;f=sqrt(M*.938272);a=.002022242998;b=.01755426009;C=3.716200651e-5
W=G*G/f;H=G*G/(sqrt(3)*M);chi=.0755**4
eta=3*H**2*a/(2*.1**3*.001);e=(a/f)**2/eta;t=3*H**2*a*a/(2*chi)
def show(*q):print(*(x if type(x)==str else '%.10g'%x for x in q))
def g(z):return b*z+C*z**3+(1+3*e*z*z)/(1+(t*(z+e*z**3))**2)**1.5
z0=brentq(g,-1e4,0)
def zero(T,Y):return Y[0]
zero.terminal=True
for step in [.1,.05]:
    prep=.04
    B=solve_ivp(lambda t,y:[y[1],3*(g(y[0])-y[1])],[0,300],[z0+prep,prep*(sqrt(9+12*(b+3*C*z0*z0))-3)/2],events=zero,max_step=step,method='DOP853',rtol=1e-11,atol=1e-13)
    p=B.y[1,-1];u=H/W
    def late(s,y):
        z=exp(s)-1
        lp,N=y
        v=exp(lp);d=exp(s)/v
        F=1-a*a/(2*M*M)*(b*z*z/2+C*z**4/4)
        P=z+e*z**3
        h=sqrt(F*F+(a*v/M)**2/6+(2*chi/G**4*(1-t*P/sqrt(1+(t*P)**2))))
        force=F*(b*z+C*z**3)+(1+3*e*z*z)/(1+(t*P)**2)**1.5
        return [3*d*(force/v-h),d*h]
    k0=sqrt(.001*eta*p*a*H)
    show('pivot speed_GeV2 kLZ kLZ/H',p*a*H,k0,k0/H)
    X=solve_ivp(late,[0,log(1+f/a)],[log(p),0],dense_output=True,max_step=step,method='DOP853',rtol=1e-11,atol=1e-13)
    for x in (1e-4,.0002,.1,1.):
        lp,N=X.sol(log(1+f/a*x));v=exp(lp)*H*a/G**2
        show('x N v rel_error_from_separatrix',x,N,v,v/(2*x*x*sqrt(1-x**4/2))-1)
    def mech(t,y):
        x,v,N=y
        h=u*sqrt(v*v/2+(1-x**4)**2)
        return [v,8*x**3*(1-x**4)-3*h*v,h]
    # Switch to the quartic mechanics at x=.02, using a loss integral to avoid precision loss.
    x0=.02
    loss=solve_ivp(lambda x,d:[3*u*sqrt(1-d[0])*sqrt(4*x**4-2*x**8-2*d[0])],[1e-4,x0],[2*u*1e-12],rtol=1e-12,atol=1e-28,method='DOP853').y[0,-1]
    vv=sqrt(4*x0**4-2*x0**8-2*loss)
    def stop(t,y):return y[1]
    stop.direction=0
    R=solve_ivp(mech,[0,190],[x0,vv,N],events=stop,max_step=step,method='DOP853',rtol=3e-14,atol=1e-16)
    assert R.success and len(R.t_events[0])==2
    for at,y in zip(R.t_events[0],R.y_events[0]):
        show('turn tau x x/xt-1',at,y[0],y[0]/2**.25-1)
    show('min sample',min(R.y[0]))
    assert min(R.y[0])>0
