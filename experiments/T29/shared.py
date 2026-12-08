"""T29 instrument settings and reporting utilities. Units are sites, graph fronts and radians."""
from pathlib import Path
from dataclasses import dataclass
import csv,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parent
N=2048
X=np.arange(N)-N//2
FRONTS=tuple(range(0,241,4))


def load(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))


def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n');w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.17g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calibration():
    records=load(ROOT/'T28_calibration.csv');bench=load(ROOT/'T28_bench.csv')
    materials={}
    for label in ('A','B'):
        row=next(r for r in records if r['material']==label)
        c,s=float(row['cos']),float(row['sin'])
        measured=np.empty((2,2),complex)
        for r in bench:
            if r['material']==label:
                i='RL'.index(r['output']);j='RL'.index(r['input'])
                measured[i,j]=complex(float(r['real_plus'])-float(r['real_minus']),
                                      float(r['imag_plus'])-float(r['imag_minus']))
        canonical=np.array([[c,-1j*s],[-1j*s,c]])
        if np.max(abs(measured-canonical))>1e-12 or abs(np.arctan2(s,c)-float(row['theta_fit']))>1e-12:
            raise ValueError('Measured coin is inconsistent with T28 records.')
        materials[label]=(c,s)
    return materials


@dataclass(frozen=True)
class Setup:
    name:str
    family:str
    W:int
    v:float
    kA:float
    kB:float
    tag:bool


def velocity(cs,k):
    c,s=cs
    return c*np.sin(k)/np.sqrt(1-(c*np.cos(k))**2)


def settings(coins):
    result=[]
    for v in (0.,.4,.8,-.8):
        ks=[np.arcsin((s/c)*v/np.sqrt(1-v*v)) for c,s in coins.values()]
        for width in (16,80):
            result.append(Setup(f'matched_{v:+.1f}_w{width}','matched',width,v,*ks,False))
    k=.15
    v=np.mean([velocity(cs,k) for cs in coins.values()])
    for width in (12,80):
        result.append(Setup(f'common_k_w{width}','common_k',width,v,k,k,False))
    pos=next(q for q in result if q.name=='matched_+0.8_w80')
    result.append(Setup('which_material','tagged',pos.W,pos.v,pos.kA,pos.kB,True))
    return result


def receiver(setup,n):
    return int(np.rint(setup.v*n))


def rate(rows,setup):
    chosen=[r for r in rows if r['receiver']=='local' and float(r['mass'])>=1e-12 and float(r['visibility'])>=.1]
    if len(chosen)<2:return None
    ts=np.array([int(r['n']) for r in chosen]);xx=np.array([int(r['x']) for r in chosen])
    coherence=np.array([complex(float(r['F_re']),float(r['F_im'])) for r in chosen])
    corrected=coherence*np.exp(-1j*(setup.kB-setup.kA)*(xx-setup.v*ts))
    phase=np.unwrap(np.angle(corrected))
    slope,offset=np.polyfit(ts,-phase,1)
    return slope,len(chosen),np.max(abs(np.diff(phase)))
