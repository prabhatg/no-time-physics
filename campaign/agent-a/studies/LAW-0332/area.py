import tempfile,ctypes as ct,subprocess
from modular import *
def space(d,n,rng,lib):
    u=rng.random(n)**(1/d)
    t=(1-u)*rng.choice([-1,1],n)
    r=u*rng.random(n)**(1/(d-1))
    x=rng.normal(size=(n,d-1));x*= (r/np.linalg.norm(x,axis=1))[:,None]
    i=t.argsort();t=t[i];x=x[i];r=r[i]
    C=np.tril(((x[:,None]-x)**2).sum(2)<(t[:,None]-t)**2,-1).astype('uint8')
    if d==3:
        L=np.zeros_like(C,dtype=np.int16)
        lib.lengths(n,C.ctypes.data,L.ctypes.data)
        G=C.astype(float)/L.clip(1)
    else:
        G=C*((C.astype(float)@C.astype(float))==0)
    D=G.astype(float)-G.T.astype(float)
    s,U=modes(D,n)
    rho=n/(2*pi/3 if d==3 else 2*pi/3)
    # d=4 unit diamond volume = 2π/3, equal here to the d=3 volume.
    for z in (.6,1.):
        for R in (.5,.65,.8):
            mask=(abs(t)+r<R)
            ent,P,F,b,res=restrict(D,s,U,mask,(z,(d-1)/d),True)
            A=(2*pi if d==3 else 4*pi)*(R*rho**(1/d))**(d-2)
            yield [z,R,mask.sum(),A,ent,len(b)]
with tempfile.TemporaryDirectory() as tmp:
    path=tmp+'/lib.so'
    subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC','longest.cpp','-o',path],check=True)
    lib=ct.CDLL(path)
    lib.lengths.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
    lib.lengths.restype=None
    rng=np.random.default_rng(33222);rows=[]
    for d in (3,4):
        for n in (480,960):
            for j in range(8):
                rows.extend([[d,n,j]+row for row in space(d,n,rng,lib)])
            print('completed',d,n,flush=True)
    np.savetxt('areas.dat',rows,fmt='%.14g')
