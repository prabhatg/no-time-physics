from math import sqrt,log,exp,pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
M=2.435e27; G=1.5e12; H=G**2/(sqrt(3)*M);u=H/.005
a=1.88772118613;b=.0174897780892;C=8.70407796426e-5
def emit(*v):print(*[x if isinstance(x,str) else '%.12g'%x for x in v])
def g(z):return 1+b*z+C*z**3
def F(z):return 1-a*a/(2*M*M)*(z+b*z*z/2+C*z**4/4)
z0=brentq(g,-1e4,0); zm=brentq(F,1,1e20);sm=log(1+zm)
def bg(t,y):return y[1],3*(g(y[0])-y[1])
def pivot(t,y):return y[0]
pivot.terminal=True
def late(s,y):
    lp,N,R,W=y
    p=exp(lp);z=exp(s)-1;K=(a*p/M)**2/6
    h=(sqrt(W*W+(1+R)*(4*(F(z)**2+K)+R**2/u**2))-W)/(2*(1+R))
    d=exp(s)/p
    return [3*d*(F(z)*g(z)/p-h),d*h,d*W,d*(4*F(z)**2-2*K-R/u**2-3*h*W)]
def run(K,step,prep=.2):
    def sol(fn,t0,t1,y,event=None,dense=False):
        s=solve_ivp(fn,[t0,t1],y,events=event,dense_output=dense,max_step=step,rtol=2e-11,atol=2e-13,method='DOP853')
        assert s.success
        return s
    B=sol(bg,0,300,[z0+prep,prep*(sqrt(9+12*(b+3*C*z0*z0))-3)/2],pivot,True)
    tp=B.t[-1];vp=B.y[1,-1]
    A=sol(bg,0,14,[0,vp],dense=True)
    L=sol(late,0,sm,[log(vp),0,4*u*u,0],dense=True)
    N=L.y[1,-1]
    def mode(k):
        def rhs(t,y):
            z=(B.sol(t+tp) if t<0 else A.sol(t))[0]
            w=3*b-exp(2*(k-t))
            return [y[1],(w+9*C*z*z)*y[0]-3*y[1],y[3],(w+3*C*z*z)*y[2]-3*y[3]]
        p=1-1j*K;v=-K*K+0j
        start=k-log(K)
        assert -tp<start<0
        half=sol(rhs,start,0,[p,v,p,v]).y[:,-1]
        end=10+k
        val=sol(rhs,0,end,half).y[:,-1]
        power=(H/(2*pi*a)*abs(val[0])/A.sol(end)[1])**2
        def radial(s,y):
            lp,N,R,W=L.sol(s)
            z=exp(s)-1;p=exp(lp);d=exp(s-lp)
            return y[1],(1-3*d*F(z)*g(z)/p)*y[1]+d*d*(3*F(z)*(b+C*z*z)-exp(2*(k-N)))*y[0]
        D,J=sol(radial,0,sm,[half[2],half[3]/vp]).y[:,-1]
        ang=H/(2*pi*a)*abs(D/zm)
        emit('mode K step k power deltaY0_eV transfer angular_rms log_abs_gradient',K,step,k,power,H/(2*pi)*abs(half[2]),abs(D/half[2]),ang,abs(J/D))
        return power,ang
    vals={k:mode(k) for k in [-6,-.1,0,.1,1.2]}
    def shape(i):
        l,h=[log(vals[k][i]/vals[0][i]) for k in [-.1,.1]]
        f=(1 if i==0 else 2)
        return 1+f*(h-l)/.2,f*(l+h)/.01
    n,r=shape(0);power,ang=vals[0]
    emit('summary K step prep Npre N power tilt running rms n_ang running_ang Tcrit',K,step,prep,tp,N,power,n,r,ang,*shape(1),sqrt(.031/.969*power)/ang)
    assert abs(n-.965)<.001 and abs(r-.001085854)<.0001 and abs(N-26.076086)<.01 and abs(power/2.1e-9-1)<.01
    return np.array(list(vals.values()))
if __name__=="__main__":
    A=run(120,.15)
    for k,h,p in [(120,.075,.2),(400,.075,.025),(700,.075,.2)]:
        B=run(k,h,p)
        emit('maximum relative differences',*np.max(abs(A/B-1),axis=0))
        assert np.max(abs(A/B-1))<.01
