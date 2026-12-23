"""Boolean slots. Cell array indices x,y,z,pair,sign."""
import numpy as np
rng=np.random.default_rng(448)
def collide(u,sign=1):
    a=u.reshape(-1,4,2).copy()
    # Cycle whole pairs on the indices without singletons, preserving each singleton.
    for mask in range(16):
        movable=[i for i in range(4) if mask>>i&1]
        if len(movable)<2:
            continue
        rows=np.where(((a[:,:,0]==a[:,:,1]) @ (1<<np.arange(4)))==mask)[0]
        a[np.ix_(rows,movable)]=a[np.ix_(rows,np.roll(movable,sign))]
    return a.reshape(u.shape)
def stream(a):
    u=a.copy()
    for i in range(3):
        for s in range(2):
            u[...,i,s]=np.roll(a[...,i,s],1-2*s,axis=i)
    return u
def rho(a):
    return a.sum(axis=(-1,-2))
def flux(a):
    return np.stack([a[...,i,0]-np.roll(a[...,i,1],-1,axis=i) for i in range(3)])
def check(u,a,v):
    j=flux(a)
    p=np.stack([np.roll(u[...,i,0],-1,axis=i)-u[...,i,1] for i in range(3)])
    e=rho(v)-rho(u)+sum(j[i]-np.roll(j[i],1,axis=i) for i in range(3))
    s=u[...,:3,0]+a[...,:3,1]
    m=np.stack([j[i]-p[i]-s[...,i]+np.roll(s[...,i],-1,axis=i) for i in range(3)])
    return int(abs(e).sum()),int(abs(m).sum())
allbits=(np.arange(256)[:,None]>>np.arange(8)&1).reshape(256,4,2)
after=collide(allbits)
assert np.array_equal(collide(after,-1),allbits)
assert np.array_equal(rho(after),rho(allbits))
assert np.array_equal(np.diff(after,axis=-1),np.diff(allbits,axis=-1))
print('256 reversible vertices, nonidentity',np.any(after!=allbits,axis=(1,2)).sum())
u=rng.integers(2,size=(10,10,10,4,2))
for n in range(64):
    a=collide(u)
    v=stream(a)
    assert check(u,a,v)==(0,0)
    u=v
print('64000 vertices, absolute local residuals 0 0')
a=collide(u)
a[0,0,0,0,0]^=1
bad=check(u,a,stream(a))
print('broken energy momentum',*bad)
assert bad==(1,1)

# Exact centered moments multiplied by E², no boundary crossing.
def compact(moving):
    u=np.zeros((23,23,23,4,2),int)
    u[11,11,11,3,:]=1
    if moving:
        u[11,11,11,:2,0]=1
    xyz=np.indices(u.shape[:3])-11
    E=rho(u).sum()
    W=[]
    R=[]
    for n in range(11):
        a=collide(u)
        v=stream(a)
        assert check(u,a,v)==(0,0)
        P=(a[...,:3,0]-a[...,:3,1]).sum(axis=(0,1,2))
        assert np.array_equal((rho(u)*xyz).sum(axis=(1,2,3)),n*P)
        W.append(E*(rho(u)*xyz**2).sum()-n*n*(P@P))
        R.append((u+a)[...,:3,:].sum())
        u=v
    d=np.diff(W,n=2)
    assert np.array_equal(d,E*np.array(R[1:-1])-2*(P@P))
    assert np.min(d)>=2*(E*abs(P).sum()-P@P)
    print('E',E,'P',*P,'E² W',*W)
compact(False)
compact(True)

# Box pair. Distinct z lines, zero net momentum, nonzero standing cosine.
u=np.zeros((4,4,4,4,2),int)
u[0,0,0,0,0]=u[0,0,1,0,1]=1
for n in range(66):
    a=collide(u)
    s=u[...,0,0]+a[...,0,1]
    assert abs(np.fft.fftn(s)[1,1,0]-2*[1,0,-1,0][n%4])<1e-12
    u=stream(a)
print('two separated rays produce exact real diagonal harmonic through 65')
