"""Three independent binary X-readout populations on the reference Ramsey clock."""
import csv
import math
import numpy as np
theta,q,d=.63,.24,.18
m1=math.cos(theta)
m2=q+(1-q)*math.cos(2*theta)
m3=math.cos(theta)+(math.cos(3*theta)-math.cos(theta))*((1-q)**2+d*d)
rng=np.random.default_rng(836115)
with open("calibration_counts.csv","w",newline="") as stream:
    w=csv.writer(stream,lineterminator="\n")
    w.writerow(("contacts","launches","plus","minus"))
    for n,m in enumerate((m1,m2,m3),1):
        count=int(rng.binomial(1_000_000,(1+m)/2))
        w.writerow((n,1_000_000,count,1_000_000-count))
