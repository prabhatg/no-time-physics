"""Independent null-fluid propagation and local instruments in the held geometry."""
from common import *
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.integrate import quad

def solve(fun,span,y,tol,**kwargs):
    s=solve_ivp(fun,span,y,method='DOP853',rtol=tol,atol=tol/30,**kwargs)
    if not s.success:raise ValueError(s.message)
    return s

class Shell:
    def __init__(self,e,tol):
        self.tol=tol
        # Proper emitting energy increments satisfy dm = -sqrt(f_inner_face)*de.
        self.end=(solve(lambda en,m:[-math.sqrt(f(m[0],A))],(0,e),[M0],tol).y[0,-1]
                  if e>0 else M0)
        self.drop=M0-self.end
        self.fluid=solve(lambda u,v:[self.slope(u)],(0,D),[M0],tol,dense_output=True)
    def slope(self,u):
        return -6*self.drop*u*(D-u)/D**3 if 0<u<D else 0.
    def m(self,u):
        if u<=0:return M0
        if u>=D:return self.end
        return self.fluid.sol(u)[0]
    def lapse(self,u,r):
        return math.sqrt(1-2*self.m(u)/r)
    def elapsed(self,r,lo,hi):
        return quad(lambda u:self.lapse(u,r),lo,hi,points=[t for t in (0,D) if lo<t<hi],epsabs=self.tol)[0]
    def interval(self,b,stop,launch,steady=None):
        def hit(u,y):return y[0]-stop
        hit.direction=-1;hit.terminal=True
        def ray(u,y):
            m=self.m(u) if steady is None else steady
            return [-.5*(1-2*m/y[0]),math.sqrt(1-2*m/b)]
        rec=solve(ray,(launch,launch+15),[b,0],self.tol,events=hit,max_step=.08)
        if len(rec.t_events[0])!=1:raise RuntimeError('reflector crossing missing')
        return rec.y_events[0][0,1]
    def rod(self,m,lo,hi):
        def crossing(l,y):return y[0]-hi
        crossing.terminal=True;crossing.direction=1
        s=solve(lambda l,r:[math.sqrt(1-2*m/r[0])],(0,8),[lo],self.tol,events=crossing,max_step=.09)
        return s.t_events[0][0]
    def meter(self,r):
        s=solve(lambda u,v:[-self.slope(u)/self.lapse(u,r)],(0,D),[0.],self.tol,max_step=.06)
        return s.y[0,-1]

def readout(k,e,b,bond,heat,tol):
    shell=Shell(e,tol);out={}
    if k=='T150':
        for r in SITES:
            def states(active):
                def rhs(u,y):
                    N=shell.lapse(u,r) if active else math.sqrt(f(M0,r))
                    q,p,g,z,proper=y
                    return [7*N*p,-7*N*q,0j,15j*N*z,N]
                s=solve(rhs,(0,D),np.array([1,0,1/math.sqrt(2),1/math.sqrt(2),0],complex),tol)
                q,p,g,z,t=s.y[:,-1];return [q-1j*p,2*g.conjugate()*z,t.real]
            on=states(True);base=states(False)
            for key,o,c in zip(('spring','doublet','signed_interval'),on,base):
                out[f'r{r}/{key}']=o-c
    elif k=='T151':
        for r in SITES:
            for frac in (.35,.85):
                u=frac*D;delta=1e-4
                def freq(v):return shell.elapsed(r,v-delta,v+delta)/shell.elapsed(b,v-delta,v+delta)
                out[f'r{r}/freq{frac}']=freq(u)-freq(-1)
            for start in (-1.35,-.40):
                out[f'r{r}/echo{start}']=shell.interval(b,r,start)-shell.interval(b,r,start,M0)
    elif k=='G213':
        for r in SITES:
            on=shell.rod(shell.end,r,b);off=shell.rod(M0,r,b)
            out[f'r{r}/rod']=(round(on*1e6)-round(off*1e6))/1e6
            on=shell.interval(b,r,0,shell.end);off=shell.interval(b,r,0,M0)
            out[f'r{r}/radar']=(round(on*1e7)-round(off*1e7))/1e7
    else:
        emitter=shell.meter(A);received=shell.meter(b)
        # Two faces of the outer thin shell give its local proper energy shift.
        shell_initial=b*(math.sqrt(f(M0,b))-math.sqrt(f(MEXT,b)))
        shell_final=shell_initial+received
        external_final=b/2*(1-(math.sqrt(f(shell.end,b))-shell_final/b)**2)
        out={'source_proper_loss':emitter,'absorber_proper_gain':received,'bond_gain':bond*received,'heat_gain':heat*received,
             'annular_energy_flux':quad(lambda u:-shell.slope(u),0,D)[0],'exterior_mass_change':external_final-MEXT,
             'emitter_minus_receiver_proper':emitter-received}
        def curvature(m,r):
            h=1e-4
            # Static orthonormal radial tidal gradient -N_ll/N; use neighboring normal lapse slopes.
            def grad(x):return math.sqrt(f(m,x))*(math.sqrt(f(m,x+h))-math.sqrt(f(m,x-h)))/(2*h)
            return -(grad(r+h)-grad(r-h))/(2*h)
        out['exterior_radial_tide']=curvature(external_final,4)-curvature(MEXT,4)
        for r in (1.4,2.75):
            before,after=(M0,shell.end) if r<b else (MEXT,external_final)
            out[f'r{r}/radial_tide']=curvature(after,r)-curvature(before,r)
        def hit(t,y):return y[0]-b
        hit.direction=1;hit.terminal=True
        s=solve(lambda t,y:[1-2*M0/y[0],math.sqrt(f(M0,b))],(0,10),[A,0],tol,events=hit,max_step=.06)
        out['front_arrival']=s.y_events[0][0,1]
    return out

