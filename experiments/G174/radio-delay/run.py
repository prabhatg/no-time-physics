"""Retrospective, summary-level closure test, plus an independent optical integral."""
import csv
import json
import math
from pathlib import Path
import sys
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT/"inputs.json").read_text())


def scores():
    a=1+DATA["galileo_redshift_deviation"]
    c=2+DATA["cassini_gamma_minus_one"]
    sa,sc=DATA["galileo_sigma"],DATA["cassini_sigma"]
    rows=[]
    for k,label in ((1,"lapse_only"),(2,"equal_contributions")):
        for corr in DATA["correlation_checks"]:
            delta=c-k*a
            sd=math.sqrt(sc**2+(k*sa)**2-2*k*corr*sc*sa)
            rows.append(dict(closure=label,correlation=corr,clock_coefficient=a,
                             measured_optical_coefficient=c,forecast=k*a,
                             residual=delta,residual_sigma=sd,
                             standardized=delta/sd,signed_fractional_error=(k*a-c)/c,
                             extra_optical_coefficient=c-a))
    return rows


def rays():
    left,right=DATA["ray_left_x"],DATA["ray_right_x"]
    c=2+DATA["cassini_gamma_minus_one"]
    def closed(b):
        return c*(math.asinh(right/b)-math.asinh(left/b))
    rows=[]
    for b in DATA["ray_impact_units"]:
        val=quad(lambda x:c/math.hypot(x,b),left,right,epsabs=1e-12)[0]
        analytic=c*(left/math.hypot(left,b)-right/math.hypot(right,b))/b
        h=1e-5*b
        observed=(closed(b+h)-closed(b-h))/(2*h)
        rows.append(dict(impact=b,quadrature=val,closed_form=closed(b),
                         slope=analytic,finite_difference=observed))
        assert abs(val-closed(b))<1e-7 and abs(analytic-observed)<1e-7
    return rows


def write(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__=="__main__":
    output=Path(sys.argv[1])
    rows=scores()
    write(output/"observations.csv",rows)
    write(output/"rays.csv",rays())
    # Two exact assignments give the same pair of published summary central values.
    residual=rows[0]["extra_optical_coefficient"]
    for spatial,photon in ((residual,0.),(0.,residual)):
        assert abs(rows[0]["clock_coefficient"]+spatial+photon-rows[0]["measured_optical_coefficient"])<1e-13
