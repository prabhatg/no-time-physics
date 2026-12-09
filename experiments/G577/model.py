"""Before/after stationary limits of the same two-shell transfer."""
import math
from integrals import bisect
def read(key,c,mode,n):
    a,b,E=c['a'],c['b'],c['energy'];m0=c['middle'];core=c['core'];M=c['total'];ref=c['reference']
    def f(m,r):return 1-2*m/r
    def shell_mu(r,i,o):
        return r*(math.sqrt(f(i,r))-math.sqrt(f(o,r)))
    u0=shell_mu(a,core,m0);u1=shell_mu(a,core,m0+E)
    d0=shell_mu(b,m0,M);d1=shell_mu(b,m0+E,M)
    if mode=='measured':
        # Rationalized mass jump, independent of direct subtraction in the forecast.
        mu=lambda r,i,o:2*(o-i)/(math.sqrt(f(i,r))+math.sqrt(f(o,r)))
        u0,u1=mu(a,core,m0),mu(a,core,m0+E)
        d0,d1=mu(b,m0,M),mu(b,m0+E,M)
    du=u1-u0;dd=d1-d0
    changed=m0+du if mode=='rival' else m0+E
    def clk(m):
        if mode=='measured':
            # Match proper periods of two ingoing crests at the outer world tube.
            dv_mid=math.sqrt(f(M,b))/math.sqrt(f(m,b))
            return dv_mid*math.sqrt(f(m,a))/math.sqrt(f(M,ref))
        return math.sqrt(f(M,b)*f(m,a)/(f(m,b)*f(M,ref)))
    if key=='inner':
        return clk(changed)-clk(m0),dict(received_local=u1-u0,after_rate=clk(changed),before_rate=clk(m0))
    if key=='exterior':
        mf=M+du+dd if mode=='rival' else M
        def ratio(m):return math.sqrt(f(m,ref)/f(m,b+1))
        return ratio(mf)-ratio(M),dict(external_ADM=mf,net_local_mass_change=du+dd)
    if key=='payload':
        return (0. if mode=='rival' else du+dd),dict(donor_loss=-dd,receiver_gain=du,ADM_change=0)
    if key=='pressure':
        def P(m):
            return ((1-m/a)/math.sqrt(f(m,a))-(1-core/a)/math.sqrt(f(core,a)))/(8*math.pi*a)
        if mode=='rival':return E*m0/(8*math.pi*a**3*f(m0,a)**1.5),dict(launch_linear_response=True)
        if mode=='measured':
            # First law for a family of supported static spheres at fixed masses: P=-dμ/dA.
            def force(m):
                h=a/(1000*n)
                return -(shell_mu(a+h,core,m)-shell_mu(a-h,core,m))/(16*math.pi*a*h)
            return force(m0+E)-force(m0),dict(inner_radius=a)
        return P(m0+E)-P(m0),dict(inner_radius=a)
    r=c['orbit']
    def epicyclic(m):
        if mode!='measured':return m*(r-6*m)/(r**3*(r-3*m))
        # Half the curvature of effective potential at fixed circular angular momentum.
        L2=m*r*r/(r-3*m)
        def U(z):return f(m,z)*(1+L2/(z*z))
        h=r/(n*16)
        return (U(r+h)-2*U(r)+U(r-h))/(2*h*h)
    return epicyclic(changed)-epicyclic(m0),dict(annular_orbit=r,radial_frequency_squared=epicyclic(changed))
