"""Geometry, file formats and external calibration. Units G=c=R0=1."""
import csv
import json
import math
import hashlib
from pathlib import Path

A=1.0
M0=.18
MEXT=.24
MCORE=.06
D=.9
SITES=(1.25,1.70)
LAYOUTS={'near':2.30,'far':3.2}
ENERGY_UNIT=.006

def f(m,r):
    return 1-2*m/r

def transfer():
    d=json.loads(Path('short-records.json').read_text())['strong_contact']
    energy=d['store_before_quanta']-d['store_after_quanta']
    bond=d['bond_after_quanta']-d['bond_before_quanta']
    heat=d['heat_received_quanta']
    if energy<=0 or bond+heat!=energy:
        raise ValueError('Provider local energy balance failed')
    return ENERGY_UNIT*energy,bond/energy,heat/energy

def write(path, rows):
    with open(path,'w',newline='') as out:
        rows=list(rows)
        w=csv.writer(out,lineterminator='\n');w.writerow(rows[0].keys())
        for row in rows:w.writerow(format(x,'.12g') if isinstance(x,float) else x for x in row.values())

def read(path):
    with open(path) as f:return list(csv.DictReader(f))
