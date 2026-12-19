"""Scalar dynamics, no prescribed material pump after preparation."""
import numpy as np
from scipy.integrate import solve_ivp
def run(n,alpha,load,steps):
    x=2*np.pi*np.arange(n)/n
    k=np.fft.rfftfreq(n,1/n)
    y=np.array([0*x,.5+.2*np.cos(x),load*(.4-.1*np.cos(x))])
    v=0*y
    beta=np.array([0.,.5,alpha])[:,None]
    def sq(y):return np.array([1,1,2.25])[:,None]*np.exp(2*beta*y[0])
    def lap(y):return np.fft.irfft((-k**2)*np.fft.rfft(y))
    def force(y):
        d=sq(y)*y
        f=lap(y)-d
        f[0]-=np.sum(beta*d*y,axis=0)
        return f
    def energy(y,v):return .5*np.mean(v*v-y*lap(y)+y*y*sq(y),axis=1)
    def record(t,y,v):
        work=np.mean(beta*y**2*sq(y)*v[0],axis=1)
        return [n,alpha,load,steps,t,*energy(y,v),y[0].mean(),np.exp((alpha-.5)*y[0]).mean(),*work[1:]]
    assert np.max(abs(force(y)[0]+.5*y[1]**2+alpha*2.25*y[2]**2))<1e-13
    if not steps:
        def rhs(t,state):
            Y,V=state.reshape(2,3,n)
            return np.stack([V,force(Y)]).ravel()
        sol=solve_ivp(rhs,(0,4),np.stack([y,v]).ravel(),t_eval=np.arange(17)/4,rtol=1e-12,atol=1e-14,method='DOP853')
        assert sol.success
        return np.array([record(t,*u.reshape(2,3,n)) for t,u in zip(sol.t,sol.y.T)])
    dt=1/steps
    initial=energy(y,v)
    out=[record(0,y,v)];err=0.
    for i in range(1,steps*4+1):
        v+=dt*force(y)/2;y+=dt*v;v+=dt*force(y)/2
        err=max(err,abs(energy(y,v).sum()/initial.sum()-1))
        if i%(steps//4)==0:out.append(record(i/steps,y,v))
    print('drift',n,alpha,load,steps,err)
    assert err<1e-5
    return np.array(out)
rows=[]
for n in [64,128]:
    for load in [0,1]:
        tests={}
        for alpha in [.5,0]:
            series={steps:run(n,alpha,load,steps) for steps in [512,1024,0]}
            for r in series.values():rows.extend(r)
            diff=np.max(abs(series[1024][:,5:]-series[0][:,5:]))
            print('refinement',n,load,alpha,diff)
            assert diff<1e-5
            tests[alpha]=series[0]
        u,b=tests[.5],tests[0]
        print('means at 0.5',n,load,u[2,8],b[2,8],'gap',u[2,8]-b[2,8],'B/A relative to initial',u[2,9],b[2,9])
        if load:
            print('universal energies',u[2,5:8], 'matter power',u[2,10:])
            print('forecast',u[2,8]-b[2,8]<-.01)
        else:assert np.max(abs(u[:,5:9]-b[:,5:9]))<1e-12
np.savetxt('wave.dat',rows,fmt='%.13g')
