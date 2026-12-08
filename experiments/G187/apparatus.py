"""Microscopic finite apparatus. The observer predictor never imports this module."""
from itertools import product
import cmath
import numpy as np

PERSIST=.72
DURATION=(4,10)
# A two-level traveling transition, B one-excitation exchange dimer with 2J=.65.
# Each half-slot accumulates these traveling minus stationary angles in radians.
# Different coupling to the slow transport mode gives different relative shifts.
THETA = ((.5*.2*(1-.8), .5*.65*(1-.81)), (.5*.2*(1-.9), .5*.65*(1-.72)))
PORT_P = np.array([[.42,.58,0],[0,.2,.8],[.37,0,.63]])
PORT_THETA = ((0.,0.), (.5*.2*.2,.5*.65*.19), (.5*.2*.09,.5*.65*.14))
EFF = .7
CAPTURE_COST = (.15,.32)
LATCH = .25
READ = .1
N = 80

def phasors(angles):
    a,b = angles
    return np.array([1.,cmath.exp(1j*a),cmath.exp(1j*b),cmath.exp(1j*(b-a))],complex)

def word_probabilities(n,retention):
    """Exact local binary switch. For a reset-only shell set retention=0."""
    for modes in product(range(2),repeat=n):
        prob=.5
        for j in range(1,n):
            step=PERSIST if modes[j]==modes[j-1] else 1-PERSIST
            if j>=2:
                step=retention*int(modes[j]==modes[j-2])+(1-retention)*step
            prob*=step
        yield modes,prob

def micro_paths(n,retention):
    for modes,prob in word_probabilities(n,retention):
        steps=sum(DURATION[x] for x in modes)
        angles=np.array([sum(DURATION[x]*THETA[x][k] for x in modes) for k in (0,1)])
        yield steps,prob,phasors(angles)

def reactor(x):
    f=(12-x)/32.
    b=(4+x)/32. if x else 0.
    return f,b,1.-f-b

def short_bonds():
    return [(0,1),(1,2),(2,3)]

def bond_specimen(n, brace):
    pairs=[(3*k+i,3*k+j) for k in range(n) for i,j in short_bonds()]
    for k in range(1,n): pairs.append((3*k-1,3*k+1))
    if brace and n>=3: pairs.append((2,8))
    return pairs

def rod_scan(pairs,start,goal):
    """Contact propagation. Each contacted neighbor is one reversible rod placement."""
    front={start};seen={start}; records=[(0,len(front),int(goal in front))]
    for depth in range(1,len(pairs)+2):
        new=set()
        for u,v in pairs:
            if u in front: new.add(v)
            if v in front: new.add(u)
        front=new-seen;seen|=front
        records.append((depth,len(front),int(goal in front)))
        if goal in front: return records
    raise ValueError("Disconnected rod")

def quadrature_records(vec):
    # Conditional ideal Ramsey analyzer probability of a + click for X,Y axes.
    return [[(1+z.real)/2,(1+z.imag)/2] for z in vec]

def short_return(n,retention):
    bins={}
    for d,p,z in micro_paths(n,retention):
        bins[d]=bins.get(d,np.zeros(4,complex))+p*z
    return [dict(stamp=d/2,frequency=v[0].real,plus=quadrature_records(v[1:]/v[0].real))
            for d,v in sorted(bins.items())]

def training():
    out={"home_returns":{},"ports":[],"counter":[]}
    for n in (1,2):
        out["home_returns"][str(n)]=short_return(n,0.)
    for i,label in enumerate(("home","null","bypass")):
        for j,nxt in enumerate(("home","null","bypass")):
            p=PORT_P[i,j]
            if p:
                out["ports"].append(dict(before=label,after=nxt,frequency=p,plus=quadrature_records(phasors(PORT_THETA[j])[1:])))
    for x in range(4):
        f,b,s=reactor(x)
        out["counter"].append(dict(pointer=x,advance=f,retreat=b,stay=s))
    out['work_meter']={"arm":LATCH,"read":READ,"home":CAPTURE_COST[0],"bypass":CAPTURE_COST[1],"pointer_gap":1.}
    out["capture_efficiency"]={"home":EFF,"bypass":EFF}
    out["rod_contact_sweep"]={str(n):rod_scan(bond_specimen(n,False),0,3*n) for n in (1,2)}
    return out
