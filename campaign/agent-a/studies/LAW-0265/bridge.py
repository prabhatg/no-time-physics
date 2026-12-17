"""Exploratory Higgs trace launch. Match in Cartesian coordinates, then integrate fall in log radius."""
from cone import *
from scipy.optimize import brentq
import sys
def env(r,cut):
    if r<edge or not cut:return r,1.,0.
    w=r/edge-1
    return edge*(1+sqrt(pi)/2*erf(w)),exp(-w*w),-2*w*exp(-w*w)/edge
def ch(t):
    p=t/5.3
    for j in range(5):
        v=sqrt(1-(.15*sin(p))**2)
        m=5+.3*cos(p)/v
        p-=(5*p+2*asin(.15*sin(p))-t)/m
    g,gp=align(t)
    return g,gp,-45*cos(p)/825/m
def calc(row,extension=False):
    seed,d,cut,tilt,K=row
    # b is retuned once for reference tilt. Keep bare b fixed in the stresses.
    uH=125**2/2; DH=uH*246**2/4
    def z(t):return sqrt(1+t*S*sqrt(6)*M/(4*DH))-1
    def cur(t):return 4*DH*z(t)*(1+z(t))/(f*f*H*H)
    B=b+(cur(1)-cur(tilt))/3
    def force(x,y,hess=False):
        r=hypot(x,y); t=atan2(y,x)
        s=y/r;c=x/r
        g,gp,gpp=ch(t)
        W,Wp,Wpp=env(r,cut)
        if not hess:
            return ((B+C*r*r)*x+d*(Wp*g*c-W*gp/r*s),
                (B+C*r*r)*y+tilt+d*(Wp*g*s+W*gp/r*c))
        rr=B+3*C*r*r+d*Wpp*g
        rt=d*gp*(Wp-W/r)/r
        tt=B+C*r*r+d*(Wp*g+W*gpp/r)/r
        return rr*c*c+tt*s*s-2*rt*c*s,(rr-tt)*s*c+rt*(c*c-s*s),rr*s*s+tt*c*c+2*rt*s*c
    def dynamics(T,Y):
        x,y,h,k=Y
        j,l=force(x,y)
        return h,k,3*(j-h),3*(l-k)
    def event(T,Y):return Y[1]
    event.terminal=True
    def solve(fun,span,Y,**kwargs):
        sol=solve_ivp(fun,span,Y,method='DOP853',rtol=2e-10,atol=2e-13,**kwargs)
        assert sol.success
        return sol
    init=[seed,-14,*force(seed,-14)]
    pre=solve(dynamics,[0,100],init,events=event,dense_output=True,max_step=.1)
    P=pre.y[:,-1]
    assert abs(P[1])<1.e-10 and pre.t[-1]>12
    post=solve(dynamics,[0,11],P,dense_output=True,max_step=.1)
    long={}
    if extension=="plot":
        grid=np.linspace(-2.55,2.4,120)
        return np.array([(pre.sol(pre.t[-1]+n) if n<0 else post.sol(n))[:2] for n in grid])
    def spectra(k):
        def rhs(x,state):
            n=k-log(x)
            X,Y=(pre.sol(n+pre.t[-1]) if n<0 else post.sol(n))[:2]
            aa,ab,bb=force(X,Y,True)
            l,lp,m,mp,o,op,p,pp=state
            A=3*aa/x**2-1;B1=3*ab/x**2;E=3*bb/x**2-1
            return lp,2*lp/x+A*l+B1*m,mp,2*mp/x+E*m+B1*l,op,2*op/x+A*o+B1*p,pp,2*pp/x+E*p+B1*o
        start=[1-1j*K,K,0,0,0,0,1-1j*K,K]
        sol=solve(rhs,[K,exp(-10)],start)
        l,m,o,p=sol.y[::2,-1]
        long[k]=sol.y[:,-1]
        h,j=post.sol(10+k)[2:]
        power=(H/(2*pi*a)/(h*h+j*j))**2
        return power*(abs(h*l+j*m)**2+abs(h*o+j*p)**2),power*(abs(h*m-j*l)**2+abs(h*p-j*o)**2)
    As,iso=spectra(0.)
    ns=1+log(spectra(.05)[0]/spectra(-.05)[0])/.1
    x,y,v,w=post.sol(10)
    r0=hypot(x,y)
    # Restore exact Higgs term and radial action on the fall, keeping the same effective b at zero.
    bp=b+cur(1)/3
    qp=bp*f*f/(4*M*M)
    def late(s,state):
        t,P,w,N=state
        r=exp(s);u=P*r*r
        zf=(r/R)**2
        F=1-qp*zf-(1-qp)*zf**2
        V,gr,gt=terms(r,t,d,cut,0.)
        F0=1-q*zf-(1-q)*zf**2
        gr+=F*r*(bp+8*(1-qp)*(M*a/f**2)**2*r*r)-F0*r*(b+C*r*r)
        Z=z(tilt)*(1-zf)
        A4=exp(4*a*r*sin(t)/(sqrt(6)*M))
        VH=-A4*DH*Z*(2+Z)
        gy=-4*VH/(sqrt(6)*M*S)
        gr+=gy*sin(t)-4*DH*A4*z(tilt)*(1+Z)*a*r/(f*f*S)
        gt+=gy*cos(t)
        h=sqrt(V+(F*F-F0*F0)+VH/G**4+rel*(u*u+w*w)/6)
        return w/u,(3*(gr-h*u)+w*w/r)/(r*u)-2*P,3*r*(gt-h*w)/u-w,h*r/u
    zero=atan2(y,x),(x*v+y*w)/r0**3,(x*w-y*v)/r0,10.
    arrival=solve(late,[log(r0),log(R)],zero,max_step=.12)
    theta,_,ang,N=arrival.y[:,-1]
    if extension:
        # On the spatially flat slice, match k/(aH)=exp(-10).
        s10=post.sol(10)
        def endpoint(xy):
            x,y,v,w=xy
            rr=hypot(x,y)
            st=atan2(y,x),(x*v+y*w)/rr**3,(x*w-y*v)/rr,0.
            zf=solve(late,[log(rr),log(R)],st,max_step=.09)
            return zf.y[[3,0],-1]
        def diff(step):
            Jac=np.array([(endpoint(s10+e)-endpoint(s10-e))/(2*step) for e in np.eye(4)*step]).T
            check=Jac@np.array(dynamics(10,s10))
            assert np.max(abs(check-[-1.,0.]))<2e-5
            data=[]
            for k,state in long.items():
                tr=state.reshape(2,4)[:,[0,2,1,3]].T.copy()
                tr[2:]*=-exp(-10)
                if k:
                    # Bound the time discrepancy by advancing on the same local background.
                    X,Y,h1,j1=post.sol(10+k)
                    def local(n,mode):
                        X,Y=post.sol(n)[:2]
                        aa,ab,bb=force(X,Y,True)
                        return np.r_[mode[2:],3*(np.array([[aa,ab],[ab,bb]])@mode[:2]-mode[2:])]
                    tr=np.column_stack([solve(local,[10+k,10],col).y[:,-1] for col in tr.T])
                v=Jac@tr*H/(2*pi*a)
                aa,bb=np.sum(abs(v)**2,axis=1)
                data.append([aa*1.e9,sqrt(bb),np.vdot(v[0],v[1]).real/sqrt(aa*bb)])
            return [*check,*data[0],1+log(data[1][0]/data[2][0])/.1]
        d1=diff(.0001);d2=diff(.000025)
        assert max(abs(np.array(d1)-d2))<2e-5
        return [*row,*d2,theta]
    ok=int(abs(N-32.9404)<.1 and abs(As/2.1e-9-1)<.01 and abs(ns-.965)<.001)
    return [*row,pre.t[-1],P[0],N,As*1e9,ns,iso/As,theta,ang/R,ok]
if __name__=='__main__':
    from multiprocessing import Pool
    trials=[(x,d,c,1,130) for x in [.01,.1,1.] for d,c in [(0,0),(nat,0),(nat,1)]]
    trials+=[(.1,nat,0,t,130) for t in [.995,1.005]]
    trials+=[(.1,nat,0,1,350),(.01,nat,1,1,350)]
    print('seed d cut tilt K Npre xp N As*1e9 ns entropyOverAdiabatic theta_f thetaDot/H0 pass')
    with Pool(3) as pool:
        data=pool.map(calc,trials)
    for v in data:print(*['%.9g'%x for x in v])
    for i,k in [(4,-2),(2,-1)]:
        assert np.max(abs(np.array(data[i][7:10])-data[k][7:10]))<.0002
