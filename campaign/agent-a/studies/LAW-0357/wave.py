"""1+1 plane slice of the local proposal. Real neutral subsector of charged fields."""
import numpy as np
from decay import q,p0,eta
from math import pi
def test(n,k):
    h=1/n;dt=h/2;z=np.arange(-6*n,6*n)*h
    # Real A=a/sqrt(2), B=b/sqrt(2). Smooth, compact, nonstationary data.
    y=np.zeros((len(z),3));y[:,1]=.22*np.maximum(0.,1-z*z)**6
    vel=np.zeros_like(y)
    K=np.array([[1.,0,0],[0,1.,-k],[0.,-k,1+k*k]])
    inv=np.linalg.inv(K)
    def force(y):
        x,a,b=y.T
        # Only X in the small negative or tiny positive domain.
        R=np.exp(4*x)
        assert min(R)>.999 and max(R)<1.001
        p=np.ones_like(x);r=np.zeros_like(x)
        for m,d in enumerate([4*pi,-6*pi,8.,-1.],3):
            v=2*d*R**m/(m*(m+1)*(m+2))
            p-=v;r-=4*m*v
        # cap mass <= 2*pi*R*(R-1)^3, weighted by (R-1)^2 or 8(R-1)
        j=47-2*np.cos(a);G=np.log(j/45)
        u=a*a+b*b
        V=2*x*x+.5*(a-b)**2+q*p*G+.025*u*u
        grad=np.stack([4*x+q*r*G,a-b+q*p*2*np.sin(a)/j+.1*u*a,b-a+.1*u*b],axis=1)
        return V,grad
    def accel(y):
        V,g=force(y)
        return (np.roll(y,1,axis=0)+np.roll(y,-1,axis=0)-2*y)/h**2-g@inv
    def density(y,v):
        grad=(np.roll(y,-1,axis=0)-y)/h
        s=((grad@K)*grad).sum(axis=1)
        return .5*((v@K)*v).sum(axis=1)+.25*(s+np.roll(s,1))+force(y)[0]
    E0=h*sum(density(y,vel))
    def flux(y,v): # outward right, between sites
        d=(np.roll(y,-1,axis=0)-y)/h
        return -.5*((d@K)*(np.roll(v,-1,axis=0)+v)).sum(axis=1)
    interior=abs(z)<=2;idx=np.where(interior)[0]
    def out(y,v):
        j=flux(y,v)
        return j[idx[-1]]-j[idx[0]-1]
    # Sum with trapezoid rule, half kick integration.
    F=accel(y);total=0.;drift=0.;early=0.;front=0.;peak=0.
    for i in range(6*n):
        t=i*dt
        total+=dt*out(y,vel)/2
        vel+=dt*F/2;y+=dt*vel
        F=accel(y);vel+=dt*F/2
        total+=dt*out(y,vel)/2
        den=density(y,vel)
        drift=max(drift,abs(h*sum(den)/E0-1))
        early=max(early,np.max(abs(y[abs(z)>1+t+dt+.12])))
        front=max(front,max(abs(y[abs(z)>=2,1])))
        peak=max(peak,max(abs(y[:,0])))
    ratio=h*sum(den[~interior])/E0
    mismatch=abs(total/E0-ratio)
    return np.array([E0,drift,early,front,ratio,total/E0,mismatch,peak])
if __name__=='__main__':
    print('k n E0 relDrift earlyBeyond0.12 arrivalPeak outEnergyFrac outFluxFrac discrepancy maxInducedX')
    for k in [.25,1.]:
        for n in [24,48,96]:
            r=test(n,k)
            print(k,n,*('%.8g'%x if abs(x)>1e-13 else '0' for x in r))
            if n>24:assert r[1]<old[1]*.4 and r[2]<old[2] and r[6]<old[6]*.5
            old=r
        assert 0<r[-1]<.0002 and r[4]>.1 and r[1]<.001
