"""Frozen packet and matrix reporting conventions."""
import csv
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
K0=np.pi/3
PACKETS={"narrow":.045,"broad":.70}
ROUTES={"blank":".......","single_A":"A","adjacent":"AB","separated":"A...B.A","repeated":"AB....BA...B..A"}
IDENT=np.eye(3,dtype=complex)


def spectrum(k,width):
    q=(np.asarray(k)-K0)/width
    return np.where(abs(q)<=1,np.cos(np.pi*q/2)**2,0.)


def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def write(out,name,data):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        w.writeheader()
        for row in data:
            w.writerow({k:format(v,".15g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def entries(d,**meta):
    return [dict(**meta,i=i,j=j,re=d[i,j].real,im=d[i,j].imag) for i,j in np.ndindex(d.shape)]


def readout(d):
    m=d.trace().real
    rho=d/m if m>=1e-12 else np.full_like(d,np.nan)
    e=np.linalg.eigvalsh(rho) if m>=1e-12 else [np.nan]*3
    return dict(mass=m,p_S=rho[0,0].real,p_A=rho[1,1].real,p_B=rho[2,2].real,
        Q_A=-2*rho[1,0].imag,Q_B=-2*rho[2,0].imag,X_A=2*rho[1,0].real,X_B=2*rho[2,0].real,
        eigen_1=e[0],eigen_2=e[1],eigen_3=e[2],purity=np.trace(rho@rho).real)
