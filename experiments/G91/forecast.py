"""One-stage material calibration, probability generating functions and frozen forecasts."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path
from common import HERE,PROBES,NETWORKS,PAIRS,rows,stats,tv,write


def calibrated(out):
    distributions={}
    records=[]
    for material in ("T","O","S","C"):
        for probe in PROBES:
            # Isolated contact preparation: record all outcomes of the balanced
            # splitter or the single deterministic return path.
            if probe=="C":
                branches=(2,4) if material in "TC" else (3,)
            elif probe=="matter" and material!="O":
                branches=(2,3)
            else:
                branches=(1,2)
            hist={n:F(branches.count(n),len(branches)) for n in set(branches)}
            distributions[material,probe]=hist
            mean,var=stats(hist)
            for n,p in sorted(hist.items()):
                records.append(dict(material=material,probe=probe,N=n,p=p,mean=mean,variance=var))
    write(out,"isolated_calibration.csv",records)
    return distributions


def repeated_law(one,n):
    support=sorted(one)
    if len(support)==1:
        return {n*support[0]:F(1)}
    a,b=support
    assert one[a]==one[b]==F(1,2)
    return {n*a+(b-a)*j:F(comb(n,j),2**n) for j in range(n+1)}


def convolution(a,b):
    out=defaultdict(F)
    for i,p in a.items():
        for j,q in b.items(): out[i+j]+=p*q
    return dict(out)


def mark(n):
    # Closed finite binomial expansion of Im[(15+8i)/17]^n, then Born's rule.
    im=sum((-1)**((j-1)//2)*comb(n,j)*15**(n-j)*8**j for j in range(1,n+1,2))
    return F(im**2,17**(2*n))


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    one=calibrated(out); full={}; records=[]; summary=[]; pairs=[]
    for r in rows(HERE/"apparatus.csv"):
        ident=r["case"]; ell=int(r["links"]); cells=r["endpoint_in_processing_order"]
        nstages=2*ell+len(cells)
        for probe in PROBES:
            p=repeated_law(one["T",probe],2*ell)
            for mat in ("O","S","C"):
                p=convolution(p,repeated_law(one[mat,probe],cells.count(mat)))
            mean,var=stats(p)
            for network in NETWORKS:
                H=nstages*(1+int(network=="retry"))
                j={(H,n,b):w*(mark(n) if b else 1-mark(n)) for n,w in p.items() for b in (0,1)}
                full[ident,network,probe]=j
                summary.append(dict(case=ident,network=network,probe=probe,source_count=H,mean=mean,
                             variance=var,mark_probability=sum(w for (h,n,b),w in j.items() if b)))
                records.extend(dict(case=ident,network=network,probe=probe,H=h,N=n,mark=b,p=w)
                               for (h,n,b),w in sorted(j.items()))
    for name,(a,b) in PAIRS.items():
        for net in NETWORKS:
            for s in PROBES:
                pairs.append(dict(pair=name,network=net,probe=s,first=a,second=b,
                                  total_variation=tv(full[a,net,s],full[b,net,s])))
    write(out,"predicted_joint.csv",records)
    write(out,"predicted_summary.csv",summary)
    write(out,"predicted_pairs.csv",pairs)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    main(ap.parse_args().out)
