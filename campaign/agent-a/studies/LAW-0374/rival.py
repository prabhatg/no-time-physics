"""Independent dimensionless frame and simultaneous phase checks. Rational log increments."""
from fractions import Fraction as Q
from math import exp, log, fsum
import sympy as sy

def frame():
    s,w,l6=sy.symbols("sigma omega ell6")
    def low(x,m):
        z=7*x
        for n in (6,5,4):
            b=lambda j: 11-2*sy.Rational(j,3)
            z+=(b(n-1)-b(n))*m
        return sy.expand(z/9)
    a=low(l6,s)
    assert sy.simplify(low(l6-w,s-w)-(a-w))==0
    assert low(0,s)==2*s/9
    print("electron-frame log Lambda3 drift, correctly transformed and reset",low(-s,0),low(0,0))
    M,d,k,t=sy.symbols("M d k t",positive=True)
    O=sy.exp(k*d*t/M)
    F=M**2/O**2
    K=(1-6*M**2*(sy.diff(O,t)/O)**2)/O**2
    kin=sy.simplify(K/F+sy.Rational(3,2)*(sy.diff(F,t)/F)**2)
    print("mixed kinetic invariant",kin)
    assert kin==1/M**2
    # Separate proper duration, path length, frequency, inverse rod length and event measure.
    rows=[(2,3,5,7,11,13,17),(3,1,2,19,23,29,31),(Q(1,4),8,1,2,3,5,7)]
    def read(data):
        return [sum(Q(t)*v for _,t,_,v,_,_,_ in data),
                sum(Q(x)*r for _,_,x,_,r,_,_ in data),
                sum(Q(rho)*V for _,_,_,_,_,rho,V in data)]
    alt=[(1,o*t,o*x,Q(v)/o,Q(r)/o,Q(rho)/o**4,V*o**4) for o,t,x,v,r,rho,V in rows]
    assert read(rows)==read(alt)
    assert sum(x[1] for x in rows)!=sum(x[1] for x in alt)
    assert sum(x[2] for x in rows)!=sum(x[2] for x in alt)
    print("phase, rod number, expected count preserved",*[str(v) for v in read(rows)])

sequence=(1,-1,-1,1,-1,1,1,-1)

def measure(F,s,mode):
    # Work with toy positive phases including two slot gains and a spectator standard.
    mp=1836*exp((2/9+7*F/9)*s)
    me=exp(s)
    ref=3500*exp(.45*s)
    ratio=log(1836)-log(mp/me)
    v=[]; w=[]
    for j,p in enumerate(sequence):
        # Drift changes across plateaus, as well as within them.
        z=(1+j+2*j*j)*0.001*(1+1e5*s)
        if mode=="mimic":
            z+=p*ratio
        if mode=="arbitrary":
            z+=(2,1,-3,4,0,-2,8,-1)[j]*.12*(1+1e4*s)
        B1=(10+j**3)*exp(z/2)
        B2=(10+j**3)*exp(-z/2)
        e_gain=exp(ratio) if mode=="species" else 1
        e,pn=e_gain/me,1/mp
        A,C=(B1*e,B2*pn) if p==1 else (B1*pn,B2*e)
        ra,rb=B1/ref,B2/ref
        v.append(p*log(A/C))
        w.append(p*log((A/ra)/(C/rb)))
    return fsum(v)/8,fsum(w)/8

def swap():
    moments=[sum(p*j**n for j,p in enumerate(sequence)) for n in range(4)]
    print("signed swap moments",*moments)
    assert moments[:3]==[0]*3
    print("F, drift, raw shift, referenced shift (parts per million in log)")
    for F in (0,.1,1):
        expected=-7/9*(1-F)*1e-6
        for mode in ("quadratic","mimic","arbitrary","species"):
            y=measure(F,1e-6,mode)
            x=measure(F,0,mode)
            a,b=(yi-xi for yi,xi in zip(y,x))
            print("%.1f %s %.9f %.9f"%(F,mode,a*1e6,b*1e6))
            if mode=="quadratic": assert abs(a-expected)<1e-12
            if mode in ("mimic","species"): assert abs(a)<1e-12
            assert abs(b-(0 if mode=="species" else expected))<1e-12
        print("disjoint per-record log bound in ppb (strict) %.7f"%(abs(expected)*1e9/16))

if __name__=="__main__":
    frame()
    swap()
