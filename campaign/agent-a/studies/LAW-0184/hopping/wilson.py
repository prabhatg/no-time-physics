import sys,subprocess
from math import pi
import numpy as np
cases=[(.1,h) for h in [0,.01,.05,.2,.8,1,1.2]]+[(.05,h) for h in [.8,1,1.2]]
def calc(n):
    k,w=np.polynomial.legendre.leggauss(n)
    data=str(n)+'\n'+''.join(f'{x} {r}\n' for x,r in zip(np.cos(pi*(k+1)/2),w/2))
    data+=''.join(f'{m} {h}\n' for m,h in cases)
    return np.fromstring(subprocess.check_output([sys.argv[1]],input=data.encode()),sep=' ').reshape(-1,4)
K=1/(np.cosh(8*np.arcsinh(.10652/2))-1)
print('K',format(K,'.9f'))
print('N m h A1 B1 dz dLong [c,v,v/c linear] K, then G=54.93')
old=None
for n in [20,32,48,64]:
    row=calc(n)
    for (m,h),(a,b,z,y) in zip(cases,row):
        if h==1:assert max(abs(a-b),abs(z),abs(y))<1e-11
        if h==0:assert b==0
        vals=[]
        for k in [K,54.93/(4*pi)]:
            C=(b-a)/(2*k)
            vals.extend([1+C,h*(1+z/k),h*(1+z/k-C)])
        print(n,m,h,*(f'{x:.9g}' for x in [a,b,z,y,*vals]))
        if h in [.8,1.2]:assert abs(vals[2]-1)>.01 and abs(vals[5]-1)>.01
    if old is not None:
        err=abs(row-old).max(0)
        print('max step',*('%.7g'%e for e in err))
        if n==64:assert max(err)<.001
    old=row
