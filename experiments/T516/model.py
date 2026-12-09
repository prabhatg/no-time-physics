"""Equatorial Kerr ring clocks and local geodesic orbits. Geometric units."""
import math
from integrals import simpson

def read(key,c,mode,n):
    M=c['mass'];a=0 if mode=='rival' else c['spin']; r=c['r']; measured=mode=='measured'
    def metric(x,spin):
        D=x*x-2*M*x+spin*spin
        return -1+2*M/x,-2*M*spin/x,x*x+spin**2*(1+2*M/x),x*x/D
    def rates(spin):
        A,B,C,_=metric(r,spin)
        if measured:
            h=r/(32*n)
            lp=metric(r+h,spin);lm=metric(r-h,spin)
            d,e,f=((lp[i]-lm[i])/(2*h) for i in range(3))
            q=math.sqrt(e*e-f*d)
            return (-e+q)/f,(-e-q)/f
        return tuple(sign*math.sqrt(M)/(r**1.5+sign*spin*math.sqrt(M)) for sign in (1,-1))
    def lapse(spin,w):
        A,B,C,_=metric(r,spin)
        return math.sqrt(-A-2*B*w-C*w*w)
    if key=='conjunction':
        wp,wm=rates(a);T=2*math.pi/(wp-wm)
        return T*(lapse(a,wp)-lapse(a,wm)),dict(conjunction_coordinate_time=T,prograde_proper=T*lapse(a,wp),retrograde_proper=T*lapse(a,wm))
    if key=='sagnac':
        w=c['station']
        def split(spin):
            A,B,C,_=metric(r,spin)
            if measured:
                d=math.sqrt(B*B-A*C);up=(-B+d)/C;down=(-B-d)/C
                return 2*math.pi*lapse(spin,w)*(1/(up-w)-1/(w-down))
            return 4*math.pi*(B+C*w)/lapse(spin,w)
        return split(a)-split(0.),dict(station_rate=w,delay=split(a),monopole_delay=split(0.))
    if key=='rings':
        def ratio(spin):
            hi=r+c['gap'];h=(hi-r)/n if n else 0
            g=lambda x:math.sqrt(metric(x,spin)[3])
            dr=sum(h*g(r+(i+.5)*h) for i in range(n)) if measured else simpson(g,r,hi,64)
            C=lambda x:2*math.pi*math.sqrt(metric(x,spin)[2])
            return (C(hi)-C(r))/dr
        return ratio(a)-ratio(0.),dict(ring_gap=c['gap'],caliper_slope=ratio(a))
    def freq(spin):
        w=rates(spin)[0];s=lapse(spin,w)
        if not measured:
            return w*w/s**2*(1-6*M/r+8*spin*math.sqrt(M)/r**1.5-3*spin**2/r**2)
        A,B,C,_=metric(r,spin);en=-(A+B*w)/s;L=(B+C*w)/s
        def potential(x):
            return (en*(x*x+spin*spin)-spin*L)**2-(x*x-2*M*x+spin*spin)*(x*x+(L-spin*en)**2)
        h=r/(2*n)
        # Five-point second derivative exact for the quartic radial potential.
        Rpp=(-potential(r+2*h)+16*potential(r+h)-30*potential(r)+16*potential(r-h)-potential(r-2*h))/(12*h*h)
        return -Rpp/(2*r**4)
    return freq(a)-freq(0.),dict(orbit=r,proper_epicycle_squared=freq(a))
