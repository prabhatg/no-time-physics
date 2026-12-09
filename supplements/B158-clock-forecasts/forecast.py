"""Prospective analytic predictions for lattice refinement. No detector or outcome data."""
from math import asin, cos, sin, sqrt, tan
import csv
import sys


def normalized_rate(theta, v):
    gamma=1/sqrt(1-v*v)
    if abs(v)>=cos(theta):
        raise ValueError("Requested ray outside the monotone positive-band branch")
    k=asin(gamma*v*tan(theta))
    omega=asin(gamma*sin(theta))
    return (omega-v*k)/theta


if __name__=="__main__":
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(("step_scale","updates_per_leg","theta_A_rad","theta_B_rad","velocity","rate_A","rate_B","B_minus_A","ideal_optical_rate","common_rate_lower_bound"))
    for denominator in (1,2,4,8):
        scale=1/denominator
        a,b=.25*scale,.8*scale
        for v in (0.,.3,.6):
            A,B=normalized_rate(a,v),normalized_rate(b,v)
            out.writerow((scale,40*denominator,a,b,v,f"{A:.12f}",f"{B:.12f}",f"{B-A:.12f}",f"{sqrt(1-v*v):.12f}",f"{abs(B-A)/2:.12f}"))
