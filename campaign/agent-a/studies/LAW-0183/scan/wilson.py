"""Physical time correlators at common momenta on a grounded slab."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg.lapack import zgetrf,zgetri
from functools import lru_cache
from pathlib import Path
import sys
I=np.eye(2)
X=np.array([[0.,1],[1.,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1])
gamma=[np.kron(X,M) for M in (X,Y,Z)]+[np.kron(Z,I)]
