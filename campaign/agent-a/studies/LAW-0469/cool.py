"""Thermal fixed-charge profiles and two-way hazards. T in GeV."""
from states import *
from scipy.linalg import solve_banded
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from scipy.special import k1,logsumexp
from math import log,exp
mu=.93956542194/2.4
v=131.7/(2*sqrt(12))
unit=v*v/mu
rho=v/mu
H1=1.66*sqrt(75)/1.22e19
def temp(T,model='common'):
    def tadpole(m):
        if T==0:return 0
        t=m*mu/T*np.arange(1,401)
        return 6/pi**2*sum(t*k1(t)/np.arange(1,401)**2)
    y=T**2/(12*v*v)
    a,b={'common':(y,y),'neutral':(0.,y),'cold':(0.,0.)}.get(model,(None,None))
    if model=='massive':a,b=y*tadpole(sqrt(1.5)),y*tadpole(1)
    return 1.5-8*a-b+36*a*a,1-9*a,1+b-2*a
def step(q,r,U,pars):
    h=r[0]
    m,d,l=pars
    u,z,w=U
    n=len(r)
    k=1/h**2
    M=np.zeros((5,2*n))
    M[0,2:]=M[4,:-2]=-k
    for _ in range(32):
        a,b=(u/r)**2,(z/r)**2
        F=m-2*d*a+1.5*a*a-b-w*w
        S=l-a+b/3
        def D(x):return k*(2*x-np.r_[0,x[:-1]]-np.r_[x[1:],0])
        g=np.stack((D(u)+u*F,D(z)+z*S),axis=1).ravel()
        c=q/(4*pi*h)-w*(u@u)
        if max(np.max(abs(g)),abs(c))<1e-9:break
        M[2,::2]=2*k+F-4*d*a+6*a*a
        M[2,1::2]=2*k+S+2*b/3
        M[1,1::2]=M[3,::2]=-2*u*z/r**2
        p=np.zeros_like(g)
        p[::2]=-2*w*u
        x,y=solve_banded((2,2),M,np.array([g,p]).T).T
        dw=(c-p@x)/(u@u+p@y)
        inc=-x-y*dw
        u,z,w=u+inc[::2],z+inc[1::2],w+dw
    else:raise ValueError((q,pars,c,max(abs(g))))
    E=2*pi*h*(u@D(u)+z@D(z)+sum(u*u*(m-d*a+.5*a*a)+z*z*(l-a+b/6)))+.5*w*q
    return (u,z,w),E
def lam(r,u,s):
    return eigh_tridiagonal(2/r[0]**2+s-(u/r)**2,-np.ones(len(u)-1)/r[0]**2,select='i',select_range=(0,0),eigvals_only=True)[0]
@lru_cache(None)
def curves(q,h=.08,L=32,N=40,model='common',back=True):
    tags='ACB' if back else 'AC'
    r=state(q,'A',h,L)[0]
    states=[state(q,k,h,L)[1:4] for k in tags]
    rows=[]
    for T in np.linspace(0,4,N+1):
        pars=temp(T,model)
        items=[step(q,r,Y,pars) for Y in states]
        states,E=zip(*items)
        A,C=states[:2]
        assert C[1].max()>.01 and C[1].min()>-1e-6 and E[1]>E[0],(q,T,E)
        if back:assert E[1]>E[2] and states[2][1].max()>C[1].max(),(q,T,E)
        rows.append([T,E[1]-E[0],E[1]-E[-1],lam(r,A[0],pars[2]),A[2],states[-1][2]])
    return np.array(rows).T
def sweep(tab,n=2048,lower=.05,upper=4.,factor=1.):
    t,a,b=tab[:3]
    dx=log(upper/lower)/n
    T=upper*np.exp(-dx*(np.arange(n)+.5))
    def hazard(D,mult):
        return np.log(dx*factor*mult*mu/(2*pi*H1*T*T))-unit*CubicSpline(t,D)(T)/T
    F=hazard(a,2)
    if b.max()==0:return logsumexp(F)
    R=hazard(b,1)
    H=np.logaddexp(F,R)
    A=np.exp(H)
    surv=np.exp(-np.cumsum(A[::-1])[::-1])
    post=np.r_[surv[1:],1.]
    born=-np.expm1(-A)*post
    ba=born@np.exp(F-H)
    ab=born@np.exp(R-H)
    assert abs(ba+ab+surv[0]-1)<1e-8
    return logsumexp(F),logsumexp(R),ba,ab,surv[0]
def optimum(tab):
    t,a,b,l=tab[:4]
    D=CubicSpline(t,a)
    res=minimize_scalar(lambda T:unit*D(T)/T,bounds=(.05,4.),method='bounded')
    return res.x,res.fun,sqrt(CubicSpline(t,l)(res.x)/l[0])
if __name__=='__main__':
    for q in [3000,10000,12000,12375,13000,14000]:
        tab=curves(q)
        out(q,'Tstar Xmin ratio lnF lnR P(B|A) P(A|B) memory',*optimum(tab),*sweep(tab))
        out('cold and hot forward reverse barriers',*tab[1:3,0],*tab[1:3,-1])
