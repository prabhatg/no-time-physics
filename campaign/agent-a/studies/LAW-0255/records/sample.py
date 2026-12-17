from math import cos,sin,exp
from itertools import product
import numpy as np
rng=np.random.Generator(np.random.PCG64(255019))
N=160_000_000
for p,m,b,h,j,q in product(range(2),(.15,.60),(-1,1),(-1,1),range(2),range(2)):
 phase=.25+.02*b+.03*h+.01*j+b*h*(.04+.01*p+m*j)
 visibility=.975*exp(-.2*1.12)
 clicks=rng.binomial(N,.94)
 right=rng.binomial(clicks,(1+visibility*(cos,sin)[q](phase))/2)
 print(p,m,b,h,j,q,right,clicks-right,N-clicks)
