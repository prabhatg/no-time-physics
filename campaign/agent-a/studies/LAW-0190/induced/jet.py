from ctypes import CDLL,c_int
import numpy as np,sys
from optical import get
Q=CDLL(sys.argv[1]).sumq
Q.restype=None
Q.argtypes=[c_int]+[np.ctypeslib.ndpointer(dtype=np.float64)]*3
for n in [20,32,44,60,80]:
    z,w=np.polynomial.legendre.leggauss(n)
    z=(z+1)/2
    y=np.zeros(4)
    Q(n,np.pi*z*z,w*z,y)
    print(n,'raw quartic',' '.join('%.10f'%k for k in y),flush=True)
    if n==80:assert max(abs(y-prev))<2e-6
    prev=y
for m,Y in zip((.1,.05,.025,.0125),y):
    M,L,D=get(32,m)
    for b in (0,2,4):
        U=M[1:,1:]+np.diag([16*b*j.bit_count() for j in range(1,8)])
        S=D[1:]@np.linalg.solve(U,D[1:])
        c=(Y-b/24-S)/(L[0]+b)
        print('m',m,'β',b,'raw %.9f correction %.9f E²_p4 %.9f'%(Y,S,c),flush=True)
