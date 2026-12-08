"""Independently validate the two-shell lapse identity exactly and the predicted distances by quadrature."""
import argparse
from fractions import Fraction as Q
import math
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq
from gravity import read
from predict import write

def main():
    p=argparse.ArgumentParser();p.add_argument('forecasts',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    mi,mo,rs,rl,rh,home,mirror=[Q(s) for s in ('0.125','0.135','1.60','1.51','1.78','1.18','1.96')]
    def f(m,r):return 1-2*m/r
    # At fixed end masses the squared lapse product is a Mobius function of intermediate mass.
    def squared(mid):
        return f(mid,rl)*f(mo,rh)/(f(mi,rl)*f(mid,rh))
    ratio=f(mo,rs)/f(mi,rs)
    v0=f(mi,rl)*ratio/f(mo,rh)
    candidate=(1-v0)/(2/rl-2*v0/rh)
    assert squared(candidate)==ratio and squared(mi)>ratio>squared(mo)
    assert mi<candidate<mo
    def calc(shells,masses):
        parts=list(zip([home,*shells],[*shells,mirror],masses))
        den=math.prod(math.sqrt(float(f(right,r)/f(left,r))) for (r,left,right) in zip(shells,masses,masses[1:]))
        lapse_home=den*math.sqrt(float(f(mi,home)));ro=ra=0
        for (l,h,m) in parts:
            ro+=quad(lambda x:1/math.sqrt(1-2*float(m)/x),float(l),float(h),epsabs=1e-13)[0]
            ra+=quad(lambda x:2*lapse_home/(den*(1-2*float(m)/x)),float(l),float(h),epsabs=1e-13)[0]
            if h!=mirror:
                j=shells.index(h)
                den/=math.sqrt(float(f(masses[j+1],h)/f(masses[j],h)))
        return ro,ra
    one=calc([rs],[mi,mo]);two=calc([rl,rh],[mi,candidate,mo])
    pred={r['reading']:r for r in read(a.forecasts)}
    for j,tag in enumerate(['rod','roundtrip_home_proper_time']):
        assert abs(one[j]-float(pred[tag]['single']))<1e-12 and abs(two[j]-float(pred[tag]['split']))<1e-12
    out=[dict(gap_mass_numerator=candidate.numerator,gap_mass_denominator=candidate.denominator,
              squared_lapse_ratio_numerator=ratio.numerator,squared_lapse_ratio_denominator=ratio.denominator,
              rod_difference=two[0]-one[0],radar_difference=two[1]-one[1])]
    write(a.output,out)
if __name__=='__main__':main()
