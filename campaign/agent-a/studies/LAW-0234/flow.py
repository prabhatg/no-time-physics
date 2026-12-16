import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
p=.0086543123993
r=1-2*p
c=p/r
v0=1.003
x0=c*(v0**3-1)
eref=np.array([x0,v0**2*(x0+3*v0*(v0-1))])
span=np.log(2)/4
I=np.eye(8)
J=np.block([[np.zeros((4,4)),np.eye(4)],[-np.eye(4),np.zeros((4,4))]])
def mix(scale):
    if scale==50:return np.array([5.,27.])*50/32
    return scale*eref
def bg(t,scale):
    B=np.exp(t)
    load=mix(scale)/B**4
    y=(1+load/3)**.25
    for i in range(10):
        x=c*(np.sum(y**3)-2)
        j=6*y-3+2*load/y**3
        b=3*c*y*y/j
        z=x+3*y*(y-1)-load/y**2
        y=y-(z-b@z/(1+b.sum()))/j
    x=c*(np.sum(y**3)-2)
    P=load/y**2
    j=6*y-3+2*P/y
    b=3*c*y*y/j
    xp=-4*(b@P)/(1+b.sum())
    n=y+(-4*P-xp)/j
    H=np.sqrt(x/3)
    assert min(y.real)>0 and min(n.real)>0
    assert np.max(abs(x+3*y*(y-1)-P)/(1+P.real))<1.e-12
    return B,H,xp/6,y,n,p*load/y**4
def matrix(t,scale,k):
    B,H,Ht,Y,N,Rho=bg(t,scale)
    e=np.eye(18)
    ac,bc=e[16:]
    T=np.zeros((18,18),dtype=np.result_type(t,float))
    def add(c,x,y):
        T[:]+=c*np.outer(x,y)
    add(-3*r*B**3*H**2,ac,ac)
    add(-2*r*B**3*H,ac,bc)
    for i,(y,n,rho) in enumerate(zip(Y,N,Rho)):
        a=y*B
        F=H/y
        L=n*F
        Ft=Ht/y-H**2*(n-y)/y**2
        D,U,X=e[6+i],e[8+i],e[10+i]
        dD,dU,dX=e[i],e[i+2],e[i+4]
        A,b=e[12+i]+dX/n,e[14+i]
        P=F*X
        dP=F*dX+Ft*X
        V=3*P+D
        w=dP-L*A
        h=-p*a**3/n
        add(3*h,w,w)
        add(2*h,w,dD-b)
        add(2*L*h,3*dP+dD,V)
        add(3*L**2*h/2,V,V)
        add(-3*L**2*h,A,V)
        add(p*n*a*k*k,P,P+2*A)
        W=(dU+dX-L*(X+U))/n
        d=n*a**3*rho/3
        add(6*d,W-A,W-A)
        add(d,4*W-3*A,V)
        add(d/2,V,V)
        add(4*d/n,b,X+U)
        add(-2*d*k*k/a**2,X+U,X+U)
        g=-p*n*a**3
        add(g/n,V,ac+V/2)
        add(g/y,2*P,A+P)
        add(2*g/y,2*P+D,A+P+D/2)
        add(-3*g,V,A+V/2)
        add(p*a**3*B**2/(2*(1+n/y)*k*k),b-bc,b-bc)
    T=(T+T.T)/2
    return T
def flow(t,scale,k,extra=False):
    h=1.e-20
    B,H,Ht,y,n,rho=bg(t,scale)
    M=matrix(t+1j*h,scale,k)
    T=M.real.copy()
    assert np.max(abs(T[4:6, np.r_[0:6,12:18]])) < 1.e-9
    T[:4,10:12]-=T[4:6,6:10].T
    T[10:12,:4]=T[:4,10:12].T
    T[10:12,6:12]-=H*M.imag[4:6,6:12]/h
    T[6:10,10:12]=T[10:12,6:10].T
    T/=p
    ix=np.r_[0:4,10:18]
    C=T[np.ix_(ix,ix)]
    W=T[ix,6:10]
    rhs=-W@I[:4]
    rhs[:4]+=I[4:]
    Z=np.linalg.solve(C,rhs)
    A=np.vstack((Z[:4],T[6:10,6:10]@I[:4]+W.T@Z))/H
    if not extra:return A
    X,alpha,b=Z[4:6],Z[6:8],Z[8:10]
    F=H/y
    g=(Z[:2]-b)/n[:,None]
    Delta=4*(Z[2:4]/n[:,None]-alpha)
    Ric=-I[:2]/y[:,None]
    Weyl=F[:,None]*(g+((k/(B*y))**2)[:,None]*X)-Ric/2
    obs=np.vstack((Delta,Ric,Weyl))
    return A,obs,Z,g,np.linalg.slogdet(C[4:,4:])[0],C
def run(scale,k,start=-span,stop=span,tol=1e-10,initial=I):
    def fun(t,v):return (flow(t,scale,k)@v.reshape(initial.shape)).ravel()
    sol=solve_ivp(fun,(start,stop),initial.ravel(),rtol=tol,atol=tol*.001,method='DOP853',dense_output=True)
    if not sol.success:raise ValueError(sol.message)
    return lambda t:sol.sol(t).reshape(initial.shape)
def init(scale,k,start=-span):
    o=flow(start,scale,k,True)[1]
    return np.linalg.solve(np.vstack((I[:4],o[:2],o[4:])),I[:,4:6])
def kine(t,scale,k):
    return np.linalg.eigvalsh(flow(t,scale,k)[:4,4:])[0]
def pole(scale):return brentq(lambda k:kine(0.,scale,k),.001,2.)
