import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
ANGLE = [("0",1.,0.),("pi/2",0.,1.),("pi",-1.,0.),("3pi/2",0.,-1.)]


def rows(path):
    with path.open() as source:
        return list(csv.DictReader(source))


def write(out,name,entries):
    with (out/name).open("w",newline="") as stream:
        csvout=csv.DictWriter(stream,fieldnames=list(entries[0]),lineterminator="\n")
        csvout.writeheader()
        for row in entries:
            csvout.writerow({key: format(v,".15g") if isinstance(v,(float,np.floating)) else v for key,v in row.items()})


def readout(d):
    m=d.trace().real
    s=-2*d[2,0].imag
    return dict(mass=m,s_B=s,Q_B=s/m if m>1e-12 else float("nan"),B_plus=(m-d[1,1].real+s)/2)


def matrix_rows(d,**labels):
    return [dict(**labels,i=i,j=j,real=d[i,j].real,imag=d[i,j].imag)
            for i,j in np.ndindex(d.shape)]


def visibility(values):
    return (max(values)-min(values))/(max(values)+min(values))
