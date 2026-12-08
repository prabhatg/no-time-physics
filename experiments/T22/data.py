"""Shared T22 input specification, readout convention, and CSV serialization."""
from pathlib import Path
import csv
import hashlib
import numpy as np
ROOT=Path(__file__).resolve().parent
MODES=(('pi3',np.pi/3),('atan43',np.arctan2(4.,3.)))
ARM_BANK=(('chain_AB',('AB',)),('chain_BA',('BA',)),('chain_A.BA',('A.BA',)),
          ('chain_ABB.AB',('ABB.AB',)),('loop_AB_.BA',('AB','.BA')),('loop_B.A_AAB.',('B.A','AAB.')),
          ('loop_.AB_BA',('.AB','BA')),('control_blank',('..',)),('control_A',('A',)))
SPECIES='SAB'


def write(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.17g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def load(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def signals(vector):
    m=float(np.vdot(vector,vector).real)
    rho=np.outer(vector,vector.conj())/m if m>1e-24 else np.full((3,3),np.nan,complex)
    return dict(T=m,Q_A=-2*rho[1,0].imag,Q_B=-2*rho[2,0].imag,
                X_A=2*rho[1,0].real,X_B=2*rho[2,0].real,p_A=rho[1,1].real,p_B=rho[2,2].real)
