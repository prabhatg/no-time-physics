"""Post-score exact audits of reduced energy and a stationary Gaussian."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from numerics import dump
from predict import energy,generated


def audit():
    m=[F(1)]*3
    k=[F(1)]*2
    d=[F(1)]*5
    y=[F(0),F(1),F(0),F(0),F(0)]
    gy=generated(y,m,k)
    x=[-v/2 for v in gy]
    u=[a-b/2 for a,b in zip(x,gy,strict=True)]
    total=energy(x,d)+energy(y,d)
    readout=energy(u,d)

    # Unit-frequency mode of the three-site path. v and Bv have the same norm.
    v=[F(1),F(0),F(-1)]
    bv=[b-a for a,b in zip(v[:-1],v[1:],strict=True)]
    norm=sum(a*a for a in v)
    bond_norm=sum(a*a for a in bv)
    variance=F(1,2)+bond_norm/(8*norm)
    return {
        "full_energy":str(total),"readout_spring_energy":str(readout),
        "readout_exceeds_full":readout>total,
        "unit_mode_frequency_squared":str(bond_norm/norm),
        "lifted_stationary_variance":str(variance),
        "physical_ground_variance":str(F(1,2)),
        "normalization_hbar":1,
    }


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("report",type=Path)
    args=p.parse_args()
    dump(args.report,audit())
