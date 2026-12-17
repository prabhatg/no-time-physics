from shared import *
from numpy.polynomial.legendre import leggauss
from math import pi
# dx dt on unit diamond gives normalized 12 (v-u)^2 du dv
def mean(n,p,q):
    # opposite corners of the two radial null intervals
    x,a=leggauss(q)
    u=(x[:,None]+1)/2
    v=u+(1-u)*(x[None,:]+1)/2
    w=12*(v-u)**2*(1-u)*np.outer(a,a)/4
    return n*p*np.sum(w*(1-p*((u*v)**2+((1-u)*(1-v))**2))**(n-1))
def both(P):
    # Count elements in either open interval, batched for small samples
    t=P[:,0]
    X=P[:,1:]
    z=np.zeros(len(P),int)
    for i in range(0,len(P),128):
        w=slice(i,i+128)
        q=sum((x-x[w,None])**2 for x in X.T)
        z[w]=np.sum((t-t[w,None])**2>q,axis=1)
    return z
def fast(P):
    return count(P.ctypes.data,len(P))
if __name__=='__main__':
    import sys,ctypes
    count=ctypes.CDLL(sys.argv[1]).extrema
    count.argtypes=[ctypes.c_void_p,ctypes.c_int]
    count.restype=ctypes.c_int
    for n in [128,512,2048,8192,32768]:
        p=np.array([1.,.25,n**(-1/3)])
        data=[]
        for r in range(128):
            rng=np.random.default_rng([18888,n,r])
            u=rng.random(n)**.25
            t=np.where(rng.random(n)<.5,u,2-u)
            x=rng.normal(size=(n,3))
            x*= (u*rng.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
            P=np.ascontiguousarray(np.column_stack((t,x))[t.argsort()])
            k=fast(P)
            if n<=2048:
                a=both(P)
                row=p*((1-p[:,None])**a).sum(1)
                assert int(row[0])==k
                data.append(row)
            else:data.append([k])
        print('n',n,'p, integral, sample mean, SE, relative RMS, min RMS bound at expected mean')
        for b,y in zip(p,np.array(data).T):
            z=mean(n,b,160)
            assert abs(z-mean(n,b,240))<1e-7
            c=3*pi
            bound=np.sqrt(max(0,(19-2*c)*z+c*c-90))/c if b==1 else 0
            print(*(round(v,7) for v in [b,z,y.mean(),y.std(ddof=1)/np.sqrt(len(y)),np.mean((y/c-1)**2)**.5,bound]))
        if n<=2048:print('counts',*np.array(data)[:,0].astype(int))
        else:print('counts',*np.array(data)[:,0])
    print('limit',3*pi,'RMS floor',np.sqrt((3*pi-9)*(10-3*pi))/(3*pi))
