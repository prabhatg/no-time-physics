"""Explicit matrix words and full covariant resolvent. No independent reorientation of subloops."""
from color import *
rng=np.random.default_rng(3146662)
I=np.eye(3,dtype=complex)
def dag(A):return A.conj().swapaxes(-1,-2)
def frame(shape):
    z=rng.normal(size=(*shape,3,3,2))
    g,r=np.linalg.qr(z[...,0]+1j*z[...,1])
    g*=np.sign(r.diagonal(axis1=-2,axis2=-1).real)[...,None,:]
    g[...,0]*=np.linalg.det(g).conj()[...,None]
    return g
def phase(q,t):
    a=t*2*np.pi/3
    return (q*np.exp(1j*np.stack((a,a,-2*a),axis=-1))[...,None,:])@dag(q)
def check(A,B):
    assert np.max(abs(A-B))<1e-8
def chars(g):
    u=np.trace(g,axis1=-2,axis2=-1)
    return np.array([u.real/3,(abs(u)**2-1)/8,(u*u-u.conj()).real/6])
N=20000
for mode in ['random','diagonal']:
    g=I
    for j in range(4):
        if mode=='random':q=frame((N,))
        else:q=I[rng.random((N,3)).argsort(1)]
        g=g@phase(q,.5*rng.choice([-1,1],N))
    check(g@dag(g),I)
    for tag,z,p in zip([3,8,6],chars(g),weights(2,1)[:,1]**4):
        log(mode,tag,z.mean(),z.std(ddof=1)/np.sqrt(N),p)
        if mode=='random':assert abs(z.mean()-p)<6*z.std(ddof=1)/np.sqrt(N)+1e-8
    if mode=='diagonal':assert chars(g)[1].mean()>.25
for j in range(64):
    n=12;K=4
    r=np.r_[-1,rng.permutation(n),n]
    g=frame((n+2,));q=frame((n+2,))
    z=rng.choice([-1,0,1],n+2,p=[.25,.5,.25])
    def hor(i,k,v):
        a=I
        for m in range(max(1,i),min(k,n+1)):
            a=a@phase(q[m],np.array(z[m]*np.clip(v-r[m],0,K)/K))
        return a
    # Check every split along each horizontal, inverse and gauge transformation of each relation.
    L=np.zeros((n+2,n+2,3,3),complex)
    for i in range(n+1):
        for k in range(i+1,n+2):
            if r[i]<r[k]:
                L[i,k]=hor(i,k,r[i])
                h=(i+k)//2
                check(L[i,k],hor(i,h,r[i])@hor(h,k,r[i]))
                check(L[i,k]@dag(L[i,k]),I)
    def solve(U):
        C=U.transpose(0,2,1,3).reshape(3*(n+2),-1)
        A=np.linalg.solve(np.eye(len(C))+.125*C,C)
        check(A[3:,:3],0)
        return A[:3,-3:]
    a=solve(L);b=solve(g[:,None]@L@dag(g)[None,:])
    check(b,g[0]@a@dag(g[-1]))
    # One arbitrary horizontal slice subdivides the vertical range of a common loop.
    h0,h1,h2=[hor(0,n+1,v) for v in [-1,n//2,n]]
    check(h0@dag(h2),(h0@dag(h1))@(h1@dag(h2)))
    check(h0@dag(h2),dag(h2@dag(h0)))
    # A middle strip need not equal a naive list of increments without prefix transport.
    bad=I
    for m in range(1,n+1):
        step=np.clip(n-r[m],0,K)-np.clip(n//2-r[m],0,K)
        bad=bad@phase(q[m],np.array(z[m]*step/K))
    d=abs(chars(h2@dag(h1))-chars(bad)).max()
    log('host',j,chars(a)[0],d)
# Rank spectator changes K=2 fractional flux. At K=1 a second realizer can change enclosure.
for K in [1,2,4,8,16,32,64,128]:
    t=weights(K,.1)[:,1]
    log('K elementary log ratios',K,*t,*list(np.log(t[1:])/np.log(t[0])))
# At fixed strip count adding remote u spectators in its v window can move the last mark outside its partial core.
for k in [1,4,16]:
    t=weights(k,.1)[0]
    log('spectator',k,t[1],t[-1])
