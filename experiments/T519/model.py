"""Curvature versus a perfect fluid that mimics its expansion contribution."""
import math
from integrals import rk,bisect,simpson

def read(key,c,mode,n):
    k=c['k'];matter=c['matter'];rad=c['radiation'];vac=c['vacuum'];ae=c['ae']
    # Curvature coefficient -k trades against an a^-2 fluid when geometry is flattened.
    # For k>0 the matched flat rival requires negative energy, an explicit restriction.
    geom=0 if mode=='rival' else k
    def H(a):return math.sqrt(matter/a**3+rad/a**4+vac-k/a**2)
    def dist(x,y):
        return rk(lambda a,s:[1/(a*a*H(a))],x,y,[0.],n)[0] if mode=='measured' else simpson(lambda a:1/(a*a*H(a)),x,y,96)
    def elapsed(x,y):return rk(lambda a,s:[1/(a*H(a))],x,y,[0.],n)[0] if mode=='measured' else simpson(lambda a:1/(a*H(a)),x,y,96)
    q=math.sqrt(abs(geom))
    def S(chi):
        if mode=='measured':
            return rk(lambda u,s:[s[1],-geom*s[0]],0,chi,[0.,1.],n)[0]
        return (math.sin(q*chi) if geom>0 else math.sinh(q*chi))/q if q else chi
    if key=='age':
        return elapsed(ae,1),dict(emitted_scale=ae,observed_scale=1,energy_terms=[matter,rad,vac,-k])
    if key=='delay':
        # Same transverse comoving offset of a calibrated rod at launch, different radial lengths.
        target=c['offset']
        chi=bisect(lambda x:S(x)-target,0,1.15) if mode=='measured' else (math.asin(q*target)/q if geom>0 else math.asinh(q*target)/q if geom<0 else target)
        end=bisect(lambda a:dist(ae,a)-chi,ae,2.5)
        endflat=bisect(lambda a:dist(ae,a)-target,ae,2.5)
        return elapsed(ae,end)-elapsed(ae,endflat),dict(inferred_radial_chi=chi,registered_transverse_baseline=target,arrival_scale=end)
    if key=='angle':
        chi=dist(ae,1.);physical=c['rod']
        ang=physical/(ae*S(chi));flat=physical/(ae*chi)
        return ang-flat,dict(proper_transverse_rod=physical,angular_distance=ae*S(chi))
    side=c['side']
    # Equilateral spherical/hyperbolic triangle. Measured angle from embedded tangent vectors.
    if mode=='measured':
        if geom==0:co=.5
        else:
            C=(math.cos if geom>0 else math.cosh)(q*side)
            # At vertex A, tangent projections B-C_AB A and C-C_AC A.
            dot=(C-C*C)*(1 if geom>0 else -1); norm=(1-C*C)*(1 if geom>0 else -1)
            co=dot/norm
    else:
        C=(math.cos if geom>0 else math.cosh)(q*side) if geom else 1.
        co=C/(1+C)
    return 3*math.acos(co)-math.pi,dict(surveyed_geodesic_side=side,local_cosine=co)
