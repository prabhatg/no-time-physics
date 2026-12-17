"""Independent integration with one split at the three-way intersection."""
from scipy.integrate import quad
from meters import lens,invert
for alpha,beta in [(1.01,1.01),(1.02,4.),(1.3,2.1),(3.,1.12),(1.9,1.3),(2.,2.),(20.,5.)]:
    # u,v rescaled by minima. Densities use t^2-r^2 in the other two coordinates.
    def at(u):
        candidates=[1-u/alpha,beta*(1-u),((alpha-1)+(beta-1)*(u-1))/(alpha-1)]
        def f(v):return min(u*v,(alpha-u)*(1-v),(1-u)*(beta-v))
        return quad(f,0,1,points=[a for a in candidates if 0<a<1],epsabs=1e-13)[0]
    integral=12*quad(at,0,1,points=[1-(alpha-1)/(alpha*beta-1)],epsabs=1e-12)[0]
    pred=lens(4,alpha,beta,1)
    assert abs(integral-pred)<2e-10
    recovered=invert(4,1,alpha**2,beta**2,integral)
    assert abs(recovered-((alpha-1)*(beta-1))**.5)<1e-9
    print(alpha,beta,'normalized overlap %.9f separation %.9f'%(integral,recovered))
