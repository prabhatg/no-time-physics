"""All rank permutations through nine. python -B sjorders.py >sjorders.log"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
from itertools import permutations,islice
from math import factorial,sqrt,exp
import numpy as np

names=('bare','cover','damped','SJ')
errors=np.zeros(5)
def batch(p):
    n=p.shape[1];E=np.eye(n)
    mask=np.tril(p[:,:,None]>p[:,None,:],-1)
    H=mask.astype(np.int16)
    k=H@H
    r=np.ldexp(1.0-2*k+k*(k-1)/2,-k)*mask
    D=E-(8/9)*r
    A=2*n-2*r.sum((1,2))
    # Classify by incomparability equivalence and maximal chain.
    inc=1-H-H.transpose(0,2,1)
    weak=np.all((inc@inc)*(1-inc)==0,axis=(1,2))
    height=np.ones(p.shape,int)
    for i in range(1,n):
        height[:,i]=1+(H[:,i,:i]*height[:,:i]).max(1)
    height=height.max(1)
    pairs=H.sum((1,2))
    layer=weak&(height<=3)
    rand=(~layer)&(height>=3)&(6*pairs>=n*(n-1))&(3*pairs<=n*(n-1))
    tags=np.where(layer,0,np.where(rand,1,2))
    # A component contributes one root pin at its least index.
    link=mask&(k==0)
    link=link|link.transpose(0,2,1)
    reach=link.copy()
    for j in range(n):
        reach|=reach[:,:,j,None]&reach[:,None,j,:]
    roots=~np.tril(reach,-1).any(2)
    L=(link.sum(2)+roots)[:,:,None]*E-link
    raw=np.linalg.det(L)
    T=np.rint(raw)
    assert np.all(T>=1)
    M=-9/32*(D+D.transpose(0,2,1))
    damp=(-9/16+.5j)**n/np.linalg.det(M+.5j*E)
    G=np.linalg.inv(D)
    X=G-G.transpose(0,2,1)
    eig,Q=np.linalg.eigh(1j*X)
    Y=((Q*np.abs(eig)[:,None,:])@Q.conj().transpose(0,2,1)).real
    W=(1j*X+Y)/2
    F=(G+G.transpose(0,2,1)+1j*Y)/2
    sj=np.linalg.det(F)
    # Independent numerical realization using the finite triangular inverse series and SVD.
    J=E-D
    B=np.broadcast_to(E,D.shape)
    for i in range(n-1):B=E+J@B
    U,s,V=np.linalg.svd(B-B.transpose(0,2,1))
    Y2=(U*s[:,None,:])@U.transpose(0,2,1)
    alt=np.linalg.det((B+B.transpose(0,2,1)+1j*Y2)/2)
    e=[abs(raw-T).max(),abs(D@B-E).max(),abs(sj-alt).max(),max(0,-np.linalg.eigvalsh(W).min()),abs(Y-Y2).max()]
    np.maximum(errors,e,out=errors)
    assert np.all(np.abs(sj)>=1-1e-9)
    amp=np.stack([np.ones_like(T),1/T,damp,sj],axis=1)*np.exp(1j*A[:,None])
    assert np.isfinite(amp).all() and np.all(abs(amp)>0)
    return tags,amp

def enumerate_size(n):
    errors[:]=0
    count=np.zeros(3,int)
    v=np.zeros((3,4),complex);d=np.zeros((3,4))
    lo=np.full(4,np.inf);hi=np.zeros(4)
    it=permutations(range(n))
    while True:
        block=list(islice(it,2048))
        if not block:break
        tags,amp=batch(np.array(block))
        for c in range(3):
            arr=amp[tags==c]
            count[c]+=len(arr)
            v[c]+=arr.sum(axis=0)
            d[c]+=(abs(arr)**2).sum(axis=0)
        lo=np.minimum(lo,abs(amp).min(0));hi=np.maximum(hi,abs(amp).max(0))
    assert count.sum()==factorial(n)
    assert count[0]==1+(n-1)+(n-1)*(n-2)//2
    assert max(errors[:3])<1e-8 and errors[3]<1e-9 and errors[4]<1e-8
    print('n counts L R O',n,*count,'errors below thresholds',max(errors)<1e-8)
    print('magnitudes min',row(lo),'max',row(hi))
    return v.T/sqrt(factorial(n)),d.T/factorial(n)

def row(x):return ' '.join('%.9g'%q for q in np.ravel(x))
def coarse(v,d,r):
    H=(1-r)*np.diag(d)+r*np.outer(v,v.conj())
    s=H.sum()
    assert s.real>1e-13 and abs(s.imag)<1e-9*max(1,s.real)
    H/=s.real
    assert abs(H.sum()-1)<1e-9
    assert np.linalg.eigvalsh(H).min()>-1e-9*max(1,np.trace(H).real)
    if r==0:assert abs(H-np.diag(d/d.sum())).max()<1e-10
    return H,s.real
def feature(h):
    # Diagonals then upper triangle as 2Re, 2Im in lexicographic order
    tri=h[np.triu_indices(len(h),1)]
    return [*np.diag(h).real,*np.stack([2*tri.real,2*tri.imag],axis=1).ravel()]

weights={}
criterion={name:[] for name in names}
with open('sjorders.dat','w') as file:
    print('models',*names)
    print('coherent columns n model Rgain R/L L R O 2ReLR 2ReLO 2ReRO')
    for n in range(1,10):
        v,d=enumerate_size(n)
        weights[n]=(v.sum(axis=1),d.sum(axis=1))
        for j,name in enumerate(names):
            print('S',n,name,row(v[j].real),row(v[j].imag),row(d[j]),file=file)
            for r in [0,.5,1]:
                h,s=coarse(v[j],d[j],r)
                print('D',n,name,r,row([s,*feature(h)]),file=file)
            ratio=(abs(v[j,1])**2/d[j,1] if d[j,1] else 0,abs(v[j,1]/v[j,0])**2)
            if j==0:base=ratio
            if n>=7:criterion[name].append(all(x>y for x,y in zip(ratio,base)))
            print('coh',n,name,row([*ratio,*feature(h)[:3],*feature(h)[3::2]]))
    print('joint tests',criterion)
    print('vol columns model lambda tagOverlap 6/5 diag5 diag6 2Re 2Im')
    for j,name in enumerate(names):
        for lam in (0,1):
            v=np.array([weights[n][0][j]*exp(-lam*n/2)/sqrt(2) for n in (5,6)])
            d=np.array([weights[n][1][j]*exp(-lam*n)/2 for n in (5,6)])
            for r in [0,.5,1]:
                h,s=coarse(v,d,r)
                x=h[1,1].real/h[0,0].real
                if lam==0 and r==0:x0=x
                if lam==1 and r==0:assert abs(x*exp(1)/x0-1)<1e-10
                print('vol',name,lam,r,row([x,*feature(h)]))
                print('V',name,lam,r,row([s,x,*feature(h)]),file=file)
