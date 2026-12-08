import csv
import math
from collections import defaultdict
from pathlib import Path

SIGNS=('+','-','0')
WORLDS=('isotropic','deformed')
ROUTES=('opal','indigo')
CONTROLS=('', '+','-','0','+-','-+','000','+0-','-0+')
def save(path, rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:w.writerow({k:format(v,'.12g') if isinstance(v,float) else v for k,v in row.items()})
def read(path):
    with open(path) as f:return list(csv.DictReader(f))
def integrate(path, calculate):
    records=read(path)
    groups=defaultdict(list)
    for row in records:
        if row['world']!='live' or row['route'] not in ROUTES:continue
        word=row['word']; step=int(row['receipt']); p=float(row['home_mass'])
        assert len(word)==step and p>=0 and not set(word)-set(SIGNS)
        for receipt in (0,step):groups[row['route'],receipt].append((word,p))
    assert set(k[0] for k in groups)==set(ROUTES)
    out=[]
    for route in ROUTES:
        for receipt in range(8):
            items=groups[route,receipt]; mass=math.fsum(p for _,p in items)
            for world in WORLDS:
                for name, col in [('single',0),('bound',1),('single_square',2),('count_scalar',3)]:
                    vals=[(calculate(word,world)[col],p) for word,p in items]
                    z=complex(math.fsum(v.real*p for v,p in vals),math.fsum(v.imag*p for v,p in vals))
                    mean=z/mass if mass else 0j
                    out.append(dict(route=route,receipt=receipt,world=world,reading=name,mass=mass,numerator_re=z.real,numerator_im=z.imag,re=mean.real,im=mean.imag))
    return out
