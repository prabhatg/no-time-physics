"""Dust thin shell with flat interior and exterior Schwarzschild mass."""
import math
from integrals import simpson,bisect,rk

def read(key,c,mode,n):
    # Geometric units G=c=1. v is dR/dtau, not coordinate velocity.
    m=c['m'];R=c['radius'];v=c['speed'];target=c['target']*R;det=4.5
    rival=mode=='rival'; numerical=mode=='measured'
    e=math.sqrt(1+v*v)-m/(2*R)
    mass=m*e; Mr=m*math.sqrt(1+v*v) if rival else mass
    def velocity(r):
        if rival:return math.sqrt(v*v+m*(1/r-1/R))
        return math.sqrt(max(0,(e+m/(2*r))**2-1))
    def accel(r):
        return -(m/(2*r*r))*(1 if rival else e+m/(2*r))
    def evolve(t):
        return rk(lambda t,s:[s[1],accel(s[0])],0,t,[R,-v],n or 80)
    def elapsed(stop):
        if numerical:
            hi=(R-stop)/v*1.05
            return bisect(lambda t:evolve(t)[0]-stop,0,hi,36)
        return simpson(lambda r:1/velocity(r),stop,R,100)
    if key=='gate':
        t=elapsed(target)
        return t-(R-target)/v,dict(shell_interval=t,start=R,stop=target)
    if key=='photons':
        inside_tau=elapsed(target); f=lambda r:1-2*Mr/r
        if numerical:
            def rhs(t,s):
                r,w,_=s
                return w,accel(r),math.sqrt(w*w+f(r))/f(r)
            coords=rk(rhs,0,inside_tau,[R,-v,0.],n)
            flight=R-target+2*Mr*math.log((R-2*Mr)/(target-2*Mr))
            arrival=math.sqrt(f(det))*(coords[2]+flight)
        else:
            arrival=math.sqrt(f(det))*simpson(lambda r:(math.sqrt(velocity(r)**2+f(r))/velocity(r)+1)/f(r),target,R,100)
        flat=(R-target)*(math.sqrt(1+v*v)/v+1)
        return arrival-flat,dict(reference_radius=det,clock=arrival)
    if key=='exterior':
        if numerical:
            # Solve the original unsquared junction constraint for ADM mass.
            if m==0: measured=0.
            else:measured=bisect(lambda M: math.sqrt(1+v*v)-math.sqrt(1+v*v-2*M/R)-m/R,0,.45*R)
        else:measured=Mr
        return measured-m*math.sqrt(1+v*v),dict(adm=measured,rest=m)
    if key=='fixedage':
        tau=c['age'];flat=R-v*tau
        if numerical: rr=evolve(tau)[0]
        else:rr=bisect(lambda rr:elapsed(rr)-tau,R-.45*R,R-.0000001)
        return 2*math.pi*(rr-flat),dict(areal_radius=rr,flat_radius=flat)
    outer=R*c['apocenter']
    W=m*(1/R-1/outer)
    if m==0:return 0.,dict(target=outer)
    if numerical:
        vcrit=bisect(lambda w: math.sqrt(1+w*w)-m/(2*R)-(1-m/(2*outer)),0,1.)
    else:vcrit=math.sqrt(W) if rival else math.sqrt(W+W*W/4)
    return vcrit,dict(target=outer)
