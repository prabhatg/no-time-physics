"""Two freely falling point objects with a separation gate. Compare cycloid and RK4."""
from math import acos,sqrt,sin,cos
def forecast(s,d,rival):
    R,k,M,m,g=d['R'],d['gate'],d['M'],d['m'],d['G']
    if k<=0:return None
    id=s['id']; S=M+m; x=acos(sqrt(k)); c=d['c']; a=m/S; b=M/S
    # Mass-scale degeneracy experiment: both gravitating masses multiplied by f, G divided by f.
    if id=='G624':
        return m if rival else d['scale']*m
    mu=g*(M if rival else S)
    t=sqrt(R**3/(2*mu))*(x+sin(x)*cos(x))
    v=sqrt(2*mu*(1/(k*R)-1/R))
    if id=='T560':return t
    if id=='G623':return 0 if rival else a*R*(1-k)
    if id=='T562':return 0 if rival else a*v/c
    # In freely falling system d(tau_light-tau_heavy)/dt = -(G*(M-m)/r + (b²-a²)*v²/2)/c² .
    # Rival clocks only respond to the companion potential, evaluated on the SAME known relative trajectory.
    t=sqrt(R**3/(2*g*S))*(x+sin(x)*cos(x))
    integral=sqrt(2*R/(g*S))*x
    return -(g*(M-m)*integral+(0 if rival else (b*b-a*a)*g*S*(integral-t/R)))/c**2
def acquire(s,d):
    k,R=d['gate'],d['R']
    if k<=0: return None,dict(status='separation gate disconnected')
    id=s['id'];M,m,g=d['M'],d['m'],d['G'];c=d['c']
    if id=='G624':
        scale=d['scale']; # Both masses acquire the same scale. The balances use constant applied force, read inverse acceleration.
        force=.27; accel=force/(scale*m)
        return force/accel,dict(force=force,calibrated_inertial_acceleration=accel,old_GM=g*(M+m),new_GM=(g/scale)*(scale*M+scale*m),scale=scale,status='returned')
    if k==1:return 0.,dict(status='initial coincidence',x_heavy=0,x_light=R)
    def integrate(n):
        h=sqrt(R**3/(g*(M+m)))/n
        # Common inertial time, four mechanical degrees of freedom, and differential 1PN clock register.
        def rate(y):
            A,B,u,v,p=y;dist=B-A
            return [u,v,g*m/dist**2,-g*M/dist**2,(-g*(M-m)/dist-.5*(v*v-u*u))/c**2]
        def step(y,h):
            k1=rate(y);k2=rate([v+h*a/2 for v,a in zip(y,k1)])
            k3=rate([v+h*a/2 for v,a in zip(y,k2)]);k4=rate([v+h*a for v,a in zip(y,k3)])
            return [v+h*(a+2*b+2*c_+e)/6 for v,a,b,c_,e in zip(y,k1,k2,k3,k4)]
        y=[0,R,0,0,0];t=0
        while True:
            z=step(y,h)
            if z[1]-z[0]<=k*R:break
            y=z;t+=h
        lo,hi=0.,h
        for _ in range(36):
            mid=(lo+hi)/2;z=step(y,mid)
            if z[1]-z[0]>k*R:lo=mid
            else:hi=mid
        z=step(y,(lo+hi)/2);t+=(lo+hi)/2
        return {'T560':t,'T561':z[4],'T562':z[2]/c,'G623':z[0]}[id],dict(time_gate=t,x_heavy=z[0],x_light=z[1],v_heavy=z[2],v_light=z[3],differential_tau=z[4])
    coarse,_=integrate(128);fine,detail=integrate(256)
    return fine,dict(status='returned',refinement=fine-coarse,**detail)
