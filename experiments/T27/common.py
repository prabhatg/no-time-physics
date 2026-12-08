"""Fixed coherent packets, shared sign conventions, and table I/O."""
import csv,hashlib
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import numpy as np

@dataclass(frozen=True)
class Case:
    name:str
    potential:tuple
    mark:tuple
    center:float
    width:float

HALF=np.pi/2
CASES=(
    Case('clean',(0.,),(0,),HALF,.12),
    Case('resonant_narrow',(3.,.6,3.),(1,),HALF,.025),
    Case('resonant_broad',(3.,.6,3.),(1,),HALF,.12),
    Case('energy_detuned',(3.,.6,3.),(1,),HALF-.18,.12),
    Case('well_detuned',(3.,1.2,3.),(1,),HALF,.12),
    Case('asymmetric',(1.7,-.35,.6,1.3),(1,2),1.15,.12),
    Case('empty',(3.,.6,3.),(),HALF,.12))
STRENGTHS=tuple(2.**(-j) for j in range(2,13))


def spectrum(c,k):
    x=(k-c.center)/c.width
    return np.where(abs(x)<=1,np.cos(np.pi*x/2)**2/c.width,0.)


@lru_cache
def quad(c,n):
    x,b=np.polynomial.legendre.leggauss(n)
    k=c.center+c.width*x
    return k,b*c.width*spectrum(c,k)


def mask(c):
    m=np.zeros(len(c.potential))
    for site in c.mark:m[site]=1.
    return m


def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:format(v,'.17g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def load(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
