# No floating matrix used in acceptance. Factor is an untrusted candidate.
from flint import fmpz_mat
from math import isqrt
import numpy as np
def certify(C,mat,scale):
    n=len(C)
    assert mat.shape==(n,n) and mat.dtype==np.int64 and type(scale)==int and scale>0
    Q=fmpz_mat(mat.tolist())
    Y=Q*Q.transpose()
    A=fmpz_mat((C.astype(int)-C.T.astype(int)).tolist())
    B=A*A.transpose()
    # Relative to unit link amplitude. Row-sum upper bound by symmetry.
    residual=Y*Y-B*(scale**4)
    bound=max(sum(abs(x) for x in row) for row in residual.tolist())
    radius=isqrt(int(bound))+1
    assert radius**2>bound and radius*10000<scale**2,(radius/scale**2)
    # Every entry of sqrt(B) differs from Y/scale^2 by <=radius/scale^2.
    return Y,radius
