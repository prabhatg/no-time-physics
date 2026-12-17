from math import sqrt,pi,exp
import numpy as np
from scipy.integrate import solve_ivp
f=sqrt(.938272*2.435e18);W=1555850**2/f
H0=f/(sqrt(3)*2.435e18)
def test(n,k=.021,amp=1,tol=1e-13):
    L=2*pi/k;dx=L/n
    phase=2*pi*np.arange(n)/n
    delta=amp*sqrt(2)*W*k/(2*pi*f)
    x0=.001
    y0=np.r_[x0+delta*np.cos(phase),2*x0**2+delta*k*np.sin(phase),0.,0.]
    def energy(y):
        x,v,a=y[:n],y[n:2*n],exp(y[-2])
        grad=(np.roll(x,-1)-x)/(dx*a)
        q=v@v/n;r=grad@grad/n
        return .5*(q+r)+np.mean((1-x**4)**2),3*q+r
    def rhs(t,y):
        x,v,N=y[:n],y[n:2*n],y[-2]
        E,w=energy(y);H=H0*sqrt(E)
        return np.r_[v,8*x**3*(1-x**4)-3*H*v+(np.roll(x,-1)+np.roll(x,1)-2*x)*exp(-2*N)/dx**2,H,H*w]
    grid=np.r_[np.arange(495,501,.1),np.arange(501,621,.25)]
    s=solve_ivp(rhs,[0,621],y0,method='DOP853',rtol=tol,atol=.001*tol,t_eval=grid)
    assert s.success
    x=s.y[:n]
    err=max(abs(energy(y)[0]+y[-1]-energy(y0)[0]) for y in s.y.T)
    ratio=x.std(axis=0)/ref
    def first(z):return grid[np.argmax(z)]-499.75 if z.any() else -1.
    print(n,k,amp,tol,*['%.8g'%z for z in (err,first(ratio>.1),first(np.min(x,axis=0)<0),
          x[:,-1].min(),x[:,-1].mean(),x[:,-1].max(),x[:,-1].std(),np.mean(x[:,-1]<0),s.y[-1,-1])],flush=True)
    assert err<1e-10
    return x.mean(axis=0)
print('N k amp rtol err flag zero low mean high rms fracNeg work')
ref=1.
ref=test(32,amp=0)
for n in [64,128,256,512]:test(n)
test(256,tol=4e-14)
for a in [.01,.1]:test(128,amp=a)
