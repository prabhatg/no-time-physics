import numpy as np,ctypes as c,sys
from numpy.random import Generator,PCG64
lib=c.CDLL(sys.argv[1])
lib.links.argtypes=[c.c_int,c.c_void_p]
lib.links.restype=c.c_int
def sample(lam,rng,check=False):
    m=int(rng.poisson(lam))
    r=rng.random(m)**.25*.5
    t=np.where(rng.integers(2,size=m),r,1-r)
    rho=r*np.cbrt(rng.random(m))
    z=2*rng.random(m)-1
    u=np.sqrt(1-z*z)
    a=2*np.pi*rng.random(m)
    points=np.column_stack((t,rho*u*np.cos(a),rho*u*np.sin(a),rho*z))
    assert points.flags.c_contiguous
    w=lib.links(m,points.ctypes.data)
    if check:
        def direct(p):
            d=p[:,None,:]-p[None,:,:]
            order=(d[:,:,0]>0)&(d[:,:,0]**2>(d[:,:,1:]**2).sum(axis=2))
            return order
        q=points.copy()
        q[:,0]=(5*points[:,0]+3*points[:,1])/4
        q[:,1]=(3*points[:,0]+5*points[:,1])/4
        P=direct(points)
        assert np.array_equal(P,direct(q))
        assert w==(P.sum(axis=1)==0).sum()
    return m,w
print('class,rep,N,M,pre')
rng=Generator(PCG64(21571))
for lam,n in [(256,4096),(4096,2048),(65536,256)]:
    herald=rng.random(n)<.8
    for j in range(n):
        m,w=sample(lam,rng,j==0 and lam==256)
        print(lam,j,m,w,int(herald[j]),sep=',')
rng=Generator(PCG64(21572))
for k,v in zip(('reference','clock','A','B','AB','BA'),(1,.25,1,1.2**4,.95**2,.51**2)):
    for j in range(128):
        print(k,j,*sample(4096*v,rng),1,sep=',')
