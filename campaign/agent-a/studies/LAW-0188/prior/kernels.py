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
