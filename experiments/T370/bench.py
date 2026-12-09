"""Dimensionless synthetic instruments. forecast() uses equilibrium and transfer formulae;
observe() forms raw quadratures, force balances or integrates equations of motion."""
import cmath
import json
import math
from pathlib import Path

ID = Path("id.txt").read_text().strip()
CAL = json.loads(Path("calibration.json").read_text())
M = 0.4
RREF = 13.
E = 2.4
V = 3.
WH = .1
WR = 1/3
T = .72
BETA = .06

def lapse(r,m=M):
    return math.sqrt(1-2*m/r)

def pressure(f,e):
    return (f*WR+(1-f)*WH)*e/V

def setup(c, measured=False, massonly=False):
    f,e = c["f"],c["e"]
    if massonly:
        f=1.
    if measured:
        # Sum normal momentum flux over three orthogonal wall pairs;
        # supported heat excitations supply a smaller prescribed virial.
        flux = sum(e*f/6 for _ in range(2))/V + sum(e*(1-f)*WH/4 for _ in range(4))/V
        load=1.2*flux
        lo,hi=0.,1.
        for _ in range(60):
            mid=(lo+hi)/2
            if mid/0.7 < load: lo=mid
            else: hi=mid
        x=(lo+hi)/2
    else:
        scale=CAL["pressure_force_at_E_radiation"]/pressure(1,E)
        compliance=CAL["stage_mark_at_calibration"]/CAL["pressure_force_at_E_radiation"]
        load=scale*pressure(f,e)
        x=compliance*load
    rate=lapse(8+x)/lapse(RREF)
    h=(1-c["f"])*e/V
    return load,x,rate,h

def bounce_ratio(a):
    # Recurring torsion-mode quadrature sampled in 512 local symplectic rotations.
    q,p=1.,0.
    v=a*T*1.3/512
    for _ in range(512):
        p-=.5*v*q
        q+=v*p
        p-=.5*v*q
    return math.atan2(-p/math.sqrt(1-v*v/4),q)/(T*1.3)

def ramsey(phases):
    # Reference arm |0>, signal arm |1>. Final I and Q come from analyzer
    # populations in orthogonal bases, with common initial coherence.
    amp=1+0j
    for theta in phases: amp*=cmath.exp(1j*theta)
    p0=abs((1+amp)/2)**2
    p90=abs((1-1j*amp)/2)**2
    return complex(2*p0-1,2*p90-1)

def measured_span(load):
    # Independent specimen: three marks, the last one free. Solve two node
    # force-balance equations by elimination, unstrained separation 2+1.
    k1,k2=14.,11.
    a,b,d=k1+k2,-k2,k2
    end=a*load/(a*d-b*b)
    return 3+end

def span(load):
    z,y=CAL["ruler_marks_zero_and_unit_weight"]
    return z+(y-z)*load

def geom(path):
    # Overlaps of coherent states from a polygon in the complex alpha plane.
    prod=1+0j
    for z,w in zip(path,path[1:]):
        prod*=cmath.exp(-(abs(z)**2+abs(w)**2)/2+z.conjugate()*w)
    return cmath.phase(prod)

def recoil_phase(x,orientation):
    return geom([0j,x+0j,x+orientation*.55j,orientation*.55j,0j])




def body(mode,c,model):
    obs=model=="bench"
    rival=model=="rival"
    force,x,a,h=setup(c,obs,massonly=rival and ID in ["T370","G433"])
    s,t,sg=c["s"],c["tau"],c["sign"]
    om=1.18
    det=BETA*h
    if ID=="T370":
        if obs: return {"torsion_rate":bounce_ratio(a),"ramsey_rate":cmath.phase(ramsey([1.7*T*a*(1+det)]))/(1.7*T),"loop_rad":recoil_phase(x,1),"loaded_span":measured_span(force),"exterior_rate":lapse(RREF),"stage_mark":x}
        return {"torsion_rate":a,"ramsey_rate":a,"loop_rad":1.1*x,"loaded_span":span(force),"exterior_rate":lapse(RREF),"stage_mark":x}
    raise ValueError(ID)
