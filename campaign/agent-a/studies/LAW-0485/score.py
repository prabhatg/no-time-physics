from math import pi,cos,comb,sqrt,log
import csv
import numpy as np
from scipy.stats import norm,binom
def cap(d,m):
    C=np.array([[comb(2*d,d+i-j)/4**d if abs(i-j)<=d else 0. for i in range(m+1)] for j in range(m+1)])
    return np.linalg.eigvalsh(C)[-1]
for d in (1,2,3,4,5,6,10,20):
    print("D %d peak %.9f reference span for 0.95 %d"%(d,cap(d,d),next(m for m in range(1,101) if cap(d,m)>=.95)))
for m in range(1,11):
    assert abs(2*cap(1,m)-1-cos(pi/(m+2)))<1e-12
# Figure 2a(iii), vertical pixels from the published arXiv PDF screenshot.
top,bottom,bar=217,256,229
print("fig.2a estimate %.6f two-pixel edge sensitivity %.6f %.6f"%(
    (bottom-bar)/(bottom-top),(bottom-2-bar-2)/(bottom-top),(bottom+2-bar+2)/(bottom-top)))
print("nominal W/h (MHz), D=5",5/(2*.640))
def mmin(v):
    return next(m for m in range(1,64) if cos(pi/(m+2))>=v)
rows=list(csv.DictReader(open("inputs.csv")))
for row in rows:
    j,sj,loss,sl,c,s=[float(row[key]) for key in list(row)[2:]]
    z=(c-.5)/s
    # H0 uniform true contrast [0,1/2], H1 uniform [0,1].
    def evidence(u):
        return (norm.cdf((u-c)/s)-norm.cdf(-c/s))/u
    lo=c-norm.ppf(1-.025/4)*s
    p=norm.sf(z)
    print(row["panel"],row["side"],"T_ms %.6f ± %.6f z %.4f p %.5g profile_log_L %.4f log10_BF %.4f"%(
        250/j,250*sj/j**2,z,p,-z*z/2,log(evidence(1)/evidence(.5))/log(10)))
    print("lower simultaneous %.6f bias %.6f M at mean/low %d/%d power C=.56 %.6f"%(
        lo,lo-.5,mmin(c),mmin(lo),norm.sf(norm.ppf(1-.025/4)-.06/s)))
    # adversarial stress test: if the listed number is conditional on survival,
    # and every missing trial has the opposite harmonic, constant missing fraction.
    l=loss+3*sl
    print("stress constant loss %.5f unconditional lower contrast %.7f"%(l,(1-l)*lo-l))
for pair in (rows[:2],rows[2:]):
    ds=[float(r["contrast"])-.5 for r in pair]
    den=sum(float(r["fit_error"]) for r in pair)
    print("average z at maximal positive fit correlation %.5f"%(sum(ds)/den))
# prospective paired randomized design
for n,p0,p1 in [(256,.75,.90),(128,.25,.5625),(256,.25,.5625)]:
    k=int(binom.ppf(.99,n,p0))+1
    print("N %d null %.3f alt %.4f critical %d size %.8f power %.8f"%(
        n,p0,p1,k,binom.sf(k-1,n,p0),binom.sf(k-1,n,p1)))
print("64 all successes at swap fidelity %.9f"%(.9338788657**64))
for w in [1,10]:
    print("g=2pi * 1kHz omega=2pi * %d kHz duration ms lower %.6f upper %.6f"%(
        w,5/6+1/(2*sqrt(2)*w),5/6+4.8210320552/(2*pi*w)))
# Absolute systematic allowances for two-arm decisions and a pulse order test.
for n,p0,p1 in [(128,.28,.5325),(128,.9338788657+.01,.99),(256,.76,.89)]:
    k=int(binom.ppf(.99,n,p0))+1
    print("robust N %d null %.8f alt %.4f critical %d size %.8f power %.8f"%(n,p0,p1,k,binom.sf(k-1,n,p0),binom.sf(k-1,n,p1)))
