from math import pi,log,sqrt,exp,sinh,cosh,asinh
from scipy.integrate import solve_ivp
from scipy.optimize import root
import numpy as np
M=2.435e18
f=sqrt(M*.938272)
c=8/.938272**2
G0=1555848.307
H0=G0**2/(sqrt(3)*M)
L0=2.0071e-15
n0=33.0204-.08
def trial(z,P,K=50,step=.24,dk=.075,seed=.0001,init=0,report=False):
    a,b,h=np.exp(z)*[.001,.01,.5]
    H=h*H0
    def g(X):return a+X*(b+c*X*X)
    def rhs(N,U):return U[1],3*(g(U[0])-U[1])
    def atP(t,y):return y[0]-P
    atP.terminal=True
    def solve(fn,ts,Y,**kw):
        s=solve_ivp(fn,ts,Y,method='DOP853',rtol=2e-10,atol=1e-13,**kw)
        assert s.success
        return s
    pre=solve(rhs,[0,300],[seed,init*g(seed)],events=atP,max_step=step,dense_output=True)
    assert pre.t_events[0].size
    tp=pre.t[-1]
    v=pre.y[1,-1]
    post=solve(rhs,[0,12],[P,v],max_step=step,dense_output=True)
    q=b*f**2/(4*M**2)
    def late(y,U):
        X=.002*sinh(y)
        u=exp(U[0])
        y2=(X/f)**2
        F=1-q*y2-(1-q)*y2*y2
        Hrel=sqrt(F*F+(u/M)**2/6)
        j=.002*cosh(y)/u
        return 3*j*((a+F*(b*X+(1-q)*c*X**3))/u-Hrel),j*Hrel
    N=solve(late,[asinh(P/.002),asinh(f/.002)],[log(v),0],max_step=step).y[1,-1]
    def power(k):
        def ode(x,Y):
            t=k-log(x)
            X=(pre.sol(tp+t) if t<0 else post.sol(t))[0]
            return Y[1],2*Y[1]/x+(3*(b+3*c*X*X)/x**2-1)*Y[0]
        assert tp+k>log(K)
        m=solve(ode,[K,exp(-10)],[1-1j*K,K])
        return (H*abs(m.y[0,-1])/(2*pi*post.sol(k+10)[1]))**2
    res=[power(k) for k in [-dk,0,dk]]
    A=res[1]
    ns=1+log(res[2]/res[0])/(2*dk)
    alpha=log(res[2]*res[0]/A**2)/dk**2
    if report:
        L=3*H*H*a
        print('P K seed v0/g0 a b G L/L0 Kreq Npre N As ns alpha g/vSR gprime minXmode maxXpost')
        print(*['%.10g'%u for u in [P,K,seed,init,a,b,G0*sqrt(h),L/L0,L/L0/.00031292872,tp,N,A,ns,alpha,g(P)*2*pi*sqrt(A)/H,b+3*c*P*P,pre.sol(tp-6-log(K))[0] if tp>6+log(K) else -1,post.sol(10+dk)[0]]])
    return np.array([(N-n0-.5*log(h))/10,log(A/2.1e-9),(ns-.965)*30])
if __name__=='__main__':
    import sys
    for P,z in [(.015,[.28590770,.24629925,.42397728]),(.022,[.15041321,-.48358223,.31576959]),(.024,[.12988692,-.97684591,.28654923])]:
        if '--refit' in sys.argv:
            sol=root(lambda zz:trial(zz,P),[.06,log((.0175-3*c*P**2)/.01),.15],tol=1e-7)
            assert np.max(abs(sol.x-z))<1e-5
        for K,step,dk in [(50,.24,.075),(350,.14,.05)]:
            residual=trial(z,P,K,step,dk,report=True)
            assert np.max(abs(residual))<1e-4
    print('initial stress, using P=.022 GeV')
    for seed,init in [(.001,1),(.007,0)]:
        trial([.15041321,-.48358223,.31576959],.022,350,.14,.05,seed,init,report=True)
