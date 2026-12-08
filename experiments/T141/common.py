"""Units c=R=1, signature (-,+,+,+). The two solvers reside in separate files."""
import csv
import json
from pathlib import Path
import math

PROFILES = {"uniform": 0., "central": .90}
POINTS = (.25, .70)
STRENGTHS = (.12, .20)
TAU = 2*math.pi


def write(filename, rows):
    rows=list(rows)
    with open(filename,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:(format(float(v),".13g") if isinstance(v,(float,complex)) and not isinstance(v,complex) else v) for k,v in row.items()})


def key(s,x,obs):
    return f"{s:.2f}/{x:.2f}/{obs}"


def term(val):
    return complex(val).real,complex(val).imag


def kfit():
    r=json.loads(Path("calibration.json").read_text())
    return (1-(r['surface_cycles']/r['infinity_cycles'])**2)/(2*r['known_mass_over_areal_radius'])


def modelfor(kind):
    profiles=tuple(PROFILES)
    if kind=='T140':
        return [(p+('-pressure' if stress else ''),PROFILES[p],stress) for p in profiles for stress in (False,True)]
    if kind=='G204':
        return [(p+('-dust' if dust else ''),PROFILES[p],dust) for p in profiles for dust in (False,True)]
    if kind=='G205':
        return [('GR',0,False),('linear',0,True)]
    return [(p,PROFILES[p],False) for p in profiles]
