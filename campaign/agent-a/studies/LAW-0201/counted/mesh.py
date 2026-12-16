import numpy as np
from math import lcm,isqrt
from fractions import Fraction as F
def overlap(m,n,offset):
    # shift the larger side's origin by half a cell if specified
    d=2*lcm(m,n)
    def at(k):
        return ((np.arange(d)+offset*(d//(2*k))*(k>min(m,n)))%d)*k//d
    out=np.zeros((m,n),dtype=np.int64)
    np.add.at(out,(at(m),at(n)),1)
    assert np.all(out.sum(1)==d//m) and np.all(out.sum(0)==d//n)
    return out,d

def mesh(m,z,r,mode,shift):
    s=np.where(np.arange(z)%(z//r)<z//r//2,1,-1)
    dims=[(m+int(t>0),m+int(t>0 if mode else t<0)) for t in s]
    sizes=[a*b for a,b in dims];n=sum(sizes)
    l=np.zeros((n,n),dtype=np.int64)
    D=(2*m*(m+1))**2
    k=0
    for i,(a,b) in enumerate(dims):
        j=(i+1)%z;c,d=dims[j]
        X=np.arange(k,k+a*b).reshape(a,b)
        for axis in [0,1]:
            l[X,np.roll(X,1,axis)]+=D
        k+=a*b
        weight=isqrt(a*b*c*d)
        assert weight**2==a*b*c*d
        x,h=overlap(a,c,shift);y,g=overlap(b,d,shift)
        assert D%(g*h)==0
        J=np.kron(x,y)*(D//(g*h))*weight
        assert J.sum()==weight*D
        l[k-a*b:k,k%n:k%n+c*d]+=J
    l=l+l.T
    l=np.diag(l.sum(1))-l
    assert np.all(l.sum(0)==0) and np.all(l-np.diag(l.diagonal())<=0)
    return l,D,np.repeat(s,sizes)
def cases():
    for m in [3,4,5]:
        for z in ([8,12,24] if m==3 else [8,12]):
            for shift in [0,1]:
                for mode in [0,1]:
                    for r in [1,2]:
                        l,d,s=mesh(m,z,r,mode,shift)
                        for t in [1,2,4]:
                            yield (m,z,shift,mode,r,t), t*t*l+d*np.eye(len(s),dtype=np.int64),d,s
if __name__=='__main__':
    for key,k,d,s in cases():
        v,u=np.linalg.eigh(k/d)
        x=np.sqrt(v)
        b=(s*(u*u@x)).sum()-(k@s/d-s)@(u*u@(1/x))/4
        print(*key,x.sum(),b)
