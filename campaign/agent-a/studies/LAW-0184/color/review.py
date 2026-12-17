from controls import fmt
import numpy as np
from scipy.special import roots_legendre,expit
from scipy.integrate import solve_ivp
pi=np.pi
def flow(G0,r0,CA=3,CF=4/3,N=1):
    def beta(t,y):
        v,c,G=y;r=v/c
        P=4*r*r+3*r+1
        u=2*CF*(1-r)*P/(3*pi*G*r*(1+r)**2)
        z=N*(r-1/r)/(3*pi*G)
        return [v*u,c*z,N*(r+1/r)/(3*pi)-11*CA/(6*pi)]
    def stop(t,y):return y[2]-10
    stop.terminal=True
    y0=[r0,1.,G0]
    if CA:
        sol=solve_ivp(beta,[0,50],y0,rtol=1e-12,atol=1e-14,events=stop,method='DOP853')
        assert sol.success and abs(sol.y[2,-1]-10)<1.e-8
        return sol.t[-1]
    return beta
def run(r):
    stop=flow(54.93,r)
    for ca,cf,n in [(3,4/3,1),(0,1,1)]:
        # N = Nf*T_F for 2 fundamentals or 1 Abelian charge
        def beta(t,y):
            v,c,G=y;r=v/c
            g=3*pi*G
            return np.array([2*cf*c*(1-r)*(4*r*r+3*r+1)/(g*(1+r)**2),
                n*c*(r-1/r)/g,(n*(r+1/r)-11*ca/2)/(3*pi)])
        for t in [np.log(10),stop]:
            a,b=[solve_ivp(beta,[0,t],[r,1.,54.93],rtol=1e-11,atol=1e-13,method=m).y[:,-1]
                 for m in ['DOP853','RK45']]
            assert max(abs(a-b))<1e-8
            v,c,g=a
            print('SU3' if ca else 'U1',fmt([r,t,v,c,g,v/c]))
print('initial-r log-scale v c inverse-alpha final-r')
for r in [.8,1.,1.2]:run(r)
def thermal(a,H,n,Qmax):
    y,w=roots_legendre(n)
    p=Qmax*(1+y[:,None])/2
    w0=Qmax*w[:,None]/2
    W=w0*p*p/(2*pi*pi)
    E=np.sqrt(p*p+a*a)
    f=expit(-E)
    cv=4*np.sum(W*E*E*f*(1-f))
    chi=4*np.sum(W*f*(1-f))
    def D(q):
        p2=p*p+q*q+2*p*q*y
        u=np.sqrt(p2+a*a)
        z=(E*E+p*q*y)/(E*u)
        h=expit(-u)
        d=u-E
        same=np.divide(f-h,d,out=np.broadcast_to(f*(1-f),d.shape).copy(),where=abs(d)>1.e-8)
        return np.sum(W*w*((1+z)*same-(1-z)*(f+h)/(u+E)))
    assert abs(D(0)-chi)<1.e-11
    q=pi*16/H
    return np.array([cv+4*pi*pi/15,chi,D(q),D(.8*q)])
print('m/T H heat/T^3 susceptibility/T² DeltaPi/T² iso anis ratio error')
for a in [1.6,0]:
    for H in [16,8,32]:
        x=thermal(a,H,256,45)
        z=thermal(a,H,512,50)
        print(fmt([a,H,*z,z[3]/z[2],max(abs(x-z))]))
