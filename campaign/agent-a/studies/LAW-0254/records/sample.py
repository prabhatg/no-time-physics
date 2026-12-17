import numpy as np
from itertools import product
from math import sin,cos,exp
rng=np.random.Generator(np.random.PCG64(254041))
n=16_000_000
for i,s,h,b,j in product(range(3),(1,2),(-1,1),range(-2,3),range(2)):
 r=(1,1.5,2.5)[i]
 V=.975*exp(-.20*s*(r+.12))
 phase=.15+.05*i+.08*s+.02*b+.03*h+.18*b*h*r*r
 clicks=rng.binomial(n,.94)
 plus=rng.binomial(clicks,(1+V*(cos,sin)[j](phase))/2)
 print(i,s,h,b,j,plus,clicks-plus,n-clicks)
