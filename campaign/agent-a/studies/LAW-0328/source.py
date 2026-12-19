"""Dimensionless radius u. Time units use the parent mass."""
import numpy as np
from scipy.integrate import solve_ivp
from flint import arb,ctx
pi=np.pi
C=.2;R=10.;alpha=.05
def fields(u,c=C):
    f=1-c*u*u
    a=alpha*(1-u*u)/2
    A=c*u/(2*f)
    b=3*A*a
    I=3*alpha/8*((1-u*u)+(1-c)/c*np.log((1-c)/f))
    mid=np.sqrt(1-c)*((1-c)/f)**.25*np.exp(-I)
    return f,a,A,b,I,mid
def tang(u,x,c=C):
    f,a,A,b,_,_=fields(u,c)
    return u*A/2+(a+u*(-alpha*u+a*A+b)/2)*(1-x)+u*a*b*(x*x-x)
def lapse(u,T):
    f,a,A,b,I,mid=fields(u)
    return mid/(np.cosh(I)-np.sinh(I)*np.cos(T))
def cosloc(u,T):
    I=fields(u)[4]
    return (np.cos(T)-np.tanh(I))/(1-np.tanh(I)*np.cos(T))
def rhs(u,t,delta=0.,D=0.):
    b=fields(u)[3]
    return D*t-b*(np.sin(t)+delta/2*np.sin(2*t))
def iv(fun,y0,end=0.,start=1.):
    s=solve_ivp(fun,(start,end),np.atleast_1d(y0),method='DOP853',dense_output=True,atol=1e-13,rtol=2e-13)
    assert s.success
    return s.sol
def test():
    T=np.arange(128)*2*pi/128
    u=np.linspace(0,1,201)[:,None]
    def sys(x,y):
        th,N=np.split(y,2)
        _,_,A,b,_,_=fields(x)
        return np.r_[rhs(x,th),N*(A+b*(1-np.cos(th)))]
    y=iv(sys,np.r_[T,T*0+np.sqrt(1-C)])(u[:,0]).T
    th,N=np.split(y,2,axis=1)
    assert abs(np.cos(th)-cosloc(u,T)).max()<1e-10
    err=abs(N-lapse(u,T)).max()
    assert err<1e-10
    f,a,A,b,I,mid=fields(u)
    assert abs(N.mean(1)-mid[:,0]).max()<1e-10
    def pressure(z):return fields(z)[1]*(1-cosloc(z,T))
    step=1e-5
    pr=pressure(u);dp=(pressure(u+step)-pressure(u-step))/(2*step)
    target=pr+u/2*(dp+(1+pr)*(A+b*(1-np.cos(th))))
    res=abs(target-tang(u,np.cos(th))).max()
    assert res<1e-7
    print('center max min mean ratio',N[0].max(),N[0].min(),N[0].mean(),N[0].min()/N[0].max())
    print('N error, TOV error, pT range',err,res,target.min(),target.max())
    np.savetxt('sphere.dat',np.c_[u,mid,N[:,::16],pr[:,::16],target[:,::16]],fmt='%.13g')
    for c in [.2,.1,.02]:
        _,a,A,b,I,mid=fields(u,c)
        z=tang(u,np.cos(T),c)
        print('C pressure extrema, center I and gap factor',c,z.min(),z.max(),I[0,0],np.sqrt(1-c)/mid[0,0])
    u=.6
    f,a,A,b,I,mid=fields(u)
    for name,L in [('flat',A+b),('error',.001),('tuned',0)]:
        def t(n):return tang(u,0)+u*a/2*L*(pi/2+2*pi*n)
        fail=int(np.floor(((1-tang(u,0))*2/(u*a*L)-pi/2)/(2*pi)))+1 if L else -1
        if L:assert t(fail-1)<=1<t(fail)
        print(name,'local quarter witness index and stress',fail,t(fail))
    ctx.prec=160
    c=arb(1)/5;al=arb(1)/20
    i=3*al/8*(1+(1-c)/c*(1-c).log())
    n=((1-c)**3).sqrt().sqrt()*(-i).exp()
    x=arb(3)/5;k=al*(1-x*x)/2
    h=x*k*3*c*x*k/(4*(1-c*x*x))
    for name,q in [('I',i),('Nmid',n),('low',n*(-i).exp()),('high',n*i.exp()),('harmonic',h)]:
        assert q>0 and q.rad()<arb('1e-42')
        print(name,q.str(18))
if __name__=='__main__':test()
