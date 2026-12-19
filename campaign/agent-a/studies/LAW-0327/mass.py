import ctypes as ct
import numpy as np
from scipy.sparse.linalg import eigsh,LinearOperator
from math import pi
import subprocess,tempfile
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['g++','-O3','-std=c++20','-fopenmp','-fPIC','-shared','hops.cpp','-o',t+'/hops.so'],check=True)
    c=ct.CDLL(t+'/hops.so')
    n=26;d=c.build(n)
    assert d==10400600
    c.act.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
    c.act.restype=None
    def mv(x):
        x=np.ascontiguousarray(x,dtype=np.float64)
        y=np.empty_like(x)
        c.act(d,x.ctypes.data,y.ctypes.data)
        return y
    H=LinearOperator((d,d),matvec=mv,dtype=np.float64)
    E,W=eigsh(H,k=2,which='SA',ncv=24,tol=1e-10,v0=np.random.default_rng(32726).normal(size=d))
    for i in [0,1]:assert np.linalg.norm(mv(W[:,i])-E[i]*W[:,i])<1e-6
    val=(E[1]-E[0])**2-(2*np.sin(pi/(2*(n+1)))*n/np.sqrt(2))**2
    a=np.array([.315926998,.316364831,.31669300652338084,val])
    p=np.polyfit(1/np.arange(20,27,2),a,1)[1]
    print('mass input',*a)
    print('direct, extrapolated error',val*pi-1,p,p*pi-1)
