import gauge as ga
from interval import A,advance,step,rhs,G
import numpy as np
from math import exp,log,pi
from scipy.integrate import solve_ivp
def estimate(mc,y,z):
    x=np.array(ga.X+(0.,));last=ga.MZ
    for q,rep in [(1100,''),(mc,'L'),(1555850,'LDQ'),(z,'LDQ'),(ga.top,'LDQD')]:
        if last==1555850:x[4]=y*y
        b,B=ga.terms(rep)
        def deriv(t,u):
            a=1/u[:3];w,v=u[3:]
            dx=b+B@a+ga.yt/w+v*np.array([.3,.5,0])/(32*pi**3)
            dw=ga.ty@a*w-(9+2*v*w)/(16*pi**2)
            dv=v*((5*v+6/w)/(16*pi*pi)-(.45*a[0]+2.25*a[1])/(2*pi))
            return [*dx,dw,dv]
        s=solve_ivp(deriv,(0,log(q/last)),x,rtol=1e-11,atol=1e-13,method='DOP853',events=lambda t,u:u[0]-u[1])
        assert s.success
        if len(s.t_events[0]):
            u=s.y_events[0][0]
            return last*exp(s.t_events[0][0]),u[2]-u[0],u[0],u[4]**.5
        x=s.y[:,-1];last=q
    raise ValueError
def validated(mc,y,z,mu,gap):
    x=list(map(lambda v:A(str(v)),ga.X))
    a=A('91.19')
    lo=A(str(mu))*(1-A('.00005'));hi=A(str(mu))*(1+A('.00005'))
    for q,rep in [(A(1100),''),(A(mc),'L'),(G,'LDQ'),(A(z),'LDQ'),(lo,'LDQD')]:
        if a is G:x.append(A(str(y))**2)
        x=advance(rep,x,(q/a).log())
        a=q
    dt=(hi/lo).log()
    v=step(rep,x,dt,7)
    assert x[0]>x[1] and v[0]<v[1]
    u=A(0).union(dt)
    k=rhs(rep,step(rep,x,u,7))
    assert k[0]<k[1]
    g=x[2]-x[0]+u*(k[2]-k[0])
    assert g.contains(A(str(gap)))
    return g
if __name__=="__main__":
 for mc in [30000,45000,60000,90000,120000]:
    for y in [.16,.32]:
        z=37123000
        m,d,x,v=estimate(mc,y,z)
        b=validated(mc,y,z,m,d)
        print(mc,y,*['%.10g'%a for a in (m,d,x,v)],b.lower().str(9),b.upper().str(9),m>ga.low and abs(b)<A('.25'),flush=True)
