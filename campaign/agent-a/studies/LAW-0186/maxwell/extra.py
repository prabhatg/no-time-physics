import control as u,ctypes,sys
import numpy as np
from math import pi
u.func=ctypes.CDLL(sys.argv[1]).routes
u.func.restype=None
for kind,counts,reps in [('poisson',[128,512,2048],24),('fixed',[81,256,625],12)]:
    for N in counts:
        for rep in range(reps):
            P,O=u.sample(4,N,rep,kind)
            n,g,z,long=u.calc(P,O)
            for alpha in [.25,.4,.75,1.]:
                w=u.weights(N**(alpha-1),n)/(u.c*u.T**4)*n*(n-1)*u.C/(2*9*pi*pi/16)
                m=abs(w)*z[:,0]
                print(kind,N,rep,len(P),O.sum(),'corrected',alpha,*('%.11g'%x for x in [*(w@z),m.sum(),m@long]),flush=True)
