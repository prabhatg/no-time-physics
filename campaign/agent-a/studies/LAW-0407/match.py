"""Frozen summary likelihood. Arb enclosures apply to arithmetic given a linearized Gaussian error law."""
from flint import arb as A, ctx
from csv import DictReader
from scipy.special import ndtri,ndtr,log_ndtr
from math import log
ctx.prec=192
with open('inputs.tsv') as f:
    inp={r['name']:(A(r['value']),A(r['sigma'])) for r in DictReader(f,delimiter='\t')}
E,e=inp['Ae']
s,u=inp['s']
q,v=inp['alpha3']
# Independent one-loop charge count per generation, then add the light doublet
Y2=sum(A(n)*y*y/36 for n,y in [(6,1),(3,-4),(3,2),(2,-3),(1,6),(1,0)])
b1=A(3)/5*(2*Y2+A(1)/6)
b2=-A(22)/3+4+A(1)/6
b3=-A(11)+4
assert b1.contains(A(41)/10) and b2.contains(-A(19)/6) and b3.contains(-7)
c=(b3-b2)/(b1-b2)
a1=A(3)/5*(1-s)*E
a2=s*E
t=(a1-a2)/(b1-b2)
U=a2-b2*t
pred=U+b3*t
assert (pred-(a2+c*(a1-a2))).contains(0)
delta=1/q-pred
parts=(pred/E*e,(1-8*c/5)*E*u,v/q**2)
sd=sum(x*x for x in parts).sqrt()
lo=parts[2]-sum(parts[:2])
hi=sum(parts)
def fmt(x,n=7):
    a=float(x)
    assert x.rad()<A('1e-36')*max(1,abs(a))
    return f'{a:.{n}f}'
def score(sig,width):
    V=sig**2
    W=V+width**2
    return ((V/W).log()+delta**2*(1/V-1/W))/(2*A(10).log())
def main():
    print("one-loop",*(fmt(i) for i in (b1,b2,b3)))
    print("A1 A2 U log10(MU/MZ)",*(fmt(i) for i in (a1,a2,U,2*A.pi()*t/A(10).log())))
    print("A3 predicted observed alpha3 predicted required shift",*(fmt(i) for i in (pred,1/q,1/pred,delta)))
    print("contributions",*(fmt(i) for i in parts),"independent",fmt(sd),"all correlations",fmt(lo),fmt(hi))
    print("five sigma nonlinear box in required shift (all eight corners)")
    from itertools import product
    box=[1/(q+i*v)-(E+j*e)*(s+k*u+c*(A(3)/5-8*(s+k*u)/5)) for i,j,k in product((-5,5),repeat=3)]
    print(fmt(min(box)),fmt(max(box)))
    print("theory SD | z | log10 p | power(5) | log10 BF(add/direct) for widths 2,5,10 | reverse(5) | correlation range(5)")
    for h in [0,A(1)/2,1,2,5]:
        sig=(sd**2+h**2).sqrt()
        z=abs(delta/sig)
        logp=(log(2)+log_ndtr(-float(z)))/log(10)
        z0=ndtri(.975)
        d=5/float(sig)
        power=ndtr(d-z0)+ndtr(-d-z0)
        bf=[score(sig,w) for w in (2,5,10)]
        print(str(float(h)),fmt(z,5),f'{logp:.5f}',f'{power:.6f}',*(fmt(x,5) for x in bf+[-bf[1]]),
              *(fmt(score((x*x+h*h).sqrt(),5),5) for x in (hi,lo)))
    print("external sign vs central, conditional on same low-energy matching, log10 likelihood ratio",0)
    print("offset 5, 90 percent power, sufficient total error",f'{5/(ndtri(.975)+ndtri(.9)):.6f}')
if __name__=='__main__': main()
