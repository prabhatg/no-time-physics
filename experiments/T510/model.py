"""A finite ingoing Vaidya slab between two supported spherical shells."""
import math
from integrals import simpson,rk,bisect

def read(key,c,mode,n):
    a,b,E=c['a'],c['b'],c['energy']; m0=c['middle']; mc=c['core']; M=c['total']
    q=0. if mode=='rival' else c['skew']
    width=c['duration'];t=c['t'];gate=c['gap'];fine=mode=='measured'
    def flux(v):
        x=v/width
        if not 0<x<1:return 0.
        return E/width*6*x*(1-x)*(1+q*(2*x-1))
    def m(v):
        x=min(1.,max(0.,v/width))
        if fine:return m0+simpson(flux,0,x*width,6)
        return m0+E*(3*x*x-2*x**3-3*q*x*x*(1-x)**2)
    def mass_at(r):return m(t+r)
    def integ(f,x,y):
        # Split launch boundaries; candidate Simpson and evaluator composite Gauss.
        cuts=[x]+[s for s in (0,width) if x<s<y]+[y]
        total=0.
        for l,h in zip(cuts,cuts[1:]):
            if fine:
                step=(h-l)/n
                total+=sum(step/2*(f(l+step*(i+.5-.5/math.sqrt(3)))+f(l+step*(i+.5+.5/math.sqrt(3)))) for i in range(n))
            else:total+=simpson(f,l,h,80)
        return total
    def rate(r,v):return math.sqrt(1-2*m(v)/r)
    v0=t+a; v1=v0+gate
    mid0=lambda r:math.sqrt(1-2*m0/r)
    tau=lambda r:integ(lambda v:rate(r,v),v0,v1)
    if key=='crests':
        return tau(a)/tau(b)-mid0(a)/mid0(b),dict(inner_proper=tau(a),outer_proper=tau(b),v_emit=v0)
    if key=='atom':
        k,om=c['fluence_gain'],c['omega']
        def dphase(v):return om*rate(a,v)+k*flux(v)/(4*math.pi*a*a*rate(a,v))
        phase=integ(dphase,v0,v1)
        return math.sin(phase)-math.sin(om*mid0(a)*gate),dict(phase_radians=phase,inner_proper=tau(a))
    if key=='echo':
        # Incoming leg is v=constant. Outgoing leg obeys dr/dv=f/2.
        def stop(start,base=False):
            def mass(v):return m0 if base else m(v)
            if fine:
                # Advance v using areal radius as the independent integration variable.
                return rk(lambda r,s:[2/(1-2*mass(s[0])/r)],a,b,[start],n)[0]
            def position(end):return rk(lambda v,s:[(1-2*mass(v)/s[0])/2],start,end,[a],80)[0]
            return bisect(lambda x:position(x)-b,start,start+4*(b-a))
        end=stop(v0);end0=stop(v0,True)
        e=integ(lambda v:rate(b,v),v0,end)
        return e-mid0(b)*(end0-v0),dict(v_return=end,receiver_interval=e)
    if key=='marks':
        # Integrate along the spacelike cut t=v-r, including radii inside the front.
        def element(r):return math.sqrt(1+2*mass_at(r)/r)-math.sqrt(1+2*m0/r)
        if fine:
            h=(b-a)/n
            val=sum(h*element(a+(i+.5)*h) for i in range(n))
        else:val=simpson(element,a,b,96)
        return val,dict(mark_low=a,mark_high=b,synchronous_cut_t=t)
    md,mr=mass_at(b),mass_at(a)
    donor=M-md;receiver=mr-mc
    radiation=integ(flux,t+a,t+b) if fine else md-mr
    return radiation,dict(donor_gravitating_budget=donor,receiver_gravitating_budget=receiver,in_flight=radiation,closure_error=donor+receiver+radiation-(M-mc))
