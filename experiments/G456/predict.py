"""Forecast from observed density moments, the ordered contact list and instrument operations."""
import cmath
import math

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def rotate(r,axis,angle):
    c,s=math.cos(angle),math.sin(angle)
    return tuple(c*x+s*y+(1-c)*dot(r,axis)*n for x,y,n in zip(r,cross(axis,r),axis))
def qmul(g,h):
    a,b=g; c,d=h
    return (a*c-dot(b,d),tuple(a*x+c*y+z for x,y,z in zip(d,b,cross(b,d))))
def action(cal):
    return math.asin(math.sqrt(cal['one_contact_transfer_probability']))/cal['reference_area']
def axes(gates,cal):
    for name,area in gates:
        axis={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[name]
        yield axis,action(cal)*area if name!='Z' else cal['stark_angle_per_area']*area

def forecast(kind,case,cal,rival=False):
    if kind.startswith('dimer_'): return dimer_forecast(kind,case,cal,rival)
    if kind.startswith('marker_'): return marker_forecast(kind,case,cal,rival)
    x,z=case['pair_X'],case['site_Z']
    y=0 if 'signed_current' not in case else case['signed_current']
    if rival and kind=='ramsey': x=0 if case['contacts'] else x
    if rival and kind=='hidden': y=0.5*x
    r=(x,y,z)
    gates=list(case['contacts'])
    if rival and kind=='order': gates=sorted(gates,key=lambda g:g[0])
    if kind in ('ramsey','order','fullramsey'):
        h=(1,(0,0,0))
        for n,a in axes(gates,cal):
            h=qmul((math.cos(a),tuple(math.sin(a)*v for v in n)),h)
        if rival and kind=='fullramsey': r=(x,0,z)
        return -dot(h[1],r)
    for j,(n,a) in enumerate(axes(gates,cal),1):
        r=rotate(r,n,2*a)
        if kind=='hopping' and rival: r=(0,0,r[2])
        if kind=='tag' and j==case['tag_after']:
            eta=case['tag_strength']
            factor=0 if rival and eta>0 else math.sqrt(1-eta**2)
            r=(r[0]*factor,r[1]*factor,r[2])
    return (1+r[2])/2

def marker_forecast(kind,case,cal,rival):
    gates=list(axes(case['contacts'],cal)); r=(0,0,case['site_Z'])
    hs=[(math.cos(a),tuple(math.sin(a)*v for v in n)) for n,a in gates]
    h=(1,(0.,0.,0.))
    for g in hs: h=qmul(g,h)
    overlap=complex(h[0],-dot(h[1],r))
    if kind in ('marker_echo','marker_phase'):
        if rival:
            overlap=1+0j
            for g in hs: overlap*=complex(g[0],-dot(g[1],r))
        return overlap.real if kind=='marker_echo' else overlap.imag
    active=r
    for n,a in gates:
        active=rotate(active,n,2*a)
        if rival and kind=='marker_energy':active=(0,0,active[2])
    m=tuple((i+j)/2 for i,j in zip(r,active))
    if kind=='marker_energy':return cal['marker_gap']*(1-m[2])/2
    axis={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[case['marker_analyzer']]
    # P(clock X+, marker n+) = [1+<X>+<n>+<X n>]/4
    if rival:return (1+overlap.real)*(1+dot(m,axis))/4
    xn=h[0]*dot(r,axis)+dot(cross(axis,h[1]),r)
    return (1+overlap.real+dot(m,axis)+xn)/4

def dimer_forecast(kind,c,cal,rival):
    U=c['U'];t0=cal['bare_hop']
    specimen=cal['specimens'][c['specimen']]
    if kind=='dimer_scale' and rival:specimen=cal['specimens']['reference']
    L0=cal['ruler_rest_span']
    alpha=(t0-specimen['hop_at_unit_extension'])
    spring=1/specimen['empty_extension_under_unit_force']
    def equilibrium(F):
        lo,hi=-2.7,2.7
        for _ in range(100):
            x=(lo+hi)/2;t=t0-alpha*x
            electronic=8*alpha*t/math.hypot(U,4*t) if c['state']=='singlet' else 0
            if rival and kind in ('dimer_span','dimer_compliance'):electronic=0
            if spring*x+electronic>F:hi=x
            else:lo=x
        return (lo+hi)/2
    if kind in ('dimer_span','dimer_scale'):return L0+equilibrium(c['load'])
    if kind=='dimer_compliance':
        f=c['load'];delta=cal['dither']
        return (equilibrium(f+delta)-equilibrium(f-delta))/(2*delta)
    t=t0-alpha*c['clamp_extension'];time=math.pi/(2*t)
    d=math.hypot(U,4*t);J=(d-U)/2
    if kind=='dimer_clock' and rival:
        J=cal['reference_exchange_gap']* (t/t0)**2 *cal['reference_U']/U
    if kind=='dimer_quench' and not rival:
        ti=t0-alpha*c['initial_clamp']
        p=(1+(U*U+16*ti*t)/(math.hypot(U,4*ti)*d))/2
        return p*math.sin(J*time)-(1-p)*math.sin((U+d)*time/2)
    return math.sin(J*time)
