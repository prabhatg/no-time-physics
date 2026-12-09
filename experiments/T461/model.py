"""Marginally bound inhomogeneous dust, with full matter-dependent areal radius."""
import math
from integrals import rk,bisect

def shell(r,t,m,q,independent):
    u=2*m*(1+q*(1-r*r))
    if not independent:return r*(1-1.5*math.sqrt(u)*t)**(2/3)
    # Solve ydot = -sqrt(u/y) with y=R/r; elementary Taylor steps are not used.
    n=6 if independent<=48 else 12
    y=1.;h=t/n
    for _ in range(n):
        k=-math.sqrt(u/y);d=-math.sqrt(u/(y+h*k/2));e=-math.sqrt(u/(y+h*d/2));f=-math.sqrt(u/(y+h*e))
        y+=h*(k+2*d+2*e+f)/6
    return r*y

def radius_gradient(r,t,m,q,independent):
    if independent:
        dr=1e-4
        return (shell(r+dr,t,m,q,independent)-shell(r-dr,t,m,q,independent))/(2*dr)
    u=1+q*(1-r*r);A=1.5*math.sqrt(2*m*u)
    y=1-A*t
    return y**(2/3)+r*(2/3)*y**(-1/3)*t*A*q*r/u

def arrival(r0,r1,t,m,q,n):
    sign=1 if r1>r0 else -1
    return rk(lambda r,s:[sign*radius_gradient(r,s[0],m,q,n)],r0,r1,[t],n or 64)[0]

def read(key,c,mode,n):
    m=c['gm'];q=0 if mode=='rival' else c['shape']; a,b=c['inner'],c['outer']; t=c['launch']
    num=n if mode=='measured' else 0
    R=lambda r,t:shell(r,t,m,q,num)
    if key=='train':
        dt=c['train_gap']
        t1=arrival(a,b,t,m,q,num);t2=arrival(a,b,t+dt,m,q,num)
        return (t2-t1)/dt-1,dict(first=t1,second=t2)
    if key=='compression':
        f=c['compression'];r=b
        if m==0:return None,dict(reason="threshold unreachable in zero-source control")
        tau=bisect(lambda x:R(r,x)-r*f,0.,2.1) if num else (1-f**1.5)/(1.5*math.sqrt(2*m*(1+q*(1-r*r))))
        return tau,dict(mark=r*f,clock=tau)
    if key=='return':
        hit=arrival(a,b,t,m,q,num); end=arrival(b,a,hit+c['dwell'],m,q,num)
        return end-t-(2*(b-a)+c['dwell']),dict(hit=hit,return_epoch=end)
    r0=R(a,t);r1=R(b,t)
    if key=='span':
        if num:
            # Spatial registry based on synchronized samples of neighboring shell marks.
            marks=[R(a+(b-a)*i/24,t) for i in range(25)]
            span=sum(abs(x-y) for x,y in zip(marks[1:],marks))
        else:span=r1-r0
        return span-(b-a),dict(inside=r0,outside=r1)
    dm=m*(b**3*(1+q*(1-b*b))-a**3*(1+q*(1-a*a)))
    # Homogeneous rival given the true initial shell mass from the class-specific balance.
    original=c['shape'];true_dm=m*(b**3*(1+original*(1-b*b))-a**3*(1+original*(1-a*a)))
    rho0=3*true_dm/(4*math.pi*(b**3-a**3))
    return 3*true_dm/(4*math.pi*(r1**3-r0**3))-rho0,dict(mark_mass=true_dm,initial_density=rho0,final_volume=4*math.pi*(r1**3-r0**3)/3)
