"""Fourth-material weak pulse, recoil, zero-point width and heat meter."""
import math
import cmath
from itertools import product

# Third-material phase per reference action, B62 G245/calibration.json.
CHI3=1.0592833460160171
MASS=1.7
OMEGA=1.2
EFF=.68
GAIN=CHI3*EFF
# 80 deterministic weak shots, two possible fourth materials.
# A,B share the measured phase slope; their individual action and storage differ.
SCALES={'A':1.,'B':1.24}
def pilots():
    for i in range(80):
        w=.06+.01*(i%10)
        yield i,w,GAIN*w+(.00005 if (i//10)%2 else -.00005)

def fit():
    shots=list(pilots())
    return sum(w*p for _,w,p in shots)/sum(w*w for _,w,p in shots)

def predict(key,chi,eta,w,t,detune):
    k=2*math.pi/(t if key=='v' else 2.8)
    hbar=1/chi
    if key=='v': return hbar*k/MASS
    if key=='width': return math.sqrt(hbar/(2*MASS*t))
    if key=='heat': return w*(1-eta)
    if key=='phase': return chi*eta*w*t
    angle=chi*eta*w*t + hbar*k*k*t/(2*MASS)+detune*t
    return (math.cos(angle) if key=='real' else math.sin(angle))

def apparatus(key,world,w,t,detune):
    # Work clearing and recoil are generated at distinct meters. The freely
    # propagated kicked/unkicked paths give a kinetic phase difference.
    quantum=1/(CHI3*SCALES[world])
    retained=w*EFF/SCALES[world]
    velocity=(quantum*2*math.pi/(t if key=='v' else 2.8))/MASS
    if key=='v': return ((.31+velocity*t)-.31)/t
    if key=='heat': return w-retained
    if key=='width':
        # Direct position histogram of the trap ground-state density on ±8 sigma.
        length=math.sqrt(quantum/(MASS*t))
        xs=[length*j/100 for j in range(-800,801)]
        weights=[math.exp(-(x/length)**2) for x in xs]
        return math.sqrt(sum(x*x*v for x,v in zip(xs,weights))/sum(weights))
    if key=='phase': return retained*t/quantum
    kinetic=.5*MASS*velocity**2
    amplitude=1+0j
    for _ in range(64):
        amplitude*=cmath.exp(1j*((kinetic+retained)/quantum+detune)*t/64)
    return amplitude.real if key=='real' else amplitude.imag

def run(eid,mode):
    keys={'T185':['phase'],'T186':['real','imag'],'G248':['v'],
          'G249':['width'],'G250':['heat']}[eid]
    gain=fit()
    rows=[]
    settings={'T185':((.12,.35),(1.,4.8),(0.,)), 'T186':((.12,.35),(1.,4.8),(-.08,.08)),
              'G248':((.12,),(2.3,3.2),(0.,)), 'G249':((.12,),(1.1,1.5),(0.,)),
              'G250':((.12,.35,.85),(1.,),(0.,))}[eid]
    for world,w,t,d in product(SCALES,*settings):
        # Independent fourth-material calibration with a trap read on a separate
        # specimen. It is instrument input, distinct from the held readout.
        cal_width=math.sqrt(1/(2*CHI3*SCALES[world]*MASS*.9))
        for rule in ('weak_plus_width','third_transfer','changed_action'):
            chi={'weak_plus_width':1/(2*MASS*.9*cal_width**2),
                 'third_transfer':CHI3,'changed_action':CHI3*1.24}[rule]
            eta=gain/chi
            for key in keys:
                val=(predict(key,chi,eta,w,t,d) if mode=='predict' else apparatus(key,world,w,t,d))
                rows.append((f'{world}-w{w}-t{t}-d{d}',rule,key,val,.01))
    return rows
