"""Gain tolerance for parent two-phase readout. Factorial dummy intervention."""
import numpy as np
rng=np.random.default_rng(33107)
# Simulated pair of independent records. Identical phase history, coupling on/off.
a=.00032
for H in (2.92,-.92):
    e=.01/(abs(1-H*H)+.01*abs(H))
    print('H maximal sufficient symmetric gain imbalance at .01 error',H,e)
    for y in [e,-e]:
        assert abs((H+y)/(1+y*H)-H)<=.01+1e-12
    x=a/2*np.array([1+H,1-H])
    for dummy in (False,True):
        # Phase-only rival has matched "on" data and the same phase in both arms.
        y=np.array([x,np.zeros(2) if not dummy else x])
        rate=4096*4000000
        C=rng.poisson(rate*np.exp(y))
        contrast=np.log(C[0]/C[1])@np.array([1,-1])
        se=np.sqrt((1/C).sum())
        print('phase only',dummy,'contrast SE',contrast,se)
        assert abs(contrast-(0 if dummy else a*H))<5*se
# Weak static de Sitter term, 1 m and one astronomical unit.
from scipy.constants import c,astronomical_unit,parsec
H0=70*1000/(1e6*parsec)
for r in (1.,astronomical_unit):
    print('metres rms clock difference at A=.01',r,.01*(H0*r/c)**2/2)
