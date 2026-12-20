"""Exploratory conditioning repair. Fixed fractional errors in odd differences, not in transition counts."""
from response import *
import itertools
def intervals(H,s,c,n,gaps):
    # The common gain cancels, represented by 1. For positive leading coefficient,
    # extreme ratios over the data box are attained at corners.
    y=np.array([odd(E,H,n,s,c) for E in gaps])
    B=np.linalg.inv(np.vander(gaps**2,increasing=True))
    slopes=[]
    for sign in itertools.product([-1.,1.],repeat=n):
        b=B@(y*(1+1e-4*np.array(sign)))
        if b[-1]<=0:return None
        slopes.append(b[-2]/b[-1])
    return min(slopes),max(slopes)
for j,H in enumerate(Hs):
    for s,c in itertools.product([5,20],[0,1]):
        for mode in ['initial','fixed','scaled']:
            # a pilot estimate of sqrt(b2) for scaled version. Here exact and charged.
            scale=sqrt(H*H+3*moment(2,s,c))
            g={'initial':np.array([.1,.2,.4,.8]),'fixed':np.array([.1,.8,2.,4.]),
               'scaled':scale*np.array([.2,1.2,3.,5.])}[mode]
            I=[intervals(H,s,c,n,g[:n]) for n in [2,3,4]]
            if None in I:print(j,s,c,mode,'pole');continue
            a,b,d=I
            low=(3*b[0]-10*a[1])/5/H**2
            hi=(3*b[1]-10*a[0])/5/H**2
            worst=max(abs(5*z-21*y+35*x) for x,y,z in itertools.product(*I))/H**2
            print(j,s,c,mode,'H2relative %.6f %.6f maxAbsResidual/H2 %.6f'%(low,hi,worst))
