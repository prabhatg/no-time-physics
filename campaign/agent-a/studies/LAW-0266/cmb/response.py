"""Exploratory Higgs trace launch. Match in Cartesian coordinates, then integrate fall in log radius."""
import os
sys_path=os.path.join(os.path.dirname(__file__),"../heat")
import sys
sys.path.insert(0,sys_path)
from test import evolve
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
def calc(row,extension=True):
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
    if extension:
        def endpoint(xy):
            x,y,v,w=xy
            rr=hypot(x,y)
            st=atan2(y,x),(x*v+y*w)/rr**3,(x*w-y*v)/rr,0.
            zf=solve(late,[log(rr),log(R)],st,max_step=.09)
            T,P,W,E=zf.y[:,-1]
            density=D*(1-cos(T))*rel+rel*((P*R**2)**2+W**2)/6
            return np.array([E,T,log(density)])
    return pre,post,force,dynamics,solve,endpoint

def out(*vals):print(*['%.9g'%v if type(v)!=str else v for v in vals])
def analysis(args):
    K,var,h,step,d,seed=args
    pre,post,force,dynamics,solve,endpoint=calc((seed,d,0,1.,K))
    stop=10.
    def center(n):return (pre.sol(pre.t[-1]+n) if n<0 else post.sol(n))
    def mode(bg,k,xend):
        def rhs(x,state):
            X,Y=bg(k-log(x))[:2]
            aa,ab,bb=force(X,Y,True)
            l,lp,m,mp,o,op,p,pp=state
            A=3*aa/x**2-1;B1=3*ab/x**2;E=3*bb/x**2-1
            return lp,2*lp/x+A*l+B1*m,mp,2*mp/x+E*m+B1*l,op,2*op/x+A*o+B1*p,pp,2*pp/x+E*p+B1*o
        init=[1-1j*K,K,0,0,0,0,1-1j*K,K]
        obj=solve(rhs,[K,xend],init,dense_output=True)
        def mat(n):
            x=exp(k-n)
            mat=obj.sol(x).reshape(2,4)[:,[0,2,1,3]].T.copy()
            mat[2:]*=-x
            return mat*H/(2*pi*a)
        return mat
    N,theta,lR=endpoint(center(stop))
    B=brentq(lambda B:evolve(B,1,.01,lR)[0]+stop+N-33.0203971,0,1)
    d0=sqrt(-log(1-B))-var*cos(theta)
    def F(z):
        n,t,_=endpoint(z)
        G=1-exp(-(d0+var*cos(t))**2)
        # fixed arrival density in the burst transfer
        return np.array([n+evolve(G,1,.01,lR)[0],t])
    def Jac(s):
        return np.array([(F(s+e)-F(s-e))/(2*step) for e in np.eye(4)*step]).T
    J=Jac(center(stop))
    def powk(k):
        mat=mode(center,k,exp(k-stop))(stop)
        v=J@mat
        P=np.sum(abs(v)**2,axis=1)
        return P[0],sqrt(P[1]),np.vdot(v[0],v[1]).real/sqrt(P[1]*P[0]),mat
    def direction(m,z):
        return np.real(m@z.conj())/(np.vdot(z,z).real)
    A0,sig,corr,raw=powk(0.)
    Aup=powk(h)[0];Adown=powk(-h)[0]
    tilt=1+log(Aup/Adown)/(2*h)
    running=(log(Aup/A0)+log(Adown/A0))/h**2
    kl=-10.
    tl=mode(center,kl,exp(kl-stop))
    z=J[0]@tl(stop)
    n0=-log(K)
    offset=direction(tl(n0),z)
    def shift(delta):
        bg=solve(dynamics,[n0,stop],center(n0)+delta*offset,dense_output=True,max_step=.1)
        mat=mode(bg.sol,0.,exp(-stop))(stop)
        u=Jac(bg.sol(stop))[0]@mat
        return log(np.vdot(u,u).real)
    w=step*4
    fNL=(5/12)*(shift(w)-shift(-w))/(2*w)
    # Gaussian response of the same short modes on the n=10 flat slice, omitting earlier transfer
    longdir=direction(tl(stop),z)
    shortdir=direction(raw,J[0]@raw)
    postdir=center(stop)
    late=0.
    for x in (1,-1):
        for y in (1,-1):
            late+=x*y*F(postdir+w*(x*longdir+y*shortdir))[0]
    late*=5/(6*4*w*w)
    return [*args,theta,A0*1e9,sig,corr,tilt,running,fNL,late,5/12*(1-tilt)]
if __name__=='__main__':
    from multiprocessing import Pool
    trials=[(K,v,h,t,nat,.1) for v in (0,20) for K,h,t in [(130,.1,.002),(130,.05,.001),(350,.05,.001),(350,.025,.001)]]
    trials.append((130,0,.05,.001,0.,.1))
    with Pool(3) as p:
        print('K spurion step_k step_J d seed theta As1e9 sigma corr ns running squeezed lateGauss consistency')
        for r in p.imap(analysis,trials):
            out(*r)
