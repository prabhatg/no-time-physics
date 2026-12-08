"""Next-encounter event law samples the finite release line."""
import csv
from math import comb
import numpy as np
from scipy.integrate import quad
from scipy.stats import gamma
from run import T,save

with open("writer_results.csv") as input_file:
    pending={row["packet"]:float(row["pending_F_survival"]) for row in csv.DictReader(input_file)}
rows=[]
for L in (12,24):
    values={}
    for mean in (6.,12.):
        for n in (1,16):
            rate=n/mean
            j=np.arange(2*L+1)
            weights=np.array([comb(2*L,int(x)) for x in j],dtype=float)/4.**L
            mode=(rate/(rate-1j*(j-L)*np.pi/T))**n
            analytic=float(np.dot(weights,mode).real)
            distribution=gamma(a=n,scale=1/rate)
            limit=distribution.ppf(1-1e-13)
            numerical=quad(lambda t:np.cos(np.pi*t/(2*T))**(2*L)*distribution.pdf(t),
                           0,limit,epsabs=1e-12,limit=400)[0]
            assert abs(numerical-analytic)<1e-9
            rows.append((L,mean,n,rate,.005*n,analytic,1-analytic,numerical,
                         1-analytic*(1-pending["reference"]),1-analytic*(1-pending["held"])))
            if mean==6.:
                assert 1e-6<analytic<1
                values[n]=1-analytic
    assert abs(values[1]-values[16])>.03
save("encounter","L mean stages rate energy root commit quadrature_root old_F_reference old_F_held",rows)
