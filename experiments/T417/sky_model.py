"""Analytic first integrals and independent time stepping for a diagonal Bianchi I metric."""
import math


def integrate(f, start, stop, n):
    h = (stop-start)/n
    return h*(f(start)+f(stop)+sum((2 if i%2==0 else 4)*f(start+i*h) for i in range(1,n)))/3


def evolve(c, steps):
    p, k = c['exponents'], c['wavevector']
    start, stop = c['epochs']
    alpha = c['direction']
    # Evolve orthonormal photon momenta, material lengths and ideal matter-clock phase.
    v = list(k) + list(alpha) + [0.]
    def rhs(t,u):
        ph = u[:3]
        proper_rate = 1/math.sqrt(1+sum(z*z for z in ph))
        return [-a*z/t for a,z in zip(p,ph)] + [a*z/t for a,z in zip(p,u[3:6])] + [proper_rate]
    h = (stop-start)/steps
    for i in range(steps):
        t=start+i*h
        a=rhs(t,v)
        b=rhs(t+h/2,[x+h*y/2 for x,y in zip(v,a)])
        d=rhs(t+h/2,[x+h*y/2 for x,y in zip(v,b)])
        e=rhs(t+h,[x+h*y for x,y in zip(v,d)])
        v=[x+h*(A+2*B+2*D+E)/6 for x,A,B,D,E in zip(v,a,b,d,e)]
    return v

def directional(key,c,mode,steps):
    start, stop = c['epochs']
    k,p,ell = c['wavevector'],c['exponents'],c['direction']
    if mode == 'rival':
        p=[sum(p)/3]*3
    ratio = stop/start
    if mode == 'measured':
        u=evolve(c,steps)
        ph, rod, acc = u[:3],u[3:6],u[6]
    else:
        ph=[x*ratio**(-a) for x,a in zip(k,p)]
        rod=[x*ratio**a for x,a in zip(ell,p)]
        acc=integrate(lambda t:1/math.sqrt(1+sum(x*x*(t/start)**(-2*a) for x,a in zip(k,p))),start,stop,160)
    mag=math.hypot(*ph)
    if key=='traveler':
        return acc-(stop-start)/math.sqrt(1+sum(x*x for x in k))
    if key=='spectral':
        return mag/math.hypot(*k)-1
    if key=='linebeat':
        # Two independent photon trains, same start frequency; reflected/permuted second direction.
        if mode=='measured':
            b=evolve(dict(c,wavevector=k[1:]+k[:1]),steps)[:3]
        else:
            b=[x*ratio**(-a) for x,a in zip(k[1:]+k[:1],p)]
        return (mag-math.hypot(*b))/math.hypot(*k)
    if key=='direction':
        return ph[0]/mag-k[0]/math.hypot(*k)
    return math.hypot(*rod)-math.hypot(*ell)

def conf(a,b,p):
    if abs(p-1) < 1e-12:
        return math.log(b/a)
    return (b**(1-p)-a**(1-p))/(1-p)

def root(f,lo):
    hi=lo+0.5
    while f(hi)<0:
        hi=lo+2*(hi-lo)
        if hi>100: raise ValueError("No return in bracket")
    for _ in range(52):
        mid=(lo+hi)/2
        if f(mid)<0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def clockrun(c,axis,mode,steps,pair=False):
    p=c['exponents'][axis]
    start=c['epochs'][0]
    # A matched pair is fabricated to give the same registered round-trip time.
    # Its marked starting span is an independent preparation input to each forecast.
    L=c['separations'][axis] if pair else c['arm']
    fixed=c['mount']=='supported'
    def anchor(t):
        return L*(start/t)**p if fixed else L
    def distance(a,b):
        if mode=='measured':
            # RK/midpoint integration of dx/dt=t**(-p) in cosmic time.
            h=(b-a)/steps
            return h*sum((a+h*(j+.5))**(-p) for j in range(steps))
        return conf(a,b,p)
    current=start
    for _ in range(c['laps']):
        hit=root(lambda t:distance(current,t)-anchor(t),current)
        stop=root(lambda t:distance(hit,t)-anchor(hit),hit)
        current=stop
    return hit,stop,anchor(hit)*hit**p

def echo(key,c,mode,steps):
    axis=c['axis']
    start=c['epochs'][0]
    hit,end,span=clockrun(c,axis,mode,steps,key=='matched')
    base=c['arm']*start**c['exponents'][axis]
    if key=='atomticks':
        if mode=='rival': return 0.
        return c['atomic_hz']*((end-start)-2*c['laps']*base)
    if key=='cavityticks':
        if mode=='rival': return 0.
        return c['laps']-(end-start)/(2*base)
    if key=='spot':
        if mode=='rival': return base
        return span
    if key=='matched':
        axis2=(axis+1)%3
        hit2,end2,span2=clockrun(c,axis2,mode,steps,True)
        if mode=='rival': return (end-end2)/2
        return span-span2
    if mode=='rival': return (end-start)/(2*c['laps'])
    return span
