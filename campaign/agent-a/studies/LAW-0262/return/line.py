"""Independent homogeneous background and response. Canonical units (kY,Y')."""
from math import sqrt,pi,sin,exp
import numpy as np
from scipy.integrate import solve_ivp
H=sqrt(.938272/(3*2.435e18))
def test(tol):
    k=np.array([sqrt(8),135*.021]+[2*sin(135*pi/n)/(2*pi/.021/n) for n in (1024,2048)])
    def rhs(t,y):
        x,v,N=y[:3]
        h=H*sqrt((1-x**4)**2+v*v/2)
        F=8*x*x*(1-x**4)
        ret=np.empty_like(y)
        ret[:3]=[v,F*x-3*h*v,h]
        a,b=y[3:].reshape(2,2,len(k))
        ret[3:].reshape(2,2,len(k))[:]=[k*b,(F/k-k*exp(-2*N))*a-3*h*b]
        return ret
    def stop(t,y):return y[1]
    stop.direction=1;stop.terminal=True
    y0=np.r_[.001,2.e-6,0,np.repeat(np.eye(2).flatten(),len(k))]
    times=[499.75,549.75,599.75]
    s=solve_ivp(rhs,(0,622),y0,rtol=tol,atol=tol*1e-3,method='DOP853',events=stop,t_eval=times)
    assert s.status==1
    end=s.t_events[0][0]
    yend=s.y_events[0][0]
    print('tol end X N',tol,'%.8f %.9f %.10g'%(end,yend[0],yend[2]))
    for t,y in zip(times+[end],list(s.y.T)+[yend]):
        z=y[3:].reshape(2,2,len(k))
        for a,M in zip(k,z.transpose(2,0,1)):
            T=np.linalg.svd(M,compute_uv=False)**2
            J=np.linalg.det(M)
            assert abs(J*exp(3*y[2])-1)<2e-8 and T[0]<7.5
            print(*['%.9g'%v for v in [t-499.75,a,T[0],T[1],T.mean(),J/T.mean(),J*exp(3*y[2]),(T.mean()/J-1)/2,(T[0]-T[1])/(4*J)]])
    return np.r_[s.y[:,-1],np.linalg.svd(z.transpose(2,0,1),compute_uv=False).flatten()]
print('offset k maxPower minPower travellingPower contrast comovingDet nVac pairMag')
p=test(2e-11);q=test(5e-13)
print("fixedTimeAndTurningSingularError", "%.6g"%np.max(abs(p-q)))
assert np.max(abs(p-q))<.01
