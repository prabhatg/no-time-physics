"""Source inputs are the published radio-timing summary, in SI and solar masses."""
import csv
import json
import math
from pathlib import Path
import sys
import numpy as np


def eccentricity_factor(e):
    return (1 + 73*e**2/24 + 37*e**4/96) / (1 - e**2)**3.5


def quadrupole_average(e, samples):
    """Average Q'''_ij Q'''_ij with a=n=GM=1, divided by its circular value."""
    anomaly = 2*math.pi*np.arange(samples)/samples
    root = math.sqrt(1-e*e)
    weight = 1-e*np.cos(anomaly)
    zeros = np.zeros(samples)
    r = np.column_stack((np.cos(anomaly)-e, root*np.sin(anomaly), zeros))
    v = np.column_stack((-np.sin(anomaly), root*np.cos(anomaly), zeros)) / weight[:,None]
    a = -r / weight[:,None]**3
    rv = (r*v).sum(axis=1)
    jerk = -v/weight[:,None]**3 + 3*r*rv[:,None]/weight[:,None]**5
    def outer(x, y):
        return np.einsum("ni,nj->nij",x,y)
    q3 = outer(r,jerk) + outer(jerk,r) + 3*(outer(a,v)+outer(v,a))
    q3 -= np.trace(q3,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
    return np.mean(weight*(q3*q3).sum(axis=(1,2))) / 32


def run():
    p = json.loads(Path(__file__).with_name("inputs.json").read_text())
    m1,m2 = p["mass1_solar"],p["mass2_solar"]
    base = -192*math.pi/5*(p["solar_time_s"]*2*math.pi/(86400*p["period_days"]))**(5/3)*m1*m2/(m1+m2)**(1/3)
    observed = p["observed_pdot"]-p["galactic_contribution"]
    rows=[]
    for law,e in (("quadrupole",p["eccentricity"]),("circular",0.),("conservative",0.)):
        f = eccentricity_factor(e)
        for n in (64,128,256):
            numerical = quadrupole_average(e,n)
            predicted = 0. if law=="conservative" else base*numerical
            err = abs((predicted-observed)/observed)
            if n==256:
                assert abs(f-numerical)<1e-8
                if law=="quadrupole": assert err<.01
                else: assert err>.5
            rows.append(dict(law=law,e=e,n=n,analytic_factor=f,orbit_factor=numerical,
                             predicted_pdot=predicted,observed_intrinsic=observed,
                             quoted_intrinsic_sigma=p["intrinsic_sigma"],
                             relative_error=err,source_prediction=p["paper_prediction"]))
    return rows


if __name__=="__main__":
    rows=run()
    with Path(sys.argv[1]).open("w",newline="") as out:
        writer=csv.DictWriter(out,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
