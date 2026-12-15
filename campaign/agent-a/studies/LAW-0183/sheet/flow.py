import numpy as np
from scipy.integrate import solve_ivp, quad
from numpy import pi,sqrt
def calc(n,G,H,v0):
    u,w=np.polynomial.legendre.leggauss(n)
    u=(u+1)/2;w=w/2
    K=G/(4*pi);k=1/(16*K)
    def flow(l,y):
        v=y[0]
        C=1 if not H else 1/np.tanh(H*np.exp(-l))
        def f(z):
            return z/sqrt(1+2*k*C*z+(k*z)**2)
        z=v/sqrt(1+(v*v-1)*u*u)
        a=v*w@(f(1/z)+(3*u*u-2)*f(z))/(pi*G)
        return [a]
    # Independent angular derivation from projected gamma contractions
    for c in [1.,10.,1000.]:
        v=v0
        def proj(t):
            r=sqrt(1-t*t)
            x=np.array([t,v*r,0])
            d=x@x
            b=np.eye(3)/d-2*np.outer(x,x)/d**2
            total=0
            for a,z in zip(([0,0,v],[r,-v*t,0],x),(sqrt(d),1/sqrt(d),1)):
                a=np.array(a);m=2*np.outer(a,a)-a@a*np.eye(3)
                total+=np.diag(m@b)@[1,-.5,-.5]/sqrt(1+2*k*c*z+(k*z)**2)
            return total
        z=v/sqrt(1+(v*v-1)*u*u)
        def h(z):return z/sqrt(1+2*k*c*z+(k*z)**2)
        assert abs(w@(h(1/z)+(3*u*u-2)*h(z))-quad(proj,0,1)[0])<1e-11
    def stop(l,y):return 1/y[0]-1-(1/v0-1)/10
    res=solve_ivp(flow,[0,100 if H else 1100],[v0],rtol=1e-12,atol=1e-14,events=stop,dense_output=True,method='DOP853')
    assert res.success
    return np.r_[flow(0,[v0]),res.sol([np.log(10),np.log(128),20,80,100])[0],
                 res.t_events[0][0] if len(res.t_events[0]) else -1, G+pi/(4*v0)]
print('4piK H(0=single) initial dv/dl v(log10) v(log128) v20 v80 v100 log10x(-1 if missed) isolated static inverse at initial speed')
for G in [53.55,54.93,137.036]:
    for H in [0,8,32]:
        for v0 in [.8,1/1.24,1.2]:
            a=calc(32,G,H,v0)
            b=calc(64,G,H,v0)
            assert max(abs(a-b))<2e-8 and (a[0]>0)==(v0<1)
            print(G,H,*(f'{i:.10g}' for i in [v0,*b]))
