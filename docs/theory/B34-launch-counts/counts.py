"""Post-primary finite-count interpretation of the registered T103 home-yield test."""
import csv
import math
import sys
from pathlib import Path

from scipy.stats import binom

ROOT=Path(__file__).resolve().parents[3]
with (ROOT/"experiments/T103/observations.csv").open() as f:
    data=next(r for r in csv.DictReader(f) if r["case"]=="held")
p0=float(data["predicted_home"])
p1=float(data["home_yield"])
alpha=.05
rows=[]
for n in (1000,10000,100000,250000,400000,500000,1000000):
    k=int(binom.ppf(alpha,n,p0))
    if binom.cdf(k,n,p0)>alpha: k-=1
    size=binom.cdf(k,n,p0)
    assert size<=alpha and binom.cdf(k+1,n,p0)>alpha
    rows.append(dict(launches=n,forecast_p=p0,simulated_p=p1,
                     expected_home_forecast=n*p0,expected_home_simulated=n*p1,
                     reject_at_most=k,actual_size=size,power=binom.cdf(k,n,p1)))
with Path(sys.argv[1]).open("w",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
