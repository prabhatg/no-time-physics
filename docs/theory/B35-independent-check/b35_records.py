#!/usr/bin/env python3
"""Independent mass, probability, phase contrast and eligible-bin audit for B35 tables.

Input tables share the B35 schema; ordering does not enter any calculation.
"""
import argparse
import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path

NAMES = ("home", "bypass", "blank", "timeout")
SPECTRA = ("A", "B", "exchange")
TINY = 3e-10


def read_table(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt") as stream:
        return list(csv.DictReader(stream))


def index(rows):
    output = {}
    for r in rows:
        k = (r["route"], r["detector"], float(r["end"]))
        if k in output:
            raise ValueError(f"duplicate bin {k}")
        output[k] = r
    return output


def moment(row, label):
    return complex(float(row[label+"_x_mass"]), float(row[label+"_y_mass"]))


def examine(actual, pred):
    if set(actual) != set(pred):
        raise ValueError("bin keys differ")
    by_group = defaultdict(list)
    for (route, det, end), row in actual.items():
        by_group[(route, det)].append((end,row,pred[route,det,end]))
    reports=[]
    for (route,det), by_end in sorted(by_group.items()):
        cells=sorted(by_end)
        assert [c[0] for c in cells] == [(i+1)/2 for i in range(80)]
        for ix in (1,2):
            pop=math.fsum(float(c[ix][k]) for c in cells for k in NAMES)
            assert abs(1-pop)<TINY, (route,det,ix,pop)
            for _, *rows in cells:
                r=rows[ix-1]
                assert all(float(r[k]) >= -TINY for k in NAMES)
                h = float(r["home"])
                m = [moment(r,s) for s in SPECTRA]
                assert all(abs(z) <= h + TINY for z in m), (route,det,r["end"],m,h)
                # Three phases are related by exchange = B*conj(A) on each path.
                # The Gram moment matrix must be positive semidefinite.
                if h > 1e-6:
                    a,b,x = [z/h for z in m]
                    det3 = 1-abs(a)**2-abs(b)**2-abs(x)**2+2*(a*x*b.conjugate()).real
                    assert det3 > -3e-8, (route,det,ix,r["end"],det3)
        eligible = [(a,p) for _,a,p in cells if float(a["home"])>=1e-6]
        sums=[{k:math.fsum(float(c[i][k]) for c in cells) for k in NAMES} for i in (1,2)]
        spectral={}
        for label in SPECTRA:
            ea=[2. if float(p["home"])==0 else
                abs(moment(a,label)/float(a["home"])-moment(p,label)/float(p["home"]))
                for a,p in eligible]
            m=[sum(moment(c[i],label) for c in cells)/sums[i-1]["home"]
               if sums[i-1]["home"] else 0j for i in (1,2)]
            spectral[label]={"pooled_error":abs(m[0]-m[1]) if sums[1]["home"] else 2,
                             "failed_bins":sum(e>=0.01 for e in ea),"max_bin_error":max(ea,default=0.)}
        reports.append({"route":route,"detector":det,"physical_per_launch":sums[0],
                        "predicted_per_launch":sums[1],"eligible":len(eligible),
                        "missing_forecast":sum(float(p["home"])==0 for a,p in eligible),"clock":spectral})
    return reports


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actual",type=Path)
    parser.add_argument("predicted",type=Path)
    args=parser.parse_args()
    print(json.dumps(examine(index(read_table(args.actual)),index(read_table(args.predicted))),indent=2))
