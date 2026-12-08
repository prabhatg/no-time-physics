"""Predict from four calibration settings. All arithmetic in the lock is exact."""
import argparse
import csv
import hashlib
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from bench import write_bench

WORDS = {"order":("AB","BA"),"repeat":("AAB","BBA"),
         "unequal":("ABB","AA"),"identical":("ABA","ABA")}
MARKERS = ("off","unread","read_upper","read_lower")


def sqrt_fraction(n):
    r = F(isqrt(n.numerator),isqrt(n.denominator))
    if r*r != n:
        raise ValueError("This benchmark expects rational calibrated amplitudes.")
    return r


def fit(path):
    with path.open() as stream:
        rows = {r["calibration"]:r for r in csv.DictReader(stream)}
    rates = {}
    for j in "AB":
        p,q = F(rows[j]["population"]),F(rows[j]["signed_Q"])
        c,s = sqrt_fraction(1-p),sqrt_fraction(p)
        assert c>0 and s>0 and 2*s*c == q
        rates[j] = (c,s)
    z = tuple(2*F(rows[key]["P_plus"])-1 for key in ("empty_real","empty_minus_quarter"))
    assert sum(t*t for t in z)==1
    return rates,z


def word(letters,rates):
    # In this gauge the actual state is (s,-ia,-ib). Rotate one material pair.
    v = [F(1),F(0),F(0)]
    for name in letters:
        j = "SAB".index(name)
        c,s = rates[name]
        v[0],v[j] = c*v[0]-s*v[j], s*v[0]+c*v[j]
    return v


def intensity(left,right,re,im):
    # Fold the phase and output-port sign into re+i im for the lower amplitude.
    # Both balanced splitters together supply a factor 1/2 to each route amplitude.
    a = [(u+re*v, im*v) for u,v in zip(left,right)]
    mass = sum(x*x+y*y for x,y in a)/4
    # The physical B component is −i times its gauge amplitude.
    numer = (a[2][0]*a[0][0] + a[2][1]*a[0][1])/2
    return mass,numer


def predictions(bfile):
    rates,z = fit(bfile)
    output = []
    for case,(upper,lower) in WORDS.items():
        u,v = word(upper,rates),word(lower,rates)
        empty = [F(0)]*3
        upper_term = intensity(u,empty,F(0),F(0))
        lower_term = intensity(empty,v,F(1),F(0))
        incoherent = tuple(a+b for a,b in zip(upper_term,lower_term))
        x,y = F(1),F(0)
        for k in range(5):
            for port,sgn in (("+",1),("-",-1)):
                for marker in MARKERS:
                    mixture = {"off":incoherent,"unread":incoherent,
                               "read_upper":upper_term,"read_lower":lower_term}[marker]
                    val = intensity(u,v,sgn*x,sgn*y) if marker=="off" else mixture
                    row = dict(case=case,upper=upper,lower=lower,k=k,port=port,marker=marker)
                    for prefix,(p,s) in (("wave",val),("mixture",mixture)):
                        row.update({prefix+"_P":str(p),prefix+"_sB":str(s),
                                    prefix+"_QB":str(s/p) if p else ""})
                    output.append(row)
            x,y = x*z[0]-y*z[1], x*z[1]+y*z[0]
    return output


def lock(out):
    out.mkdir(parents=True,exist_ok=True)
    bench = out/"calibration.csv"
    table = out/"forecast.csv"
    write_bench(bench)
    rows = predictions(bench)
    with table.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (out/"lock.sha256").write_text("".join(
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in (bench,table)))
    print(f"Locked {len(rows)} branch predictions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path(__file__).resolve().parent)
    lock(parser.parse_args().out)
