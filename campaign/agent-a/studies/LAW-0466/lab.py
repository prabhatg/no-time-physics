"""Cold kinematics and sensitivity only. No estimated event rate."""
from exchange import *
from scipy.stats import poisson
from scipy.integrate import quad
from scipy.optimize import brentq
def beam(edge):return ((mp+edge)**2-md**2)/(2*md)
def mx(E):return sqrt(md*md+2*md*E)-mp
def shape(delta):
    # W=1+delta in units 2m0=1. t=s_XX. Factor out all smooth factors.
    W2=(1+delta)**2
    return (W2-1)**3*sqrt(W2-1)/W2*quad(lambda y:(1-y)**2*sqrt(y/(1+(W2-1)*y)),0,1,epsabs=1e-13)[0]
if __name__=='__main__':
    for m in [mn,g*mn,5.26*mp*12/37,5.26*mp*c]:
        out('edge threshold',m,beam(m))
        assert abs(mx(beam(m))-m)<1e-10
        if m<=g*mn:
            x=m/2
            kin=mn*(mn+2*x)/(2*(mn+x))
            out('contact spectator kinetic energy',kin)
            assert abs(kin+sqrt(kin**2+x*x)-mn-x)<1e-10
    for E in [200,250,300,1050,1200]:
        out('beam max missing',E,mx(E))
    for delta in [.01,.001,.0001]:
        exponent=log(shape(delta)/shape(delta/2))/log(2)
        out('fractional excess edge slope',delta,exponent)
    assert abs(exponent-3.5)<.0001
    # Bonferroni at most ten fixed tests, conservative background bracket.
    for windows,blo,bhi in [(1,1,1),(10,0,1),(10,0,10),(10,0,100)]:
        j=1
        while windows*poisson.sf(j-1,bhi)>.01:j+=1
        sig=brentq(lambda s:poisson.sf(j-1,blo+s)-.99,0,1000)
        out('windows bmin bmax threshold size_bound required_accepted',windows,blo,bhi,j,windows*poisson.sf(j-1,bhi),sig)
        if windows==10 and bhi==1:
            out('fb at illustrative 1/pb and efficiency 0.2',sig*1000/.2)
            assert poisson.sf(j-1,18)>.99
    # Contrasts for the two-wavelength analogue, independent runs
    from scipy.stats import norm
    for D,n in [(.36576512,24),(-.1093269021,441)]:
        se=.20/sqrt(n)
        crit=.03+norm.ppf(.995)*se
        power=norm.sf((crit+.03-abs(D))/se)
        out('analogue contrast n critical power',D,n,crit,power)
        assert power>.995
