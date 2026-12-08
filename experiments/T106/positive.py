"""Positive spectra fitted only to the first reference observation."""
import csv
import numpy as np
from record import ROOT,write
with (ROOT/'observations.csv').open() as f:
    data=list(csv.DictReader(f))
rows=[]
for L in (4,5):
    subset=[r for r in data if int(r['L'])==L]
    t0,obs,ge=map(float,[subset[0]['argument'],subset[0]['survival'],subset[0]['bright_gap']])
    for mult in (2,3):
        def amplitudes(t):
            return (1+np.exp(-1j*ge*t))/2, np.exp(-1j*mult*ge*t)
        a,b=amplitudes(t0)
        poly=[abs(b-a)**2,2*np.real((b-a)*a.conjugate()),abs(a)**2-obs]
        roots=sorted(r.real for r in np.roots(poly) if abs(r.imag)<1e-10 and 0<=r.real<=1)
        for r in subset:
            p,q=amplitudes(float(r['argument']))
            u=roots[0] if roots else -1
            pred=abs((1-u)*p+u*q)**2 if roots else -1
            rows.append(dict(L=L,upper_multiple=mult,gap=ge,roots=len(roots),upper_weight=u,
                             reference=r['reference'],branch=r['branch'],actual=r['survival'],predicted=pred,
                             error=abs(pred-float(r['survival'])) if roots else -1))
write('positive-spectra.csv',rows)
