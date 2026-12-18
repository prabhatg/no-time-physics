"""Free-pair grid calibration. Leading limits are exact, finite-h values numerical."""
from fractions import Fraction as Q
import numpy as np

a,b=Q(3,4),Q(9,10)
g=np.sqrt(4/27)

def energy(p,q):
    # First zero of the active axial 3x3 block, with q the charge sign.
    # The inactive blocks stay gapped on this interval.
    H=np.diag([1.0,169/81,2.0])+p*p*np.eye(3)
    H[0,1]=H[1,0]=H[1,2]=H[2,1]=g*p
    mu=q*np.array([1/3,1/9,1/3])
    lo,hi=0.0,1.5
    for _ in range(65):
        e=(hi+lo)/2
        if np.linalg.eigvalsh(H-np.diag((e-mu)**2))[0]>0:lo=e
        else:hi=e
    return (lo+hi)/2

for n,expect in ((1,Q(3,2)),(2,Q(33,40)),(11,Q(9,11))):
    value,r=min((2*(a*j*j+b*(n-j)**2)/(n*n),j) for j in range(n+1))
    assert value==expect
    for h in (0.01,0.001):
        E,i=min((energy(j*h,1)+energy((n-j)*h,-1),j)
                for j in range(-3,n+4))
        observed=(E**2-4)/(n*h)**2
        assert i==r
        print(n,r,value,h,'%.7f'%observed)
