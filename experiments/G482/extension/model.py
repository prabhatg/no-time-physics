"""G482 extension. Leading local tidal response of a released supported mirror."""

def coefficients(c,cfg):
    cal=cfg["calibration"]
    k=cal["flat_force"]/cal["flat_displacement"]
    return k/c["mass"], c["p"]*(c["p"]-1)


def series(c,cfg):
    # Taylor coefficients for R''=p(p-1)R/t² - k/m(R-L).
    w2,tidal=coefficients(c,cfg)
    L=cfg["arm"]
    x,v=L,0.
    t=c["release"]
    h=(c["sample"]-t)/12
    for _ in range(12):
        a=[x,v]
        u=[(-1)**j*(j+1)/t**(j+2) for j in range(19)]
        for n in range(18):
            force=tidal*sum(u[j]*a[n-j] for j in range(n+1))-w2*(a[n]-(L if n==0 else 0))
            a.append(force/((n+1)*(n+2)))
        x=sum(z*h**i for i,z in enumerate(a))
        v=sum(i*z*h**(i-1) for i,z in enumerate(a) if i)
        t+=h
    return x,v


def integrate(c,cfg,n):
    k,tidal=coefficients(c,cfg)
    L=cfg["arm"]; x=L; v=0.
    h=(c["sample"]-c["release"])/n
    def acceleration(t,x):
        return tidal*x/t**2-k*(x-L)
    for i in range(n):
        t=c["release"]+i*h
        x1=v; v1=acceleration(t,x)
        x2=v+h*v1/2; v2=acceleration(t+h/2,x+h*x1/2)
        x3=v+h*v2/2; v3=acceleration(t+h/2,x+h*x2/2)
        x4=v+h*v3; v4=acceleration(t+h,x+h*x3)
        x+=h*(x1+2*x2+2*x3+x4)/6
        v+=h*(v1+2*v2+2*v3+v4)/6
    return x,v


def read(c,cfg,numerical=0):
    w2,tidal=coefficients(c,cfg)
    x,v=integrate(c,cfg,numerical) if numerical else series(c,cfg)
    equilibrium=w2*cfg["arm"]/(w2-tidal/c["sample"]**2)
    return x-cfg["arm"],equilibrium-cfg["arm"],c["sample"],dict(final_span=x,initial_span=cfg["arm"],final_relative_velocity=v)
