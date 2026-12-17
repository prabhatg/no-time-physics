import numpy as np
from scipy.interpolate import BPoly, PPoly,CubicSpline
from scipy.integrate import cumulative_simpson,solve_ivp
from scipy.optimize import brentq
from numpy.polynomial import Polynomial
from math import comb
coef=np.loadtxt('inputs.csv',delimiter=',',skiprows=1)
states=np.loadtxt('entry.csv',delimiter=',',skiprows=1)
def out(*args):print(*(i if isinstance(i,str) else '%.9g'%i for i in args),flush=True)
def fit(state):
    m,r,F,p0,v0,k,s,C,dF,_,_=state
    def data(T):
        a,b,c,d=np.polynomial.polynomial.polyval(np.log(T),coef)
        rho=np.pi**2/30*a/b*(T*1e9)**4/C
        entropy=2*np.pi**2/45*a/b/(1+c/d)*(T*1e9)**3
        return np.log(s/entropy)/3,np.log(rho),4-3*entropy*(T*1e9)/(C*rho)
    T=np.array([100,80,60,40,20,10,5,2,1,.4])
    n,R,f=data(T)
    x,_,y=data(T*1.00001)
    u,_,v=data(T*.99999)
    df=(y-v)/(x-u)
    pts=np.r_[0,n]
    jets=np.vstack(([np.log(r),F/r,dF/r+(4-F/r)*F/r],np.c_[R+4*n,f,df]))
    q=PPoly.from_bernstein_basis(BPoly.from_derivatives(pts,jets))
    return pts,q

def thermo(q,n,A=0,phase=0,freq=1):
    rho=np.exp(q(n)-4*n); f=q(n,1); g=q(n,2)
    if A!=0:
        l=.02; length=.30
        alpha=np.pi/length
        arg=np.clip((n-l)*alpha,0,np.pi)
        s=np.sin(arg); c=np.cos(arg)
        W=s**6
        J=alpha*6*s**5*c
        K=alpha**2*(30*s**4*c*c-6*W)
        t=freq/np.sqrt(rho)
        theta=cumulative_simpson(t,x=n,initial=0)+phase
        a=np.cos(theta); b=np.sin(theta)
        Y=f-4
        d=A*rho*W*a
        d1=A*rho*((Y*W+J)*a-W*t*b)
        d2=A*rho*(((Y*Y+g-t*t)*W+2*Y*J+K)*a-(1.5*Y*W+2*J)*t*b)
        rho=rho*np.exp(d)
        f=f+d1
        g=g+d2
    return rho, rho*f, 1/3-(g+f*(f-4))/(3*(f-4))
if __name__=='__main__':
    for row in states:
        n,q=fit(row)
        out('nodes',*n)
        for x,y in zip(n,n[1:]):
            u=np.linspace(x,y,501)
            r,F,cs=thermo(q,u)
            out('N fmin max csmin max',x,min(F/r),max(F/r),min(cs),max(cs))
def integrate(row,n,q,amps,phases,freqs,fine=False):
    m,r,F,p0,v0,k,s,C,dF,q_i,V_i=row
    u=np.linspace(0,n[1],(32001 if fine else 16001))
    arr=np.array([thermo(q,u,a,b,c) for a,b,c in zip(amps,phases,freqs)])
    rho,trace,cs=arr.transpose(1,0,2)
    T=C*(4*rho-trace)*np.exp(3*u)/(3*s)
    assert cs.min()>0 and cs.max()<1 and np.all(np.diff(T,axis=1)<0)
    spline=CubicSpline(u,arr[:,:2],axis=-1)
    def rhs(x,v):
        Y,V=v.reshape(2,-1)
        r,F=spline(x).T
        h=(np.sqrt(V*V+(1+Y)*(4*r+Y**2))-V)/(2*(1+Y))
        return np.r_[V/h,(F-Y)/h-3*V]
    X=np.repeat([q_i+F,V_i],len(amps))
    sol=solve_ivp(rhs,(0,n[1]),X,method='DOP853',atol=1.e-21,rtol=5e-13 if fine else 5e-11)
    assert sol.success
    Y,V=sol.y[:,-1].reshape(2,-1)
    # Complex oscillator Y+iV rotates as exp(-i x). Duhamel at h=√r.
    t=cumulative_simpson(1/np.sqrt(rho[0]),x=u,initial=0)
    factor=np.exp(1.5*n[1])/k
    dy=(Y-Y[0]+1j*(V-V[0]))*factor
    pred=1j*np.trapezoid((trace-trace[0])/np.sqrt(rho[0])*np.exp(1.5*u+1j*(t-t[-1])),x=u)/k
    # Leading adiabatic velocity correction; later bound computes exact subtraction.
    r1=rho[0,-1]; F1=trace[0,-1]
    f=q(n[1],1)
    V1=np.sqrt(r1)*r1*(q(n[1],2)+f*(f-4))
    amp=np.abs(Y-F1+1j*(V-V1))*factor
    ref=CubicSpline(T[0,::-1],np.c_[rho[0],np.exp(-3*u),cs[0]][::-1])
    for j,a in enumerate(amps):
        r0,s0,c0=ref(T[j]).T
        if fine:
            out('A phase relfreq amp changed predicted diff dr ds dcs',a,phases[j],freqs[j],amp[j],abs(dy[j]),abs(pred[j]),abs(dy[j]-pred[j]),max(abs(rho[j]/r0-1)),max(abs(np.exp(-3*u)/s0-1)),max(abs(cs[j]-c0)))
    return amp,Y,V
if __name__=='__main__':
    for row in states:
        n,q=fit(row)
        A=.02 if row[0]<10 else .12
        args=([0,A,-A,A,-A,A],[0,0,0,np.pi/2,np.pi/2,0],[1,1,1,1,1,1.3])
        a=integrate(row,n,q,*args)[0]
        b=integrate(row,n,q,*args,True)[0]
        out('max drive amplitude discrepancy',max(abs(a-b)))
