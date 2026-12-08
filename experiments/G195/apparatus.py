"""Forward instrument and published records. Independent of forecast.py."""
import json
from math import sqrt, pi, cos, sin, log, exp, expm1
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from common import P, ID, ARC, cases, worlds, write


def simulate(world,case,ch,tol):
    obs=[]
    def mark(label,x,v): obs.append(dict(record=label,index=float(x),value=float(v)))
    H=P["H0"];c=P["c_kms"];k=H/P["Mpc_km"]*P["year_s"]*1e9
    om=1. if world=="dust" else .3
    def hub(a): return k*sqrt(om/a**3+1-om)
    def integrate(fun,t,y,event=None,dense=True):
        s=solve_ivp(fun,t,y,rtol=tol,atol=tol*1e-2,method="DOP853",events=event,dense_output=dense)
        if not s.success: raise ArithmeticError(s.message)
        return s
    if ID=="G195":
        pub=json.load(open("published.json"))
        p=pub["chronometer" if case=="chronometer" else "BAO"]
        for j,(label,value) in enumerate(p.items()):
            if isinstance(value,(float,int)):mark(label,j,value)
        return p["H"] if case=="chronometer" else p["DM"]/p["DH"],obs
    if ID=="G194":
        zl,zs=P["lens_pairs"][int(case[-1])-1]
        def ray_until(z):
            def stop(t,u): return u[0]-1/(1+z)
            stop.terminal=True
            s=integrate(lambda t,u:[u[0]*hub(u[0]),-1/u[0]],(0,-14),[1.,0.],stop)
            return s.y_events[0][0][1]*c*P["year_s"]*1e9/P["Mpc_km"]
        cl,cs=ray_until(zl),ray_until(zs)
        for j,v in enumerate([cl,cs]):mark("ray_comoving_Mpc",j,v)
        # Work in arcseconds for image solving and potential integration.
        lam=P["sheet_lambda"] if world=="mass_sheet" else 1.
        t=P["einstein_arcsec"];beta=lam*t*P["source_fraction"]
        def alpha(x): return lam*t*(1 if x>=0 else -1)+(1-lam)*x
        def lens(x):return x-alpha(x)-beta
        images=[brentq(lens,1e-7,5),brentq(lens,-5,-1e-7)]
        arrivals=[]
        for i,x in enumerate(images):
            potential=quad(alpha,0,x,epsabs=tol)[0]
            phi=.5*(x-beta)**2-potential
            delay=cl*cs/(cs-cl)*P["Mpc_km"]/c/86400*ARC**2*phi
            mark("image_arcsec",i,x);mark("relative_Fermat_days",i,delay)
            arrivals.append(delay)
        return arrivals[1]-arrivals[0],obs
    z=float(case)
    if ID=="G193":
        # Sachs angular-diameter distance equation in a pressureless background;
        # alpha controls matter focusing inside a narrow pencil (shear omitted).
        alpha=0 if world=="empty_beam" else 1
        def rhs(x,y):
            e2=om*(1+x)**3+1-om
            friction=2/(1+x)+1.5*om*(1+x)**2/e2
            focus=1.5*alpha*om*(1+x)/e2
            return [y[1],-friction*y[1]-focus*y[0]]
        s=integrate(rhs,(0,z),[0.,c/H])
        for t in np.linspace(0,z,9):
            d,dd=s.sol(t)
            mark("distance_Mpc",t,d); mark("optical_gradient_Mpc_per_redshift",t,dd)
        return P["rod_kpc"]/1000/s.y[0,-1]/ARC,obs
    a0=1/(1+z)
    if ID=="T131":
        # Record two successively received redshifts from the same comoving
        # emitter. Integrate small LOG INCREMENTS to retain 20-year precision.
        dt=P["baseline_years"]*1e-9
        def pair(t,u):
            ao=exp(u[0]);ae=a0*exp(u[1])
            return [hub(ao),hub(ae)*ae/ao,ae/ao]
        s=integrate(pair,(0,dt),[0.,0.,0.])
        for t in np.linspace(0,dt,5):
            a,b,d=s.sol(t)
            mark("observer_log_scale_change",t,a)
            mark("emitter_log_scale_change",t,b)
            mark("emitter_proper_interval_Gyr",t,d)
        return c*1e5*expm1(s.y[0,-1]-s.y[1,-1]),obs
    dur=P["clock_Gyr"][ch]
    def state(t,y):
        ao,ae,source_time=y[:3]
        transfer=ae/ao
        if ch=="spring":
            x,v=y[3:]
            omega=pi/(2*dur)
            matter=[v,-omega**2*x]
        else:
            ar,ai,br,bi=y[3:]
            g=pi/(3*dur*sqrt(1.25))
            det=.5*g
            # i d(A,B)/dτ = [[det,g],[g,-det]](A,B)
            matter=[det*ai+g*bi,-det*ar-g*br,g*ai-det*bi,-g*ar+det*br]
        return [ao*hub(ao),ae*hub(ae)*transfer,transfer,*[q*transfer for q in matter]]
    def crossing(t,y):
        return y[3] if ch=="spring" else .6-y[5]**2-y[6]**2
    crossing.terminal=True;crossing.direction=-1
    initial=[1.,a0,0.,1.,0.] if ch=="spring" else [1.,a0,0.,1.,0.,0.,0.]
    s=integrate(state,(0,2*dur*(1+z)),initial,crossing)
    end=s.t_events[0][0]
    for t in np.linspace(0,end,9):
        y=s.sol(t)
        mark("source_proper_Gyr",t,y[2])
        mark("emitter_scale",t,y[1]);mark("receiver_scale",t,y[0])
        for j,v in enumerate(y[3:]):mark("material_component_"+str(j),t,v)
    return end,obs


def main():
    raw=[];instrument=[]
    for w in worlds():
        for case,ch in cases():
            for level,tol in ([("published",0.)] if ID=="G195" else [("normal",2e-9),("fine",2e-12)]):
                val,rec=simulate(w,case,ch,tol)
                head=dict(case=case,channel=ch,world=w,resolution=level)
                for r in rec:raw.append(dict(**head,**r))
                instrument.append(dict(**head,reading=float(val)))
    write("raw.csv",raw);write("instrument.csv",instrument)

if __name__=="__main__":main()
