"""Use the exact C* face orientation and the parent's log Pfaffian."""
import numpy as np
from pathlib import Path
import sys
from itertools import combinations
from scipy.special import logsumexp
def b(y):
    return 1+(np.cosh(8*np.arcsinh(np.sqrt(y)/2))-1)/4
def collect(path,k,x):
    root=Path(path)
    A=np.fromfile(root/f'{k}.bin').reshape(-1,8,4,4,4,4)
    weights=np.loadtxt(root/f'{k}.rows')[:,0]
    assert len(A)==len(weights)
    def step(Q,i):return np.roll(Q,-1,axis=-i-1)
    h=np.where(np.arange(4)<2,1.,-1.)[None,None,None,None,:]
    assert np.array_equal(step(h,0)+np.roll(h,1,axis=-1)-2*h,-2*h)
    C=[];G=[]
    for i,j in combinations(range(4),2):
        a=A[...,i];u=A[...,j]
        phi=a+step(u,i)*(1 if i!=0 else [1,1,1,-1])-step(a,j)-u
        C.append(np.cos(phi))
        G.append((h+step(h,i)+step(h,j)+step(step(h,i),j))/4)
    c=np.array(C);g=np.array(G)
    ref=np.loadtxt(root/f'{k}.obs')[-len(A):,2]
    assert abs(c.mean(axis=(0,2,3,4,5))-ref).max()<1e-9
    y=x*x;r=y+2
    v=b(y)-c
    D=r*(r*r-2)/(2*v)
    delta=1e-5
    def action(pattern):return np.log1p((b(y+delta*pattern)-b(y))/v).sum(axis=(0,2,3,4,5))
    for rec in np.stack([weights,D.mean(axis=(0,2,3,4,5)),
               *map(action,[1,(1+g)/2,(1-g)/2,g,-g])],1):
        print(k,*('%.12g'%z for z in rec))
def score(a,x):
    w=a[:,0]
    free=logsumexp(w)-logsumexp(w[:,None]-a[:,2:],axis=0)
    p=np.exp(w-logsumexp(w))
    y=x*x;r=y+2;D=p@a[:,1]
    full,left,right,plus,minus=free
    return np.r_[D,r*(r*r-2)/(2*(b(y)-1)*D),full,left,right,(left+right-full)/2,plus,minus,(plus+minus)/2]
def err(a,x,n):
    return np.std([score(np.delete(a,np.s_[i:i+n],0),x) for i in range(0,len(a),n)],axis=0)*np.sqrt(len(a)/n-1)
def fmt(v):return ' '.join('%.9g'%t for t in v)
if len(sys.argv)==1:
    data=np.loadtxt('compact.dat')
    print('key size minESS D Dflat/D full L R excess plus minus even')
for k in [10,11,20,21,30,40,50,60]:
    x=.10652 if k in [10,11,30,40] else .0668
    if len(sys.argv)>1:
        if (Path(sys.argv[1])/f'{k}.rows').exists():collect(sys.argv[1],k,x)
    else:
        a=data[data[:,0]==k,1:]
        if not len(a):continue
        w=a[:,0,None]-np.c_[np.zeros(len(a)),a[:,2:]]
        ess=np.exp(2*logsumexp(w,axis=0)-logsumexp(2*w,axis=0))
        z=score(a,x)
        assert z[-1]<0
        print(k,len(a),'%.6g'%min(ess),fmt(z))
        print('err',fmt(np.maximum(err(a,x,4),err(a,x,8))))
