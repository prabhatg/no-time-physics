"""Real linear circuits or feedback oscillators for the neutral fluctuation."""
from cold import *
from scipy.stats import norm
if __name__=='__main__':
    for Q in [1277.456,2153.805107,3000.,4325.,12000.,16000.]:
        _,_,_,sol=old(Q)
        v=spectrum(sol,45,6000)
        def coarse(n):
            return spectrum(sol,30,n)
        out('Q, fine 45, N=96,192,384 L=30, frequency or growth in reference units',
            Q,v,coarse(96),coarse(192),coarse(384),sqrt(abs(v)))
    p=old(1277.456)[-1]
    x=old(3000.)[-1]
    alt=1-sqrt(spectrum(x,30,192)/spectrum(p,30,192))
    # Flat frequency relative to the initial calibrated mode, one sided
    n=12
    se=.12/sqrt(n)
    threshold=.03+norm.ppf(.99)*se
    power=norm.sf((threshold+.03-alt)/se)
    out('relative drop n threshold worst power',alt,n,threshold,power)
    assert power>.99
