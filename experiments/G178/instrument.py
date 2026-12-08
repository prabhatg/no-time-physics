"""Coherent LC receiver with an injected impulse and a rotating pickup."""
import math
import numpy as np
CASES=[(n,c) for n in (3,6,10) for c in ("resonant","detuned")]
READINGS=("charge_power","current_power","cross_moment")
def families(case): return ("uniform",)
def build(n,angle,case):
    phi=.22 if case=="resonant" else 1.08
    c,s=math.cos(phi),math.sin(phi)
    step=np.array([[c,-s,0.],[s,c,0.],[0,0,1.]])
    transfer={}
    for sign in (-1,1):
        kick=np.eye(3)
        kick[1,2]=sign*angle
        transfer[sign]=step@kick
    return np.array([.25,.12,1.]),{(i,s):m for i in range(n) for s,m in transfer.items()}
def decode(rho,n,case):
    # Energy per contact in units set by capacitor and inductor calibration.
    return dict(zip(READINGS,(rho[0,0]/(2*n),rho[1,1]/(2*n),rho[0,1]/n)))
