import csv
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
PROBES=("light","matter","C")
NETWORKS=("prompt","slow","retry")
PAIRS={"ordinary":("ordinary_34","ordinary_42"),
       "selective":("selective_34","selective_42"),
       "second":("selective_26","selective_50"),
       "clone":("clone_34","clone_42"),
       "mixed":("mixed_34","selective_42"),
       "reverse":("reverse_34","selective_34")}


def rows(p):
    with p.open() as f: return list(csv.DictReader(f))


def write(out,name,data):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(data)


def stats(p):
    mean=sum(x*w for x,w in p.items())
    return mean,sum((x-mean)**2*w for x,w in p.items())


def tv(a,b):
    return sum(abs(a.get(key,0)-b.get(key,0)) for key in a.keys()|b.keys())/2
