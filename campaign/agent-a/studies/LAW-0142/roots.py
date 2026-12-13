"""Sensitivity of the disk plus one-loop crossing, with a rigid two-loop insertion."""
from modes141 import threshold,zero,gap,direct
from math import log,pi,sqrt
from scipy.optimize import brentq
import numpy as np
b=32*(1+2*log(2))/(3*pi)
fraction=3*log(2)/(1+2*log(2))
print('kinetic fraction %.12f'%fraction)
for N in (1,2,4,16):
    for s in (.01,.001):
        base=zero(N,s)
        def f(r,proj=True,full=True):
            F=threshold(r);D=4*pi*r*r/s
            x=b*s
            if not proj:return gap(N,F,D)-(N+1)*x
            if full:return gap(N,F-N*x,D,1+x/8)
            return direct(N,F-N*x,D,1+x/8)
        naive,correct,alt=[brentq(lambda r:f(r,p,h),.002,1,xtol=1e-14)
                              for p,h in [(False,False),(True,True),(True,False)]]
        assert abs(correct-alt)<1e-10
        F=threshold(base);D=4*pi*base**2/s
        pr=(8*N+F)**2/((N+1)*(64*N+F**2))
        first=base+(N+1)*b*s*pr/((f(base+1e-7,False)-f(base-1e-7,False))/2e-7)
        lead=sqrt(s*(4*N+3)/(6*pi))
        asym=lead*(1+s*(b*(4*N+3)/12+4*log(2)*(16*N+9)/(27*pi)))
        print('N gs, base D F, overlap, scalar, projector, linear, asymptotic',
              N,s,*['%.12g'%i for i in (base,D,F,pr,naive,correct,first,asym)])
        if (N,s)==(1,.01):
            assert abs(base-.0613963259837)<1e-10 and abs(naive-.0643546447697)<1e-10
            assert abs(correct-.0642834131155)<1e-10
