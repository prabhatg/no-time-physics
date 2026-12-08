"""Lead matching for finite fields. No Green-function or derivative calculation."""
from fractions import Fraction
import csv
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
PHYSICAL_RATES={"A":2/3,"B":-5/3}


def input_bank():
    with (HERE/"specimens.csv").open() as stream:
        for r in csv.DictReader(stream):
            yield (r["case"],[float(Fraction(r["V"+str(i)])) for i in range(3)],
                   np.pi*float(Fraction(r["k_over_pi"])))


def match_branch(onsite,k,shift):
    # Apply psi_{n+1}=(V_n-E)psi_n-psi_{n-1} on the three device sites.
    z=np.exp(1j*k)
    energy=-2*z.real
    transfer=np.eye(2)
    for n,potential in enumerate(onsite):
        step=np.array([[potential+(shift if n==1 else 0.)-energy,-1.],[1.,0.]])
        transfer=step@transfer
    incident=np.array([1.,1/z])
    reflected=np.array([1.,z])
    transmitted=np.array([z,1.])
    # Matrix maps (psi_0,psi_-1) to (psi_3,psi_2), with outgoing t at site 2.
    r,t=np.linalg.solve(np.column_stack((transfer@reflected,-transmitted)), -transfer@incident)
    return r,t


def ports(onsite,k,field,probe):
    shift=field*PHYSICAL_RATES[probe]/2
    pos=match_branch(onsite,k,shift)
    neg=match_branch(onsite,k,-shift)
    rho={}
    for i,label in enumerate(("R","T")):
        spin=np.array([pos[i],neg[i]])/np.sqrt(2)
        rho[label]=np.outer(spin,spin.conj())
    rho["pooled"]=rho["R"]+rho["T"]
    return rho,pos,neg


def read(matrix):
    p=matrix.trace().real
    raw=2*matrix[1,0].imag
    if p<=1e-24:
        return p,raw,None,None,None
    return (p,raw,raw/p,2*matrix[1,0].real/p,
            (matrix[0,0].real-matrix[1,1].real)/p)
