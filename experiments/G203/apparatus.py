"""Independent Einstein pressure-isotropy solver and dynamical instrument readouts."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from common import *

class Interior:
    def __init__(self,c,a,tol=2e-11):
        self.c,self.a,self.tol=c,a,tol
        self.den=1-.6*a
        # Integrate the Hamiltonian mass constraint outwards from a regular centre.
        self.absmass=solve_ivp(lambda r,y:[3*c*r*r*(1-a*r*r)/self.den],(0,1),[0.],rtol=tol,atol=tol/100,method='DOP853',dense_output=True,max_step=.08).sol
        self.source_mass=float(self.absmass(1)[0])
        def isotropy(x,y):
            n,w=y
            f=self.invl(x)
            dm3=-1.2*c*a*x/self.den
            return (x*w/f,dm3*n/f)
        # Continuity of lapse and its normal derivative across a pressure-free surface.
        self.solution=solve_ivp(isotropy,(1.,0.),[self.invl(1),c],rtol=tol,atol=tol/100,method='DOP853',dense_output=True,max_step=.08).sol
    def mass(self,x):
        return float(self.absmass(x)[0]) if x<=1 else self.source_mass
    def invl(self,x):
        return math.sqrt(1-2*self.mass(x)/x) if x>1e-10 else 1.
    def nw(self,x):
        if x>1: return self.invl(x),self.source_mass/x**3
        return tuple(self.solution(x))
    def log_slope(self,x):
        n,w=self.nw(x); return x*w/(n*self.invl(x))
    def density(self,x):
        return 3*self.c*(1-self.a*x*x)/(4*math.pi*self.den) if x<=1 else 0.
    def pressure(self,x):
        n,w=self.nw(x)
        m3=self.mass(x)/x**3 if x>1e-5 else self.c/self.den*(1-.6*self.a*x*x)
        return (self.invl(x)*w/n-m3)/(4*math.pi)

def integrator(fn,span,y,tol,**kw):
    return solve_ivp(fn,span,y,method='DOP853',rtol=tol,atol=tol/100,**kw)

def clock_pair(o,x,stress):
    n=o.nw(x)[0]; end=2*TAU/o.nw(1)[0]
    def rhs(_,v):
        # Two separately represented oscillators: phase-space spring (q,p)
        # and Schrödinger amplitudes b0,b1 in a two-level transition.
        q,p,b0,b1=v; w=2*n*(1+.2*o.pressure(x)/o.density(0) if stress else 1)
        return [n*p,-n*q,0j,1j*w*b1]
    sol=integrator(rhs,(0,end),np.array([1.,0.,1/math.sqrt(2),1/math.sqrt(2)],complex),o.tol)
    q,p,b0,b1=sol.y[:,-1]
    return {'spring':q-1j*p,'doublet':2*b0.conjugate()*b1}

def falling(o,stop):
    E=o.nw(1)[0]
    def geodesic(_,q):
        x,v,t,cs,sn=q
        m=o.mass(x);f=o.invl(x)**2
        dlnL=(4*math.pi*x*o.density(x)-m/x**2)/f
        n=o.nw(x)[0]
        acceleration=-dlnL*v*v-f*o.log_slope(x)*(E/n)**2
        return [v,acceleration,E/n**2,-sn,cs]
    def crossing(_,q):return q[0]-stop
    crossing.terminal=True;crossing.direction=-1
    sol=integrator(geodesic,(0.,16.),[1.,0.,0.,1.,0.],o.tol,events=crossing,max_step=.12)
    if len(sol.t_events[0])!=1:raise ValueError('No crossing found')
    tau=float(sol.t_events[0][0]);x,v,t,c,s=sol.y_events[0][0]
    ray=integrator(lambda x,y:[1/(o.nw(x)[0]*o.invl(x))],(stop,1),[t],o.tol)
    recv=float(ray.y[0,-1])*E
    ref=integrator(lambda _,u:[-2*u[1],2*u[0]],(0,recv),[1,0],o.tol)
    return {'falling_phase':complex(c,s),'receipt_phase':complex(*ref.y[:,-1]),'proper_interval':tau,'receipt_interval':recv}

def material_and_light(o,lo):
    def hit(_,v): return v[0]-1
    hit.direction=1;hit.terminal=True
    def length(_,v):return [o.invl(v[0])]
    def ray(_,v):
        x=v[0];return [o.nw(x)[0]*o.invl(x)]
    rod=integrator(length,(0,6),[lo],o.tol,events=hit,max_step=.02).t_events[0][0]
    to_surface=integrator(ray,(0,6),[lo],o.tol,events=hit,max_step=.02).t_events[0][0]
    radar=2*to_surface*o.nw(1)[0]
    # Independent local ruler with 1/4096-R tick versus a surface clock.
    return {'rod_excess':round(4096*rod)/4096-(1-lo),
            'radar_excess':round(65536*radar)/65536-2*(1-lo)}

def tidal(o,r,scale):
    # Symmetric derivative of the normal lapse gradient; evaluate a finite gradiometer.
    h=scale
    dplus=(r+h)*o.nw(r+h)[1];dminus=(r-h)*o.nw(r-h)[1]
    N,w=o.nw(r);b=o.invl(r)
    kr=-b*(dplus-dminus)/(2*h*N);kt=-b*w/N
    return {'radial':kr,'transverse':kt,'trace':kr+2*kt}

def orbit(o,x):
    M=o.mass(1)
    v0=1/x
    ell2=M*x*x/(x-3*M)
    def rhs(_,v):return [v[1],M/ell2+3*M*v[0]**2-v[0]]
    def pericentre(phi,v):return v[1]
    pericentre.direction=-1
    orbit=integrator(rhs,(0,25),[v0*(1+1e-4),0.],o.tol,events=pericentre,max_step=.08)
    t=orbit.t_events[0]
    if len(t)<2: raise ValueError('Insufficient apses')
    return {'apsidal_excess':t[1]-t[0]-TAU,'surface_z':1/o.nw(1)[0]-1}

def synth(kind,refined):
    records=[]; diagnostic=[]
    for s in STRENGTHS:
        for label,a in PROFILES.items():
            obj=Interior(s,a,2e-12 if refined else 2e-10)
            for x in np.linspace(0,1,11):
                n,w=obj.nw(x); diagnostic.append(dict(s=s,profile=label,r=x,m=obj.mass(x),lapse=n,radial_factor=1/obj.invl(x),density=obj.density(x),pressure=obj.pressure(x)))
            for x in ((1.75,3.) if kind=='G205' else POINTS+((1.6,) if kind=='G204' else ())):
                for stress in ((False,True) if kind=='T140' else (False,)):
                    if kind=='T140':v=clock_pair(obj,x,stress)
                    elif kind=='T141':v=falling(obj,x)
                    elif kind=='G203':v=material_and_light(obj,x)
                    elif kind=='G204':v=tidal(obj,x,.0001 if refined else .0004)
                    else:v=orbit(obj,x)
                    for obs,z in v.items():
                        re,im=term(z)
                        records.append(dict(key=key(s,x,obs),world=label+('-pressure' if stress else ''),obs=obs,real=re,imag=im))
    return records,diagnostic

def controls():
    o=Interior(.20,0); surf=o.nw(1)[0]
    rs=np.linspace(.001,1,31)
    closed=max(abs(o.nw(x)[0]-(3*surf-math.sqrt(1-.4*x*x))/2) for x in rs)
    analytic_p=max(abs(o.pressure(x)-o.density(0)*(math.sqrt(1-.4*x*x)-surf)/(3*surf-math.sqrt(1-.4*x*x))) for x in rs)
    o=Interior(.20,.9)
    trace=max(abs(tidal(o,x,.0001)['trace']+4*math.pi*(o.density(x)+3*o.pressure(x))) for x in POINTS)
    flat=Interior(0,0)
    flat_error=max(abs(flat.nw(x)[0]-1)+abs(flat.invl(x)-1) for x in rs)
    # A body released from rest has no inward motion when density vanishes.
    return {'closed_lapse':closed,'closed_pressure':analytic_p,'curvature_trace':trace,'flat_metric':flat_error,'flat_rest_acceleration':abs(flat.log_slope(1))}

if __name__=='__main__':
    kind=Path('experiment.txt').read_text().strip()
    low,_=synth(kind,False);high,src=synth(kind,True)
    delta=max(abs(complex(a['real'],a['imag'])-complex(b['real'],b['imag'])) for a,b in zip(low,high,strict=True))
    write('instrument.csv',high);write('sources.csv',src)
    checks=controls(); checks['numerical_refinement']=delta
    write('checks.csv',[dict(check=k,residual=v,bound=2e-5,passed=int(v<2e-5)) for k,v in checks.items()])
