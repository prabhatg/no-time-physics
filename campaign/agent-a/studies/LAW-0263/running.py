import gauge as ga
from interval import A,advance,step,rhs
from match import yuk,gauge,ell,H
from math import log,exp,pi
import numpy as np
from scipy.integrate import solve_ivp
def cross(n,y,z,q,corner):
    start=ga.X if not corner else (59.05,29.52,8.57,.96)
    seq=sorted([(A(1100),'L'),(A(q),'DQ'),(A(n),'N'),(z,'D')],key=lambda p:float(p[0]))
    x=np.array(start+(0.,));t=91.19;tag=''
    for mass,new in seq+[(A('2.435e18'),'')]:
        b,B=ga.terms(tag)
        def fun(t,u):
            a=1/u[:3];w,v=u[3:]
            return [*(b+B@a+ga.yt/w+v*np.array([.3,.5,0])/(32*pi**3)),
                ga.ty@a*w-(9+2*v*w)/(16*pi**2),
                v*((5*v+6/w)/(16*pi**2)-(.45*a[0]+2.25*a[1])/(2*pi))]
        s=solve_ivp(fun,(0,log(float(mass)/t)),x,method='DOP853',atol=1e-13,rtol=1e-11,events=lambda t,u:u[0]-u[1])
        assert s.success
        if len(s.t_events[0]):
            mu=t*exp(s.t_events[0][0]);break
        t=float(mass);x=s.y[:,-1]
        if new=='N':x[4]=float(y)**2
        else:tag+=new
    else:raise RuntimeError
    lo=A(str(mu))*A('.99995');hi=A(str(mu))*A('1.00005')
    u=[A(str(a)) for a in start];prev=A('91.19');tag=''
    for mass,new in seq+[(lo,'')]:
        u=advance(tag,u,(mass/prev).log())
        if new=='N':u.append(y*y)
        else:tag+=new
        if new=='D':
            gy2=12*A.pi()/(5*u[0]);gs2=4*A.pi()/u[2]
            k=gauge(ell,z,2*gs2**2+gy2**2/9)
        prev=mass
    dt=(hi/lo).log()
    end=step(tag,u,dt,7)
    assert u[0]>u[1] and end[0]<end[1]
    w=step(tag,u,A(0).union(dt),7)
    r=rhs(tag,w)
    assert r[0]<r[1] and lo>A(10)**A('15.5')
    gap=w[2]-w[0]
    assert gap.contains(A(str(s.y_events[0][0,2]-s.y_events[0][0,0])))
    print(n,q,int(corner),*[v.str(9) for v in (z,y,lo.union(hi),w[0],gap,gs2.sqrt(),k*(-4)/9,k*(3*A(3).log()-4*A(2).log())/4)],abs(gap)<A('.25'),flush=True)
    return gap
print('N Q corner D2 y scale x1 gap gs D_MS/H² D_wide/H² gaugePass')
for n in [1555850,10000,1250]:
    y=A('.32') if n==1555850 else yuk(A(n))
    for z in (37123000,10000000):
        for i in ([1,2,3] if n==10000 else [1]):
            assert abs(cross(n,y,A(z)*A(i).sqrt(),45000,False))<A('.25')
        cross(n,y,A(z),45000,True)
cross(10000,yuk(A(10000)),A(10000000),30000,False)
