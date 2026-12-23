"""Retrospective diagnostic only. MAP and 68% widths, Pardo et al. arXiv:1801.08160, table 1."""
from scipy.stats import norm
from math import exp,log
import numpy as np
z=norm.ppf(.975)
for label,mode,plus,minus in [('SHoES',4.02,.07,.10),('Planck',3.98,.07,.09)]:
    sig=max(plus,minus)
    print(label,'width',sig,'nominal size .05','standardized %.6f p %.8f'%((mode-4)/sig,2*norm.sf(abs(mode-4)/sig)))
    for D in (4,4.2,5):
        delta=(D-4)/sig
        power=norm.sf(z-delta)+norm.cdf(-z-delta)
        llr=((mode-D)**2-(mode-4)**2)/(2*sig**2)
        print('D',D,'nominal power %.10f log(L4/LD) %.6f'%(power,llr))
# A simple example showing nonidentification if crossing normalization is unknown.
for D in (3,4,4.2,5):
    slope=(D-2)/2
    scale=40**(slope-1)
    assert abs(scale*40**(-slope)-1/40)<1e-14
    print('same amplitude at illustrative distance 40, D',D,'rescale %.7f'%scale)
