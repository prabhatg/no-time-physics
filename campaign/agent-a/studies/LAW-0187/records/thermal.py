from itertools import product,permutations
import numpy as np
from scipy.linalg import cholesky

def spatial(shape,coords,X,U,plus,G):
    assert tuple(shape[:3])==(3,3,3)
    n=len(X)
    e=np.eye(4,dtype=int)
    move=lambda x:np.ravel_multi_index(tuple(x),tuple(shape),mode='wrap')
    step=move(coords+e[3,:,None])
    d=G.diagonal().real
    base=np.arange(n)
    C=G[step,base]
    D=(1+d/2)*(1+d[step]/2)-abs(C)**2/4
    a=np.e*C/(D*D)
    b=np.e*d/(1+d)**2
    steps=[]
    for j in range(3):
        pos=U[j,X]*U[j,plus[j,X]]
        nxt=move(coords+e[j,:,None])
        prev=move(coords-e[j,:,None])
        steps.extend([(nxt,pos),(prev,pos[prev].conj())])
    by=[[] for _ in range(4)]
    for v in product(range(-1,2),repeat=3):
        axes=[2*j+(x==-1) for j,x in enumerate(v) if x]
        for path in permutations(axes):
            last=base; line=np.ones(n,complex)
            for j in path:
                nxt,z=steps[j]
                line*=z[last];last=nxt[last]
            assert (move(coords+np.array((*v,0))[:,None])==last).all()
            p0=np.mean(b*b[last])
            p1=np.mean(a*a[last].conj()*line*line[step].conj()).real
            by[len(path)].append([p0,p1])
    assert [len(v) for v in by]==[1,6,24,48]
    return np.array([np.mean(a,axis=0) for a in by]).ravel()

def twist(shape,coords,H,G,check):
    # log det H, opposite twists +/- theta/2 for the two flavors
    left=coords[3]==shape[3]-1;right=coords[3]==0
    cut=left|right
    sl=left[cut]
    M=H[cut][:,cut];V=G[cut][:,cut]
    J=M*(sl[:,None]&(~sl[None,:]))
    D=1j*(J-J.T.conj())
    B=V@D
    v=(np.trace(-V@(J+J.T.conj()))-np.einsum('ij,ji->',B,B)).real/2
    if check:
        seam=np.zeros_like(H)
        seam[np.ix_(cut,cut)]=J
        def f(t):
            Z=seam*np.expm1(1j*t)
            return 2*np.log(cholesky(H+Z+Z.T.conj()).diagonal().real).sum()
        def dd(t):return (f(t)+f(-t)-2*f(0))/(2*t*t)
        assert abs((4*dd(.005)-dd(.01))/3-v)<1e-6*(1+abs(v))
    return [v,*holonomy(V,J)]

def holonomy(V,J):
    points=128
    a=np.expm1(2j*np.pi*np.arange(points)/points)[:,None,None]
    z=np.eye(len(V))+a*(V@J)+a.conjugate()*(V@J.T.conj())
    d=1/np.linalg.det(z)
    assert np.max(abs(d.imag))<1e-8*np.max(abs(d))
    out=[]
    for k in (32,64,128):
        f=np.fft.fft(d.real[::points//k])/k
        q=np.fft.fftfreq(k)*k
        v=abs(f)**2
        out.extend([v.sum(),(v*q*q).sum(),v[1:].sum()])
    return out
