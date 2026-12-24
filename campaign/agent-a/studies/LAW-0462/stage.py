"""Angular sliding nodes. All charges use the same normalization as #979."""
import numpy as np
from scipy.integrate import solve_ivp
pi=np.pi
def out(*a): print(*(f'{x:.9g}' if isinstance(x,(float,np.floating)) else x for x in a))
def D(y): return (np.roll(y,-1)-np.roll(y,1))/2
def K(y): return 4*y-np.roll(y,1)-np.roll(y,-1)
def L(y): return K(y)-2*y
id4=np.eye(4)
d=np.stack([D(a) for a in id4],1)
def forces(y,X):
    R=id4+np.sin(X[:,None])*d+(1-np.cos(X[:,None]))*(d@d)
    w=R@y
    return R.T@(w**3),-w**3*(R@D(y)),np.sum(w**4)/4
def init(alpha): return np.cos(np.arange(4)*pi/2+alpha)
def discrete(alpha,g,I,n=6):
    y=init(alpha)
    x=y/2
    a=X=np.zeros(4)
    m=I/4
    def obs():
        P=2*m*sum(X-a)
        Q=P-2*y@D(x)
        E=2*((y-x)@(y-x)+m*(X-a)@(X-a))+.5*(x@K(y)+.5*a@L(X))+g*(forces(x,a)[2]+forces(y,X)[2])/2
        return P,Q,E
    _,q,e=obs()
    err=0.
    for _ in range(n):
        h,f,_=forces(y,X)
        x,y=y,2*y-x-.25*(K(y)+g*h)
        a,X=X,2*X-a+.25*(g*f-.5*L(X))/m
        P,Q,E=obs()
        err=max(err,abs(E-e))
        assert abs(Q-q)<5e-12
    return P,err
def continuous(alpha,g,I,tol):
    m=I/4
    scale=(pi/3)**2
    def rhs(t,r):
        y,X,v,V=r.reshape(4,4)
        h,f,_=forces(y,X)
        return np.r_[v,V,-scale*K(y)-g*h,(g*f-.5*L(X))/m]
    sol=solve_ivp(rhs,(0,3),np.r_[init(alpha),np.zeros(12)],rtol=tol,atol=tol/100,method='DOP853',t_eval=np.linspace(0,3,101))
    assert sol.success
    H=[];Q=[]
    for row in sol.y.T:
        y,X,v,V=row.reshape(4,4)
        P=m*sum(V)
        Q.append(P-v@D(y))
        H.append(.5*(v@v+m*(V@V)+scale*y@K(y)+.5*X@L(X))+g*forces(y,X)[2])
    return P,max(abs(np.array(Q))),np.ptp(H),.5*m*(V@V)+.5*.5*X@L(X)
if __name__=="__main__":
    out('I alpha/pi coupling discrete_P/g fixed_E_drift ODE_P/g CM_energy total_node_energy')
    for I in (1,4):
        for a in [pi/8,-pi/8,pi/16,0]:
            for g in [.04,.01,.001]:
                p,err=discrete(a,g,I)
                pm,_=discrete(a,-g,I)
                assert abs((p-pm)/(2*g)-9/16*np.sin(4*a))<3*g**2
                P,q,h,W=continuous(a,g,I,2e-12)
                p0,q0,h0,_=continuous(a,g,I,2e-9)
                assert max(h,q)<2e-10 and abs(P-p0)<1e-8 and W>=P**2/(2*I)-1e-14
                if a==0: assert abs(P)+abs(p)<1e-14
                if a and g==.001:assert abs(P/g-9/16*np.sin(4*a))<.002
                if a:out(I,a/pi,g,p/g,err,P/g,P**2/(2*I),W)
    out('101 times per solve. energy range and charge error below 2e-10. null below 1e-14')
    rng=np.random.default_rng(462)
    for _ in range(100):
        y,X=rng.normal(size=(2,4))
        h,f,_=forces(y,X)
        assert abs(sum(f)+h@D(y))<1e-12
    k=2*pi*np.fft.fftfreq(8)
    k[4]=0
    t=np.arange(8)*pi/4
    def torque(b,m):
        y=np.cos(t+3*pi/16)+b*np.cos(3*t+pi/16)
        return -(y**3)@np.fft.ifft(1j*m*np.fft.fft(y)).real
    for b in (.1,.04,.01):
        for name,m,target in [('node',np.sin(k),np.sqrt(2)),('grating',2*k/pi,0.)]:
            test=(torque(b,m)-torque(-b,m))/(2*b)
            assert abs(test-target)<1e-12
            out('odd torque',b,name,round(test,9)+0.)
