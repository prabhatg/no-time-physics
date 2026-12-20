"""Direct thermal trace and independent ring and cube time propagation."""
from math import comb,log
import numpy as np
from scipy.stats import binom,poisson
L,N=64,512
k=np.arange(N+1)
p=np.minimum(1.,4/(1+k))
w=binom.pmf(k,N,1/L)
A=w@p
V=w@(p*(1-p))
d=w@((p-A)*(k-8))/(8*(1-1/L))
B=.04
def matrix(D):
    u=1/(1+np.exp(D))
    z=(p-u)/(1-2*u)
    z[:4]=1
    r=np.sqrt(z*(1-z))
    P=np.empty((N+1,2,2))
    P[:,0,0]=z
    P[:,1,1]=1-z
    P[:4,1,1]=1
    P[:,0,1]=P[:,1,0]=r
    assert abs(P@P-P).max()<1.e-12
    return P,u
def params(D):
    P,u=matrix(D)
    R=w@(P[:,0,1]**2)
    return 2*D*(1-2*u)*R,V-R+2*(1-2*u)*R/D
def partition(D,h,n,a):
    # condition independent Poisson sites on the total; use exact-degree convolutions
    P,u=matrix(D)
    pr=poisson.pmf(k,8)
    def site(e):
        H=np.diag([0.,D])+e*P
        trace=np.exp(-np.linalg.eigvalsh(H)).sum(axis=1)
        v=pr*trace*(1-u)*np.exp(e*(A-a*(k-8))-B*e*e/2)
        for _ in range(5):v=np.convolve(v,v)[:N+1]
        return v
    v=site(h)
    x=site(h*(-1)**n)
    Z=v@x[::-1]
    num=(k*v)@x[::-1]
    return np.array([-log(Z)/L,num/Z])
def direct():
    for D in [6,48]:
        W,H=params(D)
        for n,C in enumerate([.004262957961396877,.029592161996793303]):
            for a in [0,-2*d]:
                h=.002
                q=[partition(D,h*x,n,a) for x in range(-2,3)]
                M=np.array([-1,16,-30,16,-1])@np.array(q)[:,0]/(12*h*h)
                slope=np.array([1,-8,0,8,-1])@np.array(q)[:,1]/(12*h)
                goal=B-H-C
                target=-256*n*(d+a)
                print('trace D n a M goal flux goal',D,n,'%.8f %.9f %.9f %.9f %.9f'%(a,M,goal,slope,target))
                assert abs(M-goal)<1e-7 and abs(slope-target)<1e-7
def coeff():
    # forward differences in extended precision, negligible high terms checked at t=0
    x=np.minimum(1,np.longdouble(4)/(1+k))
    z=[0.]
    for j in range(1,49):
        x=np.diff(x)
        y=binom.pmf(k[:len(x)],N-j,1/L)@x
        z.append(float(y**2*float(comb(N,j)/L**j)))
    return np.array(z)
def motion():
    W,H=params(24)
    b=coeff()
    for shape in [(64,),(4,4,4)]:
        dim=len(shape)
        r=np.arange(64).reshape(shape)
        T=np.eye(64)*.5
        for axis in range(dim):
            for s in [-1,1]:
                T[np.arange(64),np.roll(r,s,axis=axis).ravel()]+=1/(4*dim)
        x=np.indices(shape).reshape(dim,-1)
        print('shape',shape,'gap 24 W chi',W,H)
        modes=np.array([np.ones(64),np.cos(2*np.pi*x[0]/shape[0]),(-1.)**x.sum(0)])
        def C(t):
            kernel=np.linalg.matrix_power(T,t)[0]-1/64
            return modes@np.polynomial.polynomial.polyval(kernel,b)
        values=C(0)
        assert abs(values-[.004262957961396877]+np.array([0,-.025329204035396426,-.025329204035396426])).max()<1e-10
        times=[0,1,16,64,256,1024,4096]
        def M(t):return B-H-values+C(t)
        for i in [1,2]:
            t=1
            while M(t)[i]>=0 and t<4096:t+=1
            print('switch',i,t)
            assert M(t-1)[i]>0>M(t)[i]
            times.extend([t-1,t])
        for t in sorted(set(times)):
            print(t,*['%.11f'%v for v in M(t)])
    y=np.array([.004262957961396877,.029592161996793303])
    target=y+H
    for name,v,penalty in [('dust',0*y,0),('Gorsky',y,2),('thermal',target,2),('Gorsky+local',target,4)]:
        amp=0 if not v.any() else v@target/(v@v)
        print('synthetic',name,'amp %.9f penalized %.8g'%(amp,penalty+np.sum(((amp*v-target)/.001)**2)))
if __name__=='__main__':
    direct()
    motion()
