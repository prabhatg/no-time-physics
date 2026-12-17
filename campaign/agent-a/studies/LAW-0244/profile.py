from inverse import *
from scipy.optimize import brentq
base=family('base')
def cold(model,m):
    return run(model,m,step=.07,tol=1e-9)(140.)/target
def root(model,amplitude):
    return brentq(lambda m:cold(model,m)-amplitude,4.,8.,xtol=2e-6)
def corrected(R,n=128):
    a,b,c,d,r,err,j,x=R.solve(n)
    # Use the interpolation only to choose an angle, then recompute.
    def ray(theta):
        r,F,p,v,k,s=R.f
        q=p
        for _ in range(5):q=p+k*np.cos(theta)*(1+F+q)**.25
        z=np.array([q,v+k*np.sin(theta)*(1+F+q)**.75])
        return R.energy(R.evolve(z,True,.055),R.i)
    angle=2*np.pi/n
    l,b,u=ray(angle*(j+np.array([-1,0,1])))
    offset=(l-u)/(2*(l+u-2*b))
    f=ray(np.array([angle*(j+offset)]))[0]
    assert f<=b+1e-8
    return f
def limits():
    models=[(name,family(name)) for name in ['base','direct','high','low','smooth0.1','smooth0.25']]
    for phase in [0,np.pi/2]:
        *_,pair=trial(base,mfit,phase)
        models.extend(zip(['minus%.2f'%phase,'plus%.2f'%phase],pair))
    out('profile left center right (density 1.02 1 .98)')
    bounds=[]
    for name,model in models:
        edge=[root(model,x) for x in [1.02,1.,.98]]
        out(name,*edge)
        assert edge[0]<edge[1]<edge[2]
        bounds.append(edge)
    lo,hi=np.min(bounds),np.max(bounds)
    out('envelope meV and um',lo,hi,197.32698046/hi,197.32698046/lo)
    out('alternative entropy calibration and late dilution 2',root(base,3.91/3.9301),root(base,2))
    for dx in [.001,.0005]:
        deriv=(np.log(cold(base,mfit*np.exp(dx)))-np.log(cold(base,mfit*np.exp(-dx))))/(2*dx)
        out('log slope',dx,deriv)
    # BP noise directions standardized by the signed compact profile pair
    a,b=[.5*np.log(cold(minus,mfit)/cold(plus,mfit)) for minus,plus in
         (trial(base,mfit,phase)[2] for phase in (0,np.pi/2))]
    out('compact loadings',a,b)
    for rho in [None,-.9,0.,.9]:
        V=.01**2+(0 if rho is None else a*a+b*b+2*rho*a*b)
        info=deriv**2/V
        out('correlation I_logm sigma_meV',str(rho),info,mfit/np.sqrt(info))
    # Idealized rotation and amplitude cap sqrt(.01).
    out('one percent cap baseline isometry roots',root(base,1.21),root(base,.81))
    for m in masses:
        R=Response(base,m)
        # Conservative bounds on |y| and sqrt(4 Phi B) in a disk.
        def bounds_at(z,rad):
            r,F,p,v,k,s=z
            assert 1<=1+F+p<=1.001 and k*rad<1e-5
            # monotonic transformed coordinate brackets y by +/- 2 k rad.
            return 2*k*rad/(4*.999),abs(v)/np.sqrt(4*.999*r)
        d,e=bounds_at(R.i,2)
        f,g=bounds_at(R.f,np.sqrt(1.02))
        out('m refined_sample area_probability_bound',m,corrected(R),.04/4*(1+g)*(1+d)/((1-f)*(1-e)))
if __name__=='__main__':limits()
