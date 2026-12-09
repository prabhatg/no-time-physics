"""Eccentric Kepler comparison and two retrospective Galactic-centre fits."""
from math import sin,cos,sqrt,atan2,pi,hypot
def quad(f,u,v,n=1024):
    h=(v-u)/n
    return h/3*(f(u)+f(v)+sum((4 if j%2 else 2)*f(u+j*h) for j in range(1,n)))
def forecast(s,d,rival):
    id=s['id']
    if id in ('T564','G627'):return 0. if rival else 1.
    if not d['open']:return None
    M,m,a,e,E,G,c,L,D,inc=(d[k] for k in ['M','m','a','e','E','G','c','L','D','inc'])
    mu=G*(M+m);n=sqrt(mu/a**3);b=M/(M+m)
    if id=='T563':
        return -(G*M+(0 if rival else b*b*mu))*e*sin(E)/(a*n*c*c)
    if id=='G625':
        # Size measured using both spectroscopic semiamplitudes. Rival omits the primary's velocity.
        return D*(b if rival else 1)
    r=a*(1-e*cos(E))
    return (0 if rival else G*M*(1/(r-L/2)**2-1/(r+L/2)**2))
def acquire(s,d):
    id=s['id']
    if id in ('T564','G627'):
        stat,sys=d['stat'],d['sys'];sigma=hypot(stat,sys)
        return d['measurement'],dict(source=d['source'],published_sigma=sigma,residual_covariance=sigma**2,stat=stat,sys=sys,
                  candidate_bound=2*sigma,rival_bound=2*sigma,status='retrospective shared fitted datum')
    if not d['open']: return None,dict(status='missing orbital phase gate')
    M,m,a,e,E,G,c,L,D,inc=(d[k] for k in ['M','m','a','e','E','G','c','L','D','inc'])
    mu=G*(M+m);p=a*(1-e**2);h=sqrt(mu*p);b=M/(M+m)
    if id=='T563':
        f=2*atan2(sqrt(1+e)*sin(E/2),sqrt(1-e)*cos(E/2))
        def integrate(n):
            def rr(f):return p/(1+e*cos(f))
            def dwell(f):return rr(f)**2/h
            def lag(f):
                r=rr(f);return -(G*M/r+b*b*mu*(2/r-1/a)/2)/c**2
            period=quad(dwell,0,2*pi,n)
            average=quad(lambda f:lag(f)*dwell(f),0,2*pi,n)/period
            signed=quad(lambda f:(lag(f)-average)*dwell(f),0,f,n)
            return signed,dict(period=period,full_orbit_mean_rate_defect=average,true_anomaly=f)
        co,_=integrate(128);fi,detail=integrate(256)
        return fi,dict(status='returned',refinement=fi-co,**detail)
    if id=='G625':
        # Spectrograph sees extremal LOS velocities at peri/apo when the major axis is on the sky.
        vperi=h/(a*(1-e));vapo=-h/(a*(1+e))
        k1=(vperi-vapo)*sin(inc)*m/(M+m)/2
        k2=(vperi-vapo)*sin(inc)*b/2
        # Independently measured projected peri/apo span along the line of nodes.
        span=(a*(1-e)+a*(1+e))/D
        period=2*pi*sqrt(a**3/mu)
        inferred=period*(k1+k2)*sqrt(1-e*e)/(pi*sin(inc)*span)
        return inferred,dict(status='returned',full_angular_span=span,period=period,primary_amplitude=k1,secondary_amplitude=k2)
    r=a*(1-e*cos(E))
    def evolve(radius,t):
        # Two locally free neighboring proof masses start with zero radial velocity.
        def rate(y):return (y[1],-G*M/y[0]**2)
        y=(radius,0)
        for _ in range(32):
            dt=t/32
            p1=rate(y);p2=rate(tuple(yi+.5*dt*vi for yi,vi in zip(y,p1)))
            y=tuple(yi+dt*vi for yi,vi in zip(y,p2))
        return y[0]
    def curvature(t):
        return 2*((evolve(r+L/2,t)-evolve(r-L/2,t))-L)/t**2
    c1,c2=curvature(.03),curvature(.015)
    return (4*c2-c1)/3,dict(status='returned',initial_mark_gap=L,coarse_divided_difference=c1,fine_divided_difference=c2)
