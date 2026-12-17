import numpy as np, ctypes as c
from numpy import pi
import sys
from functools import lru_cache
lib=c.CDLL(sys.argv[1])
ar=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
lib.response.argtypes=[c.c_int,ar,ar,c.c_double,c.c_double,c.c_int,ar,ar,c.c_int];lib.response.restype=None
A=np.array([[(-1)**((i&j).bit_count()) for i in range(8)] for j in range(8)])
def mask(n,m,p,h,mode=0):
    t,w=np.polynomial.legendre.leggauss(n)
    t=(t+1)/2
    w=1.5*w*t*t
    k=pi*t**3
    h=np.asarray(h,dtype=float)
    out=np.zeros((len(h),8,8))
    lib.response(n,k,w,m,p,len(h),h,out,mode)
    return A@(out+np.triu(out,1).transpose(0,2,1))@A
def gauge(p,e,b,eta=1):
    d=[]
    for i in range(8):
        a=np.sin((p+2*pi*(i&1))/4)**2
        z=np.sinh(e/4)**2
        d.append(16*b*(eta*a+(1+z if i&2 else -z)+int(bool(i&4))))
    return np.diag(d)
def schur(M):
    U=M[1:,1:]; d=M[1:,0]
    return M[0,0]-d@np.linalg.solve(U,d)
