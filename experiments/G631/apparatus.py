"""FLRW light propagation and astronomy fits with shared calibration covariance."""
from math import sqrt,log,exp,pi,atan2,asin,hypot
def integrate(f,a,b,n=256):
    d=(b-a)/n
    return d*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*d) for i in range(1,n)))/3
def expansion(a,om):return sqrt(om/a**3+1-om)
def factor(z,constant):
    if constant:return (1+z)*log(1+z)
    return expansion(1/(1+z),.3)*integrate(lambda x:1/expansion(1/(1+x),.3),0,z,512)
def forecast(s,d,rival):
    id=s['id']
    if id=='T568':return 0 if rival else 1
    if id=='G632':return factor(d['z'],rival)*d['radial']
    if not d['open']:return None
    z,om,H,c=d['z'],d['om'],d['H'],d['c'];ae=1/(1+z)
    if id=='T569':return 0 if rival else 1+z-expansion(ae,om)
    if id=='G630':return exp(d['depth']/2) if rival else 1.
    chi=c/H*integrate(lambda x:1/expansion(1/(1+x),om),0,z,512)
    return 2*atan2(d['B'],2*(chi*ae if rival else chi))
def acquire(s,d):
    id=s['id']
    if id=='T568':
        sig=hypot(d['stat'],d['sys'])
        return d['measurement'],dict(source=d['source'],status='published',standard_uncertainty=sig,shared_fit_covariance=sig**2,candidate_bound=2*sig,rival_bound=2*sig)
    if id=='G632':
        m,r,sm,sr,rho=(d[k] for k in ['transverse','radial','sigmaM','sigmaR','rho'])
        cov=rho*sm*sr
        f1,f2=factor(d['z'],False),factor(d['z'],True)
        var=lambda f:sm**2+f*f*sr**2-2*f*cov
        covres=sm**2+f1*f2*sr**2-(f1+f2)*cov
        return m,dict(status='published',source=d['source'],observed=[m,r],raw_covariance=[[sm**2,cov],[cov,sr**2]],residual_covariance=[[var(f1),covres],[covres,var(f2)]],
                candidate_bound=2*sqrt(var(f1)),rival_bound=2*sqrt(var(f2)),factors=[f1,f2],candidate_zscore=(m-r*f1)/sqrt(var(f1)),rival_zscore=(m-r*f2)/sqrt(var(f2)))
    if not d['open']:return None,dict(status='no radiation trigger')
    z,om,H,c=d['z'],d['om'],d['H'],d['c'];ae=1/(1+z)
    kernel=lambda a:1/(a*a*expansion(a,om))
    dimensionless=integrate(kernel,ae,1,1024);chi=c/H*dimensionless
    if id=='T569':
        def redshift(ao):
            lo,hi=ae*.97,ae*1.03
            for _ in range(52):
                trial=(lo+hi)/2
                if integrate(kernel,trial,ao,1024)>dimensionless:lo=trial
                else:hi=trial
            return ao/((lo+hi)/2)-1
        def readout(delta):
            z1,z2=redshift(1-delta),redshift(1+delta)
            # difference in the observer's dimensionless proper time
            dt=integrate(lambda a:1/(a*expansion(a,om)),1-delta,1+delta)
            return (z2-z1)/dt,z1,z2
        co,_,_=readout(.0004);fi,z1,z2=readout(.0002)
        return (4*fi-co)/3,dict(status='returned',redshift_minus=z1,redshift_plus=z2,refinement=fi-co,comoving_line_of_sight=chi)
    if id=='G630':
        # Photon flux crossing unit area per receiver tick. Continuous weighted ensemble, no shot-noise draw.
        std_rate=550000;E0=1.4;w=exp(-d['depth'])
        perarea=std_rate*w/(1+z)/(4*pi*chi**2);bolometric=perarea*E0/(1+z)
        dl=sqrt(std_rate*E0/(4*pi*bolometric));rod=.12
        # observed tangent cone of transverse rod exact within Euclidean transverse slice
        theta=2*atan2(rod,2*ae*chi)
        from math import tan
        da=rod/(2*tan(theta/2))
        return dl/((1+z)**2*da),dict(status='returned',photon_arrivals_per_area_per_tick=perarea,energy_flux=bolometric,rod_angle=theta,inferred_luminosity_distance=dl,angular_distance=da,worldline_survival_fraction=w)
    B=d['B'];n1=(-B/2,chi);n2=(B/2,chi)
    cross=abs(n1[0]*n2[1]-n1[1]*n2[0]);dot=n1[0]*n2[0]+n1[1]*n2[1]
    return atan2(cross,dot),dict(status='returned',present_baseline=B,coordinate_rays=[n1,n2],comoving_length=chi,emission_proper_length=ae*chi)
