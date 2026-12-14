from fractions import Fraction as F
from stress import D,vals,L
import numpy as np
V=[-F(1,3),1,1,-F(11,3),2]
assert sum(V)==0 and sum(i*v for i,v in enumerate(V,1))==0
print('higher power witness curvature',sum(i*i*v for i,v in enumerate(V,1)))
print('shear counterexample',np.linalg.eigvalsh([[4,1,0],[1,4,0],[0,0,-2]]))
print('identical composition, scalar acceleration and difference',2*3,(2-2)*3)
A=np.array(D['matrix'])
print('area curvature check',A[0,0]-(36*np.pi**2+2*D['stress'][0]-3*D['stress'][1]+D['stress'][3]))
for n in (32,64):
    z=np.load('classification%d.npz'%n)
    print('cut',n,'status bits and totals',np.unique(z['mask'],return_counts=True))
print('changes in classifications',np.count_nonzero(np.load('classification32.npz')['mask']!=np.load('classification64.npz')['mask']))
raw=np.load('history.npz')
for name in raw.files:
    q=raw[name]
    # Geometric light distance and a pair of calorimetric records.
    from scipy.integrate import simpson
    eta=simpson(1/q[:,5],x=q[:,0])
    print(name,'comoving null distance',eta,'proper at reception',eta*q[-1,5],
          'comoving photon entropy drift',np.ptp((q[:,12]-q[:,11])**.75*q[:,5]**3))
