"""Nonnegative matrix proof, including an exact rational check."""
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from math import exp,asinh,sqrt,log
from scipy.optimize import brentq
phi=(1+sqrt(5))/2
def rate(k):return 2*asinh(3*k/(4*phi))/3
def arrays(n):
    x=(np.arange(2**n)[:,None]>>np.arange(n))&1
    f=(x+np.roll(x,1,axis=1)+np.roll(x,-1,axis=1)>=2).sum(axis=1)
    d=(x!=np.roll(x,1,axis=1)).sum(axis=1)
    assert f[0]==f[1]==0 and f[-1]==n and d[0]==d[-1]==0
    return x,f,d
def neighbors(n,clamp):
    x,f,d=arrays(n)
    a=np.arange(clamp,len(f),clamp+1)
    b=a[:,None]^(1<<np.arange(clamp,n))
    k=abs(f[a,None]-f[b])
    assert k.max()<=3
    assert not np.any((d[a,None]==0)&(k>0))
    i,j=np.nonzero(k)
    return d[a],i,b[i,j]//(1+clamp),k[i,j]
def certify(n,clamp):
    d,i,j,k=neighbors(n,clamp)
    w=1/np.sqrt(np.maximum(d,1))
    def matrix(t):
        return csr_matrix((w[i]*(t**k-t**(-k))*w[j],(i,j)),shape=(len(d),len(d)))
    def solve(t):
        return eigsh(matrix(t),k=1,which='LA',tol=1e-11,v0=np.ones(len(d)))
    t=brentq(lambda v:solve(v)[0][0]-1,1.01,1.7,xtol=1e-9)
    b=10000
    a=int(t*b)-2
    _,z=solve(a/b)
    y=np.maximum(abs(z[:,0])*w,1e-10)
    v=[int(round(1e13*r)) for r in y]
    assert min(v)>0 and (a>b)
    # exact integer check clearing a^3 b^3
    coeff=[(a**(2*l)-b**(2*l))*(a*b)**(3-l) for l in range(4)]
    lhs=[0]*len(d)
    for r,s,h in zip(i,j,k):
        lhs[r]+=coeff[h]*v[s]
    assert all(L<=int(D)*V*(a*b)**3 for L,D,V in zip(lhs,d,v))
    print('N %d fixed %d rows %d numerator %d bound %.10f'%(n,clamp,len(d),a,(b/a)**(2*n)))
    if n==12:
        with open('witness%d.txt'%clamp,'w') as f:
            print(a,b,file=f)
            for p in v: print(p,file=f)
if __name__=='__main__':
    print('phi %.10f rate %.10f'%(phi,rate(1)))
    for n in (6,8,10,12):
        print('N %d exposure %.10f alarm_free %.10f'%(n,n/(2*phi),exp(-n*rate(1))))
        for c in (0,1):certify(n,c)
