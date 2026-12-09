"""Synthetic apparatus. Independent inertia-frame ray tracing and material evolution."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from kinematics import expose


def read(mode,h,seed):
    rng=np.random.default_rng(seed)
    L=h.get('length',1.)
    c=h.get('speed',1.)
    rows=expose(h.get('g',[0.]),L/c)
    last=rows[-1]
    tau=sum(r['proper'] for r in rows)
    sizes={'oscillator':0, 'instability':0}
    raw={}
    def material(steps):
        # Independent harmonic oscillator and unstable ensemble evolve during each leg.
        xyz=[1.,0.,1.]
        for dt in steps:
            xyz=solve_ivp(lambda s,y: [-.62*y[1],.62*y[0],-.28*y[2]],
                          (0,dt),xyz,rtol=1e-11,atol=1e-13).y[:,-1]
        n=80000
        raw['matter_plus']=int(rng.binomial(n,(1+xyz[0])/2))
        raw['undecayed']=int(rng.binomial(n,xyz[2]))
        sizes.update(oscillator=n,instability=n)
        return [raw['matter_plus']/n,raw['undecayed']/n]
    def mark(span):
        # Matched to independent two-specimen stage bench [0,3.10], in length units.
        # Interpolation on the micrometer is quantized to nearest encoder count.
        zero=137; pitch=.00031
        raw['stage_encoder_count']=round(span/pitch+zero)
        return (raw['stage_encoder_count']-zero)*pitch
    if mode in ('two','scale_clocks'):
        obs=material([r['proper'] for r in rows])
    elif mode=='far':
        obs=[sum(r['far_proper'] for r in rows)]
    elif mode=='echo_color': obs=[last['returned_color']]
    elif mode=='accelerometer':
        # Near-parallel worldline velocities measured by finite symmetric impulses at t=0.
        f=last['far_a']; dt=.0002
        obs=[(f*dt/math.hypot(1,f*dt))/dt]
    elif mode in ('rod_radar','scale_rod'): obs=[mark(L)]
    elif mode=='reunion': obs=[tau]
    elif mode=='lab_time': obs=[last['lab_time']]
    elif mode=='lab_x': obs=[mark(last['lab_x'])]
    elif mode=='snapshot':
        # Coasting mirrors; hypersurface of lab simultaneity intersects the far mirror
        # at a different proper time than the near mirror.
        eta=last['eta']; v=math.tanh(eta)
        lab_x_front_at_switch=last['lab_x']+L*math.cosh(eta)
        dt_until_lab_frame_gate=-L*math.sinh(eta)
        delay=2*L*math.cosh(eta)+1
        separation=lab_x_front_at_switch+v*(dt_until_lab_frame_gate+delay)-(last['lab_x']+v*delay)
        obs=[mark(separation)]
    elif mode=='fuel':
        mass=1.
        for r in rows:
            # Lightlike exhaust plus remaining four-momentum. Solve rest-mass root.
            u=r['d_eta']
            if u:
                mass=brentq(lambda m: mass-m*math.cosh(u)-abs(m*math.sinh(u)),0,mass)
        obs=[1-mass]
    elif mode in ('warm','echo_phase','shutter','dilation','sink'):
        E=0.; phase=0.; collected=0.
        for i,(dose,r) in enumerate(zip(h['doses'],rows)):
            E+=dose
            orient=-1 if mode=='echo_phase' and i>0 else 1
            def evolve(s,y):
                return [-.45*y[0],orient*.62*(1+.6*y[0]),.45*y[0]]
            def shutter(s,y): return y[1]-h.get('gate_phase',0)
            if mode=='shutter' and i==len(rows)-1:
                phase=0.
                sol=solve_ivp(evolve,(0,r['proper']),[E,phase,collected],events=shutter,
                              rtol=2e-12,atol=1e-14)
                obs=[float(sol.t_events[0][0]) if len(sol.t_events[0]) else -1.]
            else:
                sol=solve_ivp(evolve,(0,r['proper']),[E,phase,collected],rtol=2e-12,atol=1e-14)
            E,phase,collected=sol.y[:,-1]
            r.update(retained_heat=float(E),sink_total=float(collected))
        if mode=='warm': obs=[math.cos(phase),material([r['proper'] for r in rows])[1]]
        elif mode=='echo_phase': obs=[math.sin(phase)]
        elif mode=='dilation':
            # Three-strain calibration of a physically separate weakly coupled tip.
            obs=[mark(1+E*(.18+.035*E))]
        elif mode=='sink': obs=[collected]
    elif mode=='curved_lapse':
        q=h['q']
        # Integrate outgoing and incoming rays separately, dt/dx=+/-1/N(x).
        def flight(x,y): return [L/(1+q*x*(1-x))]
        t=solve_ivp(flight,(0,1),[0.],rtol=1e-12,atol=1e-14).y[0,-1]
        back=solve_ivp(lambda x,y:[-flight(x,y)[0]],(1,0),[t],rtol=1e-12,atol=1e-14).y[0,-1]
        obs=[back]
    elif mode=='medium':
        # Independent vacuum transit of a second cavity, externally surveyed.
        v=c; calibration_span=3.17
        hit=brentq(lambda s:-calibration_span+v*s,0,2*calibration_span/v)
        obs=[calibration_span/hit]
    elif mode=='layers': obs=[mark(sum(h['lengths']))]
    else: raise ValueError(mode)
    if mode in ('curved_lapse','medium','layers'): rows=[]
    return list(map(float,obs)),{'rays':rows,'meter':raw,'independent_ensemble_sizes':sizes}
