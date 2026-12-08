"""Static Schwarzschild antiderivatives provide a second implementation of the two-shell probe."""
import argparse
import math
from pathlib import Path
from independent import LONG,read,write

def quantities(a,b,m,r,q,k,eta):
    dm=q*k*math.sqrt(1-2*m/a)+(q*k)**2/(2*a)
    inside=m-dm;outer=m-(1-eta)*dm;s=a+.48*(b-a)
    def aL(v,x):return math.sqrt(x*(x-2*v))+2*v*math.log(math.sqrt(x)+math.sqrt(x-2*v))
    def opt(v,x):return x+2*v*math.log(x-2*v)
    def fac(v,x):return math.sqrt(1-2*v/x)
    first=fac(outer,b)*fac(inside,s)/fac(outer,s);second=fac(outer,b)
    ref=fac(m,b);beye=(s+b)/2
    return dict(rod=(aL(inside,s)-aL(inside,r)+aL(outer,b)-aL(outer,s))-(aL(m,b)-aL(m,r)),
                radar=2*(first*(opt(inside,s)-opt(inside,r))+second*(opt(outer,b)-opt(outer,s))-ref*(opt(m,b)-opt(m,r))),
                frequency=fac(inside,r)/first-fac(m,r)/ref,
                tide_inner=-2*dm/r**3,tide_above_shelf=-2*(1-eta)*dm/beye**3,exterior_tide=0.)
def check(path,fit,out):
    k=float(read(fit)[0]['estimate']);certs=[]
    for row in read(path):
        case=row['layout'];r=float(row['plane']);q=int(row['quanta']);key=row['reading']
        a,b,m,_,_=LONG[case]
        baseline=quantities(a,b,m,r,q,k,0)[key]
        rival=quantities(a,b,m,r,q,k,.5)[key]
        err=max(abs(baseline-float(row['nominal'])),abs(rival-float(row['trapped'])))
        assert err<1e-12
        certs.append(dict(layout=case,site=r,quanta=q,reading=key,baseline=baseline,rival=rival,worst_reconstruction_error=err))
    write(out,certs)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('forecast',type=Path);a.add_argument('fit',type=Path);a.add_argument('out',type=Path)
    p=a.parse_args();check(p.forecast,p.fit,p.out)
