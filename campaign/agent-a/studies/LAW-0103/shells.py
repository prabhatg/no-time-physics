"""Two charged domain walls and a retarded light link. Length units with G=c=1."""
import numpy as np,csv
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
k=.006
def f(v,r):
    m,b=v
    return 1-2*m/r-b*r*r
def df(v,r):
    m,b=v
    return 2*m/r**2-2*b*r
def outside(inner,b,r,u):
    m,c=inner
    return (m+(c-b)*r**3/2+k*r*r*(np.sqrt(u*u+f(inner,r))-k*r/2),b)

class Wall:
    def __init__(self,i,o,r,u,mid,tilt):
        self.i,self.o,self.m=i,o,mid
        self.tilt=tilt
        def eq(s,y):
            r,u,tau=y
            b=np.sqrt(u*u+f(mid,r))
            td=b/f(mid,r)+tilt*u
            return np.array([u,self.acc(r),1.])/td
        def stop(s,y):return min(f(i,y[0]),f(o,y[0]),self.beta(y[0])-k*y[0])-1e-6
        stop.terminal=True
        self.sol=solve_ivp(eq,(tilt*r,6+tilt*11),[r,u,0],events=stop,rtol=2e-12,atol=2e-14,
                           method='DOP853',max_step=.03,dense_output=True)
        assert self.sol.success
        self.end=min(6,self.sol.t[-1]-tilt*self.sol.y[0,-1])
    def beta(self,r):
        return (self.o[0]-self.i[0])/(k*r*r)+(self.o[1]-self.i[1]+k*k)*r/(2*k)
    def acc(self,r):
        bp=-2*(self.o[0]-self.i[0])/(k*r**3)+(self.o[1]-self.i[1]+k*k)/(2*k)
        return bp*self.beta(r)-.5*df(self.i,r)
    def point(self,t):
        if self.tilt:
            a,b=self.sol.t[0],self.sol.t[-1]
            s=brentq(lambda s:s-self.tilt*self.sol.sol(s)[0]-t,a,b,xtol=2e-14)
        else:s=t
        r,u,tau=self.sol.sol(s)
        A=np.sqrt(u*u+f(self.i,r))
        B=np.sqrt(u*u+f(self.o,r))
        acc=self.acc(r)
        err=max(abs(A-B-k*r),abs((acc+.5*df(self.i,r))/A-(acc+.5*df(self.o,r))/B-k))
        return np.array([r,u,tau,err])
def run(b):
    core=(0,0)
    mid=outside(core,b,4,.14)
    out=outside(mid,0,8,.08)
    def solve(t):
        return Wall(core,mid,4,.14,mid,t),Wall(mid,out,8,.08,mid,t)
    A,B=solve(0)
    C,D=solve(.3)
    end=min(A.end,B.end,C.end,D.end)
    err=drift=0
    for t in np.linspace(0,end,241):
        x,y=A.point(t),B.point(t)
        assert x[0]<y[0]
        for a,h in [(x,C.point(t)),(y,D.point(t))]:
            drift=max(drift,max(abs(a[:3]-h[:3])))
            err=max(err,a[-1],h[-1])
        orbit.writerow([b,t,*x,*y])
    print('b, masses, common end, max junction defect, slicing change',b,mid[0],out[0],end,err,drift)
    def link(te):
        r,u,ta,_=A.point(te)
        def ray(tr):
            R=B.point(tr)[0]
            return tr-te-quad(lambda q:1/f(mid,q),r,R,epsabs=1e-13,epsrel=1e-13)[0]
        if ray(B.end)<0:return None
        tr=brentq(ray,te,B.end,xtol=5e-15)
        R,w,tb,_=B.point(tr)
        Dop=(np.sqrt(u*u+f(mid,r))+u)/(np.sqrt(w*w+f(mid,R))+w)
        return tr,ta,tb,Dop,r,R
    # Use the matched initial data for the derivative just before emission zero.
    ref=link(0)
    for t in [0,.25,.5]:
        e=link(t)
        if e is None:
            print('miss',t);continue
        tr,ta,tb,z,r,R=e
        h=.0001
        if t==0:
            vals=np.array([link(j*h) for j in range(5)])
            p=np.array([-25,48,-36,16,-3])@vals
        else:p=np.subtract(link(t+h),link(t-h))
        diff=p[1]/p[2]/z-1
        print('emission arrival ratio derivative_error frozen_error',t,tr,z,diff,z-ref[3])
        arrival.writerow([b,t,tr,r,R,ta,tb,.53*ta,.83*tb,z,diff,z-ref[3]])
with open('orbits.csv','w') as g,open('pulses.csv','w') as h:
    orbit=csv.writer(g,lineterminator='\n')
    arrival=csv.writer(h,lineterminator='\n')
    orbit.writerow('b,t,r1,u1,tau1,error1,r2,u2,tau2,error2'.split(','))
    arrival.writerow('b,emit,receive,r_emit,r_receive,tau_emit,tau_receive,phase_A,phase_B,ratio,derivative_error,inertial_error'.split(','))
    for b in [0,.0001,.0004,-.0001]:run(b)
