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
REFINE = 1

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







def modes(force,omega,dur,x=0.,v=0.):
    co,si=math.cos(omega*dur),math.sin(omega*dur)
    eq=force/(omega*omega)
    return eq+(x-eq)*co+v*si/omega, -(x-eq)*omega*si+v*co

def integrate(force,omega,dur,x=0.,v=0.,steps=1300):
    steps*=REFINE
    dt=dur/steps
    for _ in range(steps):
        v+=.5*dt*(force-omega*omega*x)
        x+=dt*v
        v+=.5*dt*(force-omega*omega*x)
    return x,v


def body(mode,c,model):
    obs=model=="bench"
    rival=model=="rival"
    force,x,a,h=setup(c,obs,massonly=rival and ID in ["T370","G433"])
    s,t,sg=c["s"],c["tau"],c["sign"]
    om=1.18
    det=BETA*h
    if ID=="G438":
        J=sg*force*s
        if obs:
            y,v=integrate(0.,om,t,0.,J)
            y,v=integrate(0.,om,.34,y,v-J)
        else:
            y,v=modes(0.,om,t,0.,J)
            y,v=modes(0.,om,.34,y,v-J)
            if rival: y=v=0.
        return {"ringdown_mark":y,"ringdown_velocity":v}
    raise ValueError(ID)
