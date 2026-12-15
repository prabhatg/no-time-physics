from itertools import product,combinations
import numpy as np
from scipy.linalg import eigh
from math import asinh,sqrt
def kernels(x,b):
 q=np.sqrt(x); A=np.zeros((3,3));V=A.copy()
 for i,j in combinations(range(3),2):
  k=3-i-j;g=1-(x[i]+x[j])/12+b*x[i]*x[j]
  A[k,k]+=g
  z=np.zeros(3);z[i]=q[j];z[j]=-q[i];M=np.outer(z,z)
  V+=(1-x[k]/12)*M;A-=(1/12-b*x[k])*M
 assert np.linalg.norm(V@q)<1e-10
 return A,V
for b in [1/144,1/48]:
 val=np.array([np.linalg.eigvalsh(kernels(np.array(x),b)[0]) for x in product(np.linspace(0,4,17),repeat=3)])
 print('b',b,'min',val.min().round(7),'negative, zero',np.sum(val< -1e-9),np.sum(abs(val)<1e-9))
def energy(x):return 2*asinh(sqrt(x)*.5)
print('direction, p, fractional errors: nearest, scalar, two transverse modes')
for ray in [[1,0,0],[1,1,0],[1,1,1],[1,2,3]]:
 for p in [.8,.4,.2,.1,.05]:
  x=4*np.sin(p*np.array(ray)/np.linalg.norm(ray)/2)**2
  A,V=kernels(x,1/48)
  y=eigh(V,A,eigvals_only=True)
  assert abs(y[0])<1e-10 and y[1]>0
  U=np.prod(1-x/6)
  errors=np.array([energy(t)/p-1 for t in [sum(x),6*(1-U)/U,*y[1:]]])
  print(''.join(map(str,ray)),p,*['%.10g'%v for v in errors])
