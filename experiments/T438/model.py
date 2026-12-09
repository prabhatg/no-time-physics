"""B165. Two-state charged Hubbard singlet driving a finite spring."""
import math
import cmath
import numpy as np
from scipy.integrate import solve_ivp

def moments(c):
    a,b=c
    return (2*(a.conjugate()*b).real,2*(a.conjugate()*b).imag,abs(a)**2-abs(b)**2)

def initial(q,s,c):
    h=-2*(c['hop']-c['alpha']*q);z=-s['U']/2
    if s['prep']=='site':return (1+0j,0j)
    if s['prep']=='transverse':return (2**-.5+0j,2**-.5+0j)
    if s['prep']=='negative':return (2**-.5+0j,-2**-.5+0j)
    a,b=-h,z+math.hypot(h,z)
    n=math.hypot(a,b);return (a/n+0j,b/n+0j)

def beam(s,c,mode,dt):
    q,v=s['q'],s['v']
    wave=initial(q,s,c);initial_wave=wave
    k=c['k'];alf=c['alpha'];U=s['U'];M=s['M']
    hb=c['reference_gap']*c['reference_gate']/c['reference_phase']
    if mode=='action':hb*=1+.3*(s['U']/c['reference_U']-1)
    freeze_x=moments(wave)[0]
    target=s['end'];time=0.;crossed=False
    while time<target-1e-14:
        step=min(dt,target-time)
        old=(q,v,wave,time)
        q,v,wave=advance(q,v,wave,step,k,alf,U,M,hb,s,c,mode,freeze_x)
        if s['trigger'] and q>=s['trigger'] and old[0]<s['trigger']:
            lo=0.;hi=step
            for _ in range(33):
                middle=(lo+hi)/2
                qe,ve,ce=advance(*old[:3],middle,k,alf,U,M,hb,s,c,mode,freeze_x)
                if qe>=s['trigger']:hi=middle
                else:lo=middle
            q,v,wave=advance(*old[:3],(lo+hi)/2,k,alf,U,M,hb,s,c,mode,freeze_x)
            time=old[3]+(lo+hi)/2;crossed=True;break
        time+=step
    if s['trigger'] and not crossed:raise ValueError('Missing physical gate')
    return metrics(q,v,wave,initial_wave,time,s,c)

def advance(q,v,w,h,k,alpha,U,M,hbar,s,c,mode,initial_X):
    # Exact subflows for the drift, spring potential, and coherent electronic contact.
    v+=(s['force']-k*q)*h/(2*M)
    q+=h*v/2
    bx,by,bz=moments(w)
    hx=-2*(c['hop']-alpha*q);hz=-U/2;gap=math.hypot(hx,hz)
    nx=hx/gap;nz=hz/gap;angle=gap*h/hbar
    si=math.sin(2*angle);co=math.cos(2*angle);omega=2*gap/hbar
    intx=bx*si/omega-nz*by*(1-co)/omega+nx*(nx*bx+nz*bz)*(h-si/omega)
    if mode=='passive':intx=0.
    if mode=='constantforce':intx=h*initial_X
    v-=s['population']*2*alpha*intx/M
    a,b=w;z=cmath.exp(-1j*U*h/(2*hbar));cs=math.cos(angle);ss=-1j*math.sin(angle)
    w=(z*(cs*a+ss*(nz*a+nx*b)),z*(cs*b+ss*(nx*a-nz*b)))
    q+=h*v/2
    v+=(s['force']-k*q)*h/(2*M)
    return q,v,w

def metrics(q,v,w,w0,t,s,c):
    bx,_,bz=moments(w)
    mech=.5*s['M']*v*v+.5*c['k']*q*q-s['force']*q
    e0=.5*s['M']*s['v']**2+.5*c['k']*s['q']**2-s['force']*s['q']
    el=-2*(c['hop']-c['alpha']*q)*bx+s['U']*(1-bz)/2
    x0,y0,z0=moments(w0)
    el0=-2*(c['hop']-c['alpha']*s['q'])*x0+s['U']*(1-z0)/2
    return {'site':abs(w[1])**2,'fringe':sum(x.conjugate()*y for x,y in zip(w0,w)).imag,'span':c['L']+q,'work':mech-e0,'energy_drift':mech-e0+s['population']*(el-el0),'gate':t}

def observed(s,c,refine=False):
    # Full complex-amplitude Schrödinger/Newton evaluator with an adaptive event root.
    q=s['q'];v=s['v']
    w=initial(q,s,c);y=np.array([q,v,w[0].real,w[0].imag,w[1].real,w[1].imag])
    def rhs(t,y):
        q,v,a,aa,b,bb=y
        hop=c['hop']-c['alpha']*q
        return (v,(s['force']-c['k']*q-4*c['alpha']*s['population']*(a*b+aa*bb))/s['M'],
                -2*hop*bb/.9,2*hop*b/.9,(-2*hop*aa+s['U']*bb)/.9,(2*hop*a-s['U']*b)/.9)
    def event(t,y):return y[0]-s['trigger']
    event.terminal=True;event.direction=1
    sol=solve_ivp(rhs,[0,s['end']],y,method='DOP853',rtol=1e-12 if refine else 3e-10,atol=1e-14 if refine else 2e-12,events=event if s['trigger'] else None)
    if not sol.success or (s['trigger'] and len(sol.t_events[0])==0):raise ValueError('Unreturned numerical integration')
    q,v,a,b,e,f=sol.y[:,-1]
    return metrics(q,v,(complex(a,b),complex(e,f)),w,sol.t[-1],s,c)

def score(kind,s,c,mode):
    if kind=='hidden':
        # Pure subensembles share one distribution of q and of local Bloch vectors.
        prep=[]
        for sign in (1,-1):
            for sn in ((1,-1) if mode=='candidate' else (sign,)):
                x=dict(s,q=sign*s['amplitude'],prep='transverse' if sn>0 else 'negative')
                prep.append(x)
        mode='coherent'
    else:
        prep=[s]
    if mode=='rival' and kind=='span':
        # Instantaneous lower-state force balance in the adiabatic, massless approximation.
        from scipy.optimize import brentq
        def balance(q):
            bx=moments(initial(q,dict(s,prep='ground'),c))[0]
            return c['k']*q+2*c['alpha']*s['population']*bx-s['force']
        return c['L']+brentq(balance,-5,5)
    prop={'site':'passive','fringe':'action','work':'constantforce','hidden':'coherent'}.get(kind,'coherent') if mode=='rival' else 'coherent'
    vals=[]
    for t in prep:
        m=beam(t,c,prop,.002)
        vals.append(m['site' if kind=='hidden' else kind])
    return sum(vals)/len(vals)

def observe(kind,s,c,refine=False):
    prep=[s] if kind!='hidden' else [dict(s,q=z*s['amplitude'],prep='transverse' if s['parity']*z>0 else 'negative') for z in (1,-1)]
    raw=[observed(x,c,refine) for x in prep]
    tag='site' if kind=='hidden' else kind
    return sum(r[tag] for r in raw)/len(raw),raw
