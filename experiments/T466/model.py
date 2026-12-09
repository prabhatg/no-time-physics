"""Bianchi I volume constraint with pressureless matter and shear energy."""
import math
from integrals import rk,simpson,bisect

def read(key,c,mode,n):
    D,s,T=c['dust'],c['shear'],c['gate']; S=sum(x*x for x in s)/6
    H0=math.sqrt(D+S); rival=mode=='rival'
    def vol(t):
        return (1+1.5*H0*t)**2 if rival else 1+3*H0*t+2.25*D*t*t
    def fields(V):
        H=math.sqrt((D+S)/V) if rival else math.sqrt(D/V+S/V**2)
        Hdot=-1.5*(D+S)/V if rival else -1.5*D/V-3*S/V**2
        j=c['axis'];tidal=Hdot-3*H*s[j]/V+(H+s[j]/V)**2
        return H,tidal
    def scales(t):
        V=vol(t)
        J=simpson(lambda h:1/vol(h),0,t,32)
        return [V**(1/3)*math.exp(x*J) for x in s]
    km=c['momentum'];u=c['orientation']; omega2=c['spring']; arm=.22
    def movie(t):
        def rhs(t,v):
            a=v[:3];V=math.prod(a);H,tidal=fields(V)
            dloga=[H+x/V for x in s]
            proper=1/math.sqrt(1+sum((k/x)**2 for k,x in zip(km,a)))
            signed=1/a[c['axis']]-1/a[(c['axis']+1)%3]
            return [x*y for x,y in zip(a,dloga)]+[proper,signed,v[6],tidal*v[5]-omega2*(v[5]-arm)]
        return rk(rhs,0,t,[1.,1.,1.,0.,0.,arm,0.],n)
    if key=='threshold':
        goal=c['volume_threshold']
        if H0==0:return None,dict(reason="no expansion to threshold")
        if mode=='measured':
            tau=bisect(lambda t:math.prod(movie(t)[:3])-goal,0,3.)
        else:tau=bisect(lambda t:vol(t)-goal,0,3.)
        return tau,dict(goal=goal)
    if mode=='measured':
        v=movie(T);a=v[:3];age=v[3]; fringe=math.sin(c['angular_frequency']*v[4]); R=v[5]
    else:
        a=scales(T)
        age=simpson(lambda t:1/math.sqrt(1+sum((k/x)**2 for k,x in zip(km,scales(t)))),0,T,64)
        def beats(t):
            a=scales(t);j=c['axis'];return 1/a[j]-1/a[(j+1)%3]
        fringe=math.sin(c['angular_frequency']*simpson(beats,0,T,64))
        R=rk(lambda t,v:[v[1],fields(vol(t))[1]*v[0]-omega2*(v[0]-arm)],0,T,[arm,0.],64)[0]
    if key=='transport':return age-T/math.sqrt(1+sum(x*x for x in km)),dict(initial_momentum=km)
    if key=='interfere':return fringe,dict(analyzer="sine quadrature",angular_frequency=c['angular_frequency'])
    if key=='diagonal':return math.sqrt(sum((x*k)**2 for x,k in zip(a,u)))-math.hypot(*u),dict(initial_span=math.hypot(*u),direction=u)
    return R-arm,dict(mark=R,static_length=arm)
