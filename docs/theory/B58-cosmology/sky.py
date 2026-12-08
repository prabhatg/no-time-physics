"""Synthetic observatory. Latent fixture parameters are inaccessible to forecast.py."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import root
from common import ARCSEC, C, DAYS_PER_MPC_ARCSEC2, table

# H0 is shared between fixtures while the two lenses have different sheets.
FIXTURES = {"sphere": ([0.116,-0.087], 0.81,2.7), "ridge": ([-0.09,0.113], 0.93,1.4)}
HUBBLE = 72.3

def observations(d, beta0, sheet, intrinsic_flux):
    b, g = d["b_arcsec"], d["shear"]
    source = sheet * np.array(beta0)
    gamma = np.diag([g, -g])
    def potential(x):
        return sheet*(b*np.linalg.norm(x)+x@gamma@x/2)+(1-sheet)*(x@x)/2
    def mapping(x):
        return sheet*(x-b*x/np.linalg.norm(x)-gamma@x)
    images = []
    for angle in np.linspace(0, 2*np.pi, 37)[:-1]:
        trial = root(lambda x: mapping(x)-source, 1.3*b*np.array([np.cos(angle),np.sin(angle)]),tol=1.e-11)
        if not trial.success or np.linalg.norm(mapping(trial.x)-source)>1.e-9:
            continue
        if all(np.linalg.norm(trial.x-other)>1.e-6 for other in images):
            images.append(trial.x)
    assert len(images)==4
    co = lambda z: C / HUBBLE * quad(lambda a: (0.3*(1+a)**3+0.7)**-0.5,0,z)[0]
    cl, cs = (co(z) for z in (d["zl"],d["zs"]))
    dl = cl / (1 + d["zl"])
    ddt = cl*cs/(cs-cl)
    def fermat(x):
        return (x-source)@(x-source)/2-potential(x)
    images.sort(key=fermat)
    shots = []
    step = 1.e-5
    for x in images:
        columns = [(mapping(x+step*e)-mapping(x-step*e))/(2*step) for e in np.eye(2)]
        flux = intrinsic_flux*(HUBBLE/70)**2 / abs(np.linalg.det(np.column_stack(columns)))
        day = (fermat(x)-fermat(images[0]))*ddt*DAYS_PER_MPC_ARCSEC2
        shots.append((x,round(day,2),flux))
    return shots,dl,ddt

def make(stage):
    designs=json.loads(Path("design.json").read_text())
    short, held = [], []
    for name,d in designs.items():
        beta0, sheet, intrinsic = FIXTURES[name]
        shots,dl,ddt=observations(d,beta0,sheet,intrinsic)
        for world, dim in (("clean",1.0),("gray",0.8)):
            fluxes=[s[2]*(dim if i==0 else 1.) for i,s in enumerate(shots)]
            ref=intrinsic*(HUBBLE/70)**2
            for i,(x,t,f) in enumerate(shots):
                short.append(dict(lens=name,world=world,image="ABCD"[i],x=round(float(x[0]),9),y=round(float(x[1]),9),
                                  delay_DA=shots[-1][1],flux_A=round(fluxes[0],7),flux_ref=round(ref,7)))
            values={"delay_B":shots[1][1],"delay_C":shots[2][1],**{"flux_"+s:fluxes[i]/fluxes[0] for i,s in enumerate("ABCD") if i},
                    "ruler_arcsec":0.010/(dl*ARCSEC),"H0":HUBBLE}
            held.extend(dict(lens=name,world=world,observable=k,observed=v) for k,v in values.items())
    table("short.csv" if stage=="short" else "held.csv",short if stage=="short" else held)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=["short","held"])
    make(parser.parse_args().stage)
