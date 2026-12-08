"""Exact terminal fluxes by integer transfer matrices at band center."""
import argparse
import csv
from fractions import Fraction as F
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent


def transmit(word,gaps,v):
    if not word:
        return F(1)
    centers=[0]
    for d in gaps:
        centers.append(centers[-1]+d)
    sites=dict(zip(centers,word))
    a,b,c,d=1,0,0,1
    for site in range(centers[-1]+1):
        potential=v[sites[site]] if site in sites else 0
        # [psi[n+1],psi[n]] = [[v_n,-1],[1,0]] [psi[n],psi[n-1]]
        a,b,c,d=potential*a-c,potential*b-d,a,b
    assert a*d-b*c==1
    reflected=F((a-d)**2+(c+b)**2,(a+d)**2+(b-c)**2)
    return 1-reflected


def run(output):
    fx=json.loads((ROOT/"fixtures.json").read_text())
    rows=[]
    for system,word,gaps in fx["networks"]:
        t=[transmit(word,gaps,fx["worlds"][w]) for w in ("Wplus","Wminus")]
        lo,hi=sorted(t)
        rows.append(dict(network=system,T_Wplus=t[0],T_Wminus=t[1],
                         best_common=(lo+hi)/2,worst_common_error=(hi-lo)/2))
    primary=next(x for x in rows if x["network"]=="primary")
    assert (primary["T_Wplus"],primary["T_Wminus"],primary["worst_common_error"])==(F(1,2),1,F(1,4))
    # Exact identities for both signs for each output's blind map and reference quarter-phase flux.
    for v in (-1,1):
        t_re,t_im=F(4,4+v*v),F(-2*v,4+v*v)
        r_re,r_im=t_re-1,t_im
        assert t_re**2+t_im**2==F(4,5) and r_re**2+r_im**2==F(1,5)
        quarter=(1+t_re**2+t_im**2+2*t_im)/4
        assert quarter==(F(1,4) if v==1 else F(13,20))
    with output.open("w",newline="") as f:
        writer=csv.DictWriter(f,list(rows[0]),lineterminator="\n")
        writer.writeheader(); writer.writerows(rows)
    print("Exact scalar transfer and minimax witness verified.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",required=True,type=Path)
    run(p.parse_args().out)