def bench():
    # These are observed terms and their own reported uncertainties from a public timing solution.
    y=json.loads(Path('timing-observed.json').read_text())
    intrinsic=y['pbdot_obs']-y['galactic_bias']
    out=[dict(layout='PSR',obs='pbdot_1e12',real=intrinsic,imag=0.,scale_lo=y['pbdot_intrinsic_sigma'],scale_hi=y['pbdot_intrinsic_sigma'])]
    for key in ('shapiro_range_us','shapiro_shape'):
        v,lo,hi=y[key];out.append(dict(layout='PSR',obs=key,real=v,imag=0.,scale_lo=lo,scale_hi=hi))
    return out

def benchmark_checks():
    x=json.loads(Path('timing-inputs.json').read_text());p=x['period_d']*86400;n=2*math.pi/p;e=x['eccentricity'];t=x['solar_time_s']
    def residual(masses):
        a,b=masses;M=a+b
        w=3*n*(t*M*n)**(2/3)/(1-e*e)
        g=e/n*(t*n)**(2/3)*b*(a+2*b)/M**(4/3)
        return [w*180/math.pi*365.25*86400-x['advance_deg_per_year'],1e3*(g-x['einstein_delay_s'])]
    s=root(residual,[1.4,1.4])
    if not s.success:raise ValueError(s.message)
    primary, companion=s.x
    total=(primary+companion)*t; reduced=primary*companion/(primary+companion)*t
    a=(total/n**2)**(1/3)
    def orbital_power(E):
        weight=1-e*math.cos(E); r=a*weight
        v2=total*(2/r-1/a);dr=n*a*e*math.sin(E)/weight
        return 8/15*reduced**2*total**2/r**4*(12*v2-11*dr**2)*weight/(2*math.pi)
    mean=quad(orbital_power,0,2*math.pi,epsabs=1e-40)[0]
    pbdot=-3*p*a/(reduced*total)*mean*1e12
    return dict(mean_power_vs_published_1e12=abs(pbdot-(-2.40263)),direct_two_mass_equation_residual=max(abs(z) for z in residual(s.x)),
                pulsar_mass_vs_rounded_published=abs(s.x[0]-1.438),
                companion_mass_vs_rounded_published=abs(s.x[1]-1.390))
def main():
    k=Path('experiment.txt').read_text().strip()
    if k=='G215':
        out=bench();ck=benchmark_checks()
        checks=[dict(test=t,residual=x,bound=.001,passed=int(x<.001)) for t,x in ck.items()]
    else:
        e,bond,heat=transfer();out=[];checks=[]
        for name,b in LAYOUTS.items():
            full=readout(k,e,b,bond,heat,2e-12);rough=readout(k,e,b,bond,heat,2e-9);zero=readout(k,0.,b,bond,heat,2e-12)
            refinement=max(abs(full[key]-rough[key]) for key in full)
            zero_residual=max(abs(v) for key,v in zero.items() if key!='front_arrival')
            for label,x in [('refinement',refinement),('zero_release',zero_residual)]:
                checks.append(dict(test=name+'/'+label,residual=x,bound=4e-6,passed=int(x<4e-6)))
            for key,val in full.items():
                z=complex(val);out.append(dict(layout=name,obs=key,real=z.real,imag=z.imag,scale_lo=0.,scale_hi=0.))
    write('instrument.csv',out);write('checks.csv',checks)
if __name__=='__main__':main()
