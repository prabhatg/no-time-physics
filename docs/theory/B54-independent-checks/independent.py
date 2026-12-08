"""Independent finite supported-frame gradient inversion and stationary shell matching."""
import argparse
import csv
import json
import math
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq

SHORT={'a':.90,'b':1.75,'m':.112,'lo':1.055,'hi':1.145,'q':4}
LONG={'pearl':(1.04,2.55,.171,(1.55,1.38),4), 'amber':(.98,3.05,.198,(1.78,1.53),8)}
def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
        w.writerows({k:format(v,'.13g') if isinstance(v,float) else v for k,v in r.items()} for r in rows)
def read(path):
    with path.open() as f:return list(csv.DictReader(f))
def N(m,r):return math.sqrt(1-2*m/r)
def proper_force(m,r):return m/r**2/N(m,r)
def S(m):
    l,h=SHORT['lo'],SHORT['hi']
    # The supported-force gradient is an average of the local derivative in proper length.
    # Integrating it avoids differencing the endpoint support forces in the predictor.
    def tidal_shape(r):return 2*m/r**3 + m*m/(r**4*N(m,r)**2)
    arm=quad(lambda r:1/N(m,r),l,h)[0]
    return quad(lambda r:tidal_shape(r)/N(m,r),l,h)[0]/arm
def mass(k,a,m,q):return a/2*(1-(N(m,a)+q*k/a)**2)
def kfrom(mm):
    a,m,q=SHORT['a'],SHORT['m'],SHORT['q']
    return a/q*(N(mm,a)-N(m,a))
def calibration(raw):
    vals=read(raw);m=SHORT['m'];h=SHORT['hi'];l=SHORT['lo']
    def measured(r,p):return (float(r[p+'_force_over_mass_lo'])-float(r[p+'_force_over_mass_hi']))/float(r[p+'_arm'])
    c=[measured(r,'after')-measured(r,'before') for r in vals];s=math.fsum(c)/len(c)
    se=.0015/math.sqrt(len(c));base=S(m)
    def invert(x):return kfrom(brentq(lambda mm:S(mm)-base-x,.044,m,xtol=5e-16))
    best=invert(s);ci=[invert(s+1.96*se),invert(s-1.96*se)]
    gd=[float(r['after_force_over_mass_hi'])-float(r['before_force_over_mass_hi']) for r in vals]
    high=kfrom(brentq(lambda mm:proper_force(mm,h)-proper_force(m,h)-math.fsum(gd)/len(gd),.044,m,xtol=5e-16))
    alt=best*1.25
    gain=s/(S(mass(alt,SHORT['a'],m,4))-base)
    hi_minus_lo=max(gd)-min(gd)
    assert hi_minus_lo<2e-12
    return dict(shots=len(c),contrast=s,mean_sigma=se,estimate=best,low95=ci[0],high95=ci[1],
                high_balance_estimate=high,range_of_high_raw_changes=hi_minus_lo,
                high_vs_contrast_sigma=(high-best)/((ci[1]-ci[0])/3.92),
                unknown_gain_alternative_strength=alt,unknown_gain_alternative_gain=gain)
def fields(a,b,m,r,q,k,fraction):
    s=a+.48*(b-a);mi=mass(k,a,m,q);mw=mi+fraction*(m-mi)
    # Normalize to the static observer at b. The induced lapse must be continuous at s.
    midnorm=N(mw,b);join=N(mw,s)/N(mi,s)
    def ratio(x):
        return N(mi,x)*join/midnorm if x<s else N(mw,x)/midnorm
    def radial(x):return 1/N(mi if x<s else mw,x)
    def integrand(x,kind):
        if kind=='rod':return radial(x)-1/N(m,x)
        return 2*(radial(x)/ratio(x)-N(m,b)/N(m,x)**2)
    ans={kind:quad(lambda x:integrand(x,kind),r,b,points=[s] if r<s else [])[0] for kind in ('rod','radar')}
    ans['frequency']=ratio(r)-N(m,r)/N(m,b)
    ans['tide_inner']=2*(mi-m)/r**3
    ans['tide_above_shelf']=2*(mw-m)/((s+b)/2)**3
    ans['exterior_tide']=0.
    return ans
def forecasts(raw,out):
    cal=calibration(raw)
    write(out/'meter-fit.csv',[cal])
    rows=[]
    for case,(a,b,m,sites,q0) in LONG.items():
        for r in sites:
            for q in (q0,0):
                allk=[cal[key] for key in ('estimate','low95','high95')]
                ans={f:[fields(a,b,m,r,q,k,f) for k in allk] for f in (0,.5)}
                for field,nom in ans[0][0].items():
                    alt=ans[.5][0][field];lo,hi=sorted([ans[0][i][field] for i in (1,2)])
                    rows.append(dict(layout=case,plane=r,quanta=q,reading=field,nominal=nom,
                                    nominal_low95=lo,nominal_high95=hi,trapped=alt,
                                    half_gap=abs(nom-alt)/2,threshold=.0001,
                                    equivalent_both_at_threshold=int(abs(nom-alt)/2<=.0001)))
    write(out/'shelf-forecasts.csv',rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('meter_raw',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();forecasts(args.meter_raw,args.out)
