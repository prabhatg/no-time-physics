"""Fourier proposal. Values after W, q, model use nearest ticks of 10^-12."""
from flint import arb as A,ctx
ctx.prec=140
def emit(x):
    n=round(float(x*10**12))
    assert abs(x*10**12-n)<1
    return n
for W in (8,12,16,24,32):
    for q in (2,W//2):
        d=4*(A.pi()*q/W).sin()**2
        for name in ['N','U','L','R','H']:
            r=d/16
            if name=='H':r=r*(2-d)/2
            if name=='N': p,m=A(1),A(1)
            if name=='U': p=m=1+r
            if name=='L': p,m=1+r,1-r
            if name in ['R','H']:
                rr=r*r
                p,m=(1-rr+2*r)/(1+rr),(1-rr-2*r)/(1+rr)
            s=(p*p+m*m)/2
            print(W,q,name,*map(emit,[p,m,s,1/s,p*m/s,p*p/s,m*m/s]),sep=',')
