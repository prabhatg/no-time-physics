"""Generate independent synthetic raw Ramsey plus counts. The estimator only opens the CSV."""
import csv
import math
import numpy as np
rng = np.random.default_rng(836115)
theta, q, N = 0.63, 0.24, 1_000_000
with open("calibration_counts.csv","w",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(["contacts","launches","plus_count","minus_count"])
    for k,c in [(1,math.cos(theta)),(2,q+(1-q)*math.cos(2*theta))]:
        hits=int(rng.binomial(N,(1+c)/2))
        w.writerow([k,N,hits,N-hits])
