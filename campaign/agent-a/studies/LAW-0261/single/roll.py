"""Standalone single-sector pivot evaluator. See README for approximations."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import pi,sqrt,exp,log,sinh,cosh,asinh
G=1555848.307
a=.002030978105
b=.01755384599
M=2.435e18
f=sqrt(M*.938272)
H=G**2/(sqrt(3)*M)
L=3*H*H*a
chi=.0755**4
q=b*f*f/(4*M*M)
C=8*(1-q)*(M*a/f**2)**2
Nzero=log(H/(.05*1.973269804e-16/3.08567758e22)*2.34865e-13/(G*(30/(106.75*pi*pi))**.25)*(3.91/106.75)**(1/3))
def solve(n,ratio,K,dk):
    ell=ratio*L/(n*.001)
    coeff=[((Q/f)/ell-1)*(a/f)**2 for Q in [60000,.001*f][:n]]
    t=ell*.001*a/chi
    def src(x):
        V=S=D=Y=0
        for j in coeff:
            s=1+j*x*x
            u=t*x*s
            w=1/sqrt(1+u*u)
            v=3*s-2
            V+=chi/G**4*(1-u*w)
            S+=v*w**3
            D+=w**3*(6*j*x-3*t*u*v*v*w*w)
            Y+=w**3*x*(2*j-t*t*s**3)
        return V,S*ratio/n,D*ratio/n,Y*ratio/n
    def bg(N,state):
        x,v=state
        return (v,3*(src(x)[1]+x*(b+C*x*x)-v))
    z=brentq(lambda x:bg(0,[x,0])[1],-1e3,0)
    rise=(sqrt(9+12*(b+3*C*z*z+src(z)[2]))-3)/2
    def cross(t,y):return y[0]
    cross.terminal=True
    def run(fun,T,V,**kwargs):
        sol=solve_ivp(fun,T,V,method='DOP853',rtol=3e-11,atol=2e-13,max_step=.15,**kwargs)
        assert sol.success
        return sol
    pre=run(bg,[0,600],[z+.1,.1*rise],events=cross,dense_output=True)
    assert abs(pre.y[0,-1])<1e-7
    v=pre.y[1,-1]
    post=run(bg,[0,12],[0,v],dense_output=True)
    # Propagate inverse speed and expansion in a monotone independent variable.
    def roll(u,y):
        x=sinh(u)
        w=exp(y[0])
        R=x*a/f
        F=1-q*R*R-(1-q)*R**4
        V,S,_,_=src(x)
        h=sqrt(F*F+V+(a/(w*M))**2/6)
        return (3*cosh(u)*w*(h-w*(S+F*x*(b+C*x*x))),cosh(u)*w*h)
    end=asinh(f/a)
    r=run(roll,[0,end],[-log(v),0],dense_output=True)
    N=r.y[1,-1]
    def transfer(logk):
        # independent time coordinate x=k/(aH); curvature correction negligible on small field branch
        def mode(x,y):
            d=logk-log(x)
            u=pre.sol(pre.t[-1]+d)[0] if d<0 else post.sol(d)[0]
            _,_,R,T=src(u)
            return [y[1],2*y[1]/x+(3*(b+3*C*u*u+R)/x**2-1)*y[0],
                    y[3],2*y[3]/x+(3*(b+C*u*u+T)/x**2-1)*y[2]]
        x0=exp(logk)
        mid=run(mode,[K,x0],[1-1j*K,K,1-1j*K,K]).y[:,-1]
        long=run(mode,[x0,exp(-10)],mid).y[0,-1]
        power=(H/(2*pi*a)*abs(long)/post.sol(10+logk)[1])**2
        if logk!=0:return power,0
        def transverse(u,y):
            x=sinh(u)
            l,n1=r.sol(u)
            du=cosh(u)*exp(l)
            R=x*a/f
            F=1-q*R*R-(1-q)*R**4
            return (y[1],(x/cosh(u)+roll(u,[l,n1])[0])*y[1]+du*du*((3*(F*(b+C*x*x)+src(x)[3])-exp(-2*n1))*y[0]-3*(roll(u,[l,n1])[1]/du)*y[1]/du))
        tr=run(transverse,[0,end],[mid[2],-x0*mid[3]/v]).y[0,-1]
        return power,H*abs(tr)/(2*pi*f)
    val,ang=transfer(0)
    tilt=1+log(transfer(dk)[0]/transfer(-dk)[0])/(2*dk)
    print(n,ratio,K,dk,*['%.9g'%x for x in [ell,N,Nzero,N-Nzero+.08410318,val,tilt,ang,N-Nzero-.1,N-Nzero+.1]],flush=True)
    return np.array([N,val/2.1e-9,tilt,ang/2.152288337e-6])
if __name__=='__main__':
    print('copies slopeFactor K dlogk ell N Nzero oldMismatch As tilt rms lowerShift upperShift')
    for n,r in [(2,1),(1,.5),(1,1)]:
        x,y=[solve(n,r,k,d) for k,d in [(130,.1),(350,.05)]]
        assert max(abs(x-y))<.00015
        passes=abs(y[0]-Nzero+.08410318)<.1 and abs(y[1]-1)<.01 and abs(y[2]-.965)<.001
        assert passes==(r==1)
