"""Synthetic thin warped maser annuli in circular Kepler motion."""
from math import sqrt,sin,cos,pi
def forecast(s,d,rival):
    if not d['open']:return None
    r,h,D,mu,i,j,phi,c,f=(d[k] for k in ['r','h','D','mu','i','j','phi','c','scale'])
    id=s['id'];n=sqrt(mu/r**3)
    if id=='T565':
        return -mu*(cos(phi)*sin(i)/r**2 if rival else sin(j)/h**2)
    if id=='T566':
        return 0 if rival else sqrt(mu/r)*n*n*sin(phi)*sin(i)
    if id=='T567':
        y=cos(phi)*sin(i)
        return r*(1-(abs(y) if rival else y))/c
    if id=='G628':
        # Compare measured (calibrated) baseline under the hypothesis that the distance can be recovered.
        if not rival:return D
        v=sqrt(mu/h)*sin(j);omega=D*n*sin(i);acc=mu*cos(phi)*sin(i)/r**2
        k=v*sqrt(h/D);theta=(k/omega)**(2/3)
        return k*k/(abs(acc)*theta**2)
    if id=='G629':return 1 if rival else 1/f
def acquire(s,d):
    if not d['open']:return None,dict(status='systemic line not detected')
    r,h,D,mu,i,j,phi,c,f=(d[k] for k in ['r','h','D','mu','i','j','phi','c','scale'])
    id=s['id'];n=sqrt(mu/r**3);H=sqrt(mu/h**3)
    def snapshot(t,r=r,D=D,mu=mu,i=i,phi=phi):
        n=sqrt(mu/r**3);p=phi+n*t
        return (r*sin(p)/D,r*cos(p)*sin(i),-n*r*sin(p)*sin(i))
    def slope(fun,dt):return (fun(dt)-fun(-dt))/(2*dt)
    dt=1.e-3/n
    velocity=lambda t:snapshot(t)[2]
    if id=='T565':
        co=slope(velocity,2*dt);fine=slope(velocity,dt)
        return (4*fine-co)/3,dict(status='returned',vminus=velocity(-dt),vplus=velocity(dt),dt=dt,refinement=fine-co)
    if id=='T566':
        co=(velocity(2*dt)+velocity(-2*dt)-2*velocity(0))/(4*dt**2)
        fine=(velocity(dt)+velocity(-dt)-2*velocity(0))/dt**2
        return (4*fine-co)/3,dict(status='returned',vminus=velocity(-dt),vcentral=velocity(0),vplus=velocity(dt),dt=dt,refinement=fine-co)
    if id=='T567':
        theta,y,v=snapshot(0)
        # Follow two rays to a common wavefront normal to the line of sight, so D cancels.
        x=r*sin(phi);z=r*cos(phi)*cos(i);path1=sqrt(x*x+y*y+z*z)+(D-y);path0=D
        return (path1-path0)/c,dict(status='returned',angular_x=theta,line_velocity=v,excess_optical_length=path1-path0)
    if id=='G628':
        theta_h=h/D
        high_v=h*H*sin(j)
        a=abs((4*slope(velocity,dt)-slope(velocity,2*dt))/3)
        ang=snapshot(dt)[0]-snapshot(-dt)[0]
        omega=abs((velocity(dt)-velocity(-dt))/ang)
        k=high_v*sqrt(theta_h)
        theta_s=(k*sin(i)/(sin(j)*omega))**(2/3)
        estimate=(k/sin(j))**2*abs(cos(phi))*sin(i)/(a*theta_s**2)
        return estimate,dict(status='returned',velocity_constant=k,angular_velocity_gradient=omega,absolute_acceleration=a,independent_inclinations=[i,j],proposed_distance=estimate)
    def before(t):return snapshot(t)[0]
    def after(t):return snapshot(t,r*f,D*f,mu*f,i,phi)[0]
    v1=(4*slope(before,dt)-slope(before,2*dt))/3
    v2=(4*slope(after,dt)-slope(after,2*dt))/3
    return v2/v1,dict(status='returned',old_angular_speed=v1,new_angular_speed=v2,single_epoch_spectra=[snapshot(0)[2],snapshot(0,r*f,D*f,mu*f,i,phi)[2]],single_epoch_angles=[before(0),after(0)])
