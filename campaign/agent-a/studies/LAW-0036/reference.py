"""Exploratory readout extension. Both arms translate memory, reference omits the phase."""
from device import route, rules
from instrument import measure
from math import sqrt, pi
from cmath import exp
import csv

with open('reference.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['rule','q','start','sequence','phase','dark','work','quadrature'])
    for rule in rules:
        for q in (1,2,3):
            for m,seq in [(0,[[4],[2,2],[1]*4][q-1]),(0,[2]),(15,[2])]:
                end,k=route(rule,m,seq)
                assert end==(m+sum(seq))%17
                d,*obs=measure(1/sqrt(2),-exp(2j*pi*q*k/17)/sqrt(2))
                assert d==q*k%17
                w.writerow([rule,q,m,'+'.join(map(str,seq)),d,*[round(y,12) for y in obs]])
print('27 matched-translation reference tests')
