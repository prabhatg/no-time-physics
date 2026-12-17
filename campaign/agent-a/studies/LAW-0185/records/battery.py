from score import prepare,ratio
def fmt(*a):return " ".join("%.10g"%v for v in a)
import numpy as np
from scipy.special import iv
from math import log
E,L,m=prepare(4,256,0)
K=L[m==2]
degree=np.bincount(K.ravel())
isolated=np.flatnonzero(degree[K].max(1)==1)
f=K[isolated[0]]
print('isolated count index',len(isolated),isolated[0],'selected links',*f)
print('endpoints',E[f].tolist())
assert len(set(f))==4
# Endpoints at one time and one site per branch port. Keep a compensating charge at source.
G=np.zeros((256,4),int)
G[E[f,1],np.arange(4)]=1;G[E[f,0],np.arange(4)]=-1
A=np.array([1,1,0,0]);B=1-A;C=A-B
assert not (G@C).any() and (G@A==G@B).all()
assert np.array_equal(np.flatnonzero(G@A),[E[f[0],0],E[f[1],1]])
Kmax=12
k=np.arange(-Kmax,Kmax+1)
v=iv(abs(k),.5);v=v/np.linalg.norm(v)
print('rotor sum n^2',fmt((v*v)@(4*k*k)),'D single',fmt(ratio(1,1.)-log(iv(0,1.))))
# Without a full tag, a finite reference already leaks path information.
p=.8
for q in [1,2]:
    a=(k[:,None]*C+q*A)
    b=(k[:,None]*C+q*B)
    da=np.sum(a*a,1)-4*k*k
    db=np.sum(b*b,1)-4*k*k
    assert max(abs(da))<=104 and max(abs(db))<=104
    assert np.all(a[:-q]==b[q:])
    for work in [da,db]:
        assert abs(v**2@work-2*q*q)<1e-11
    expected=np.sum(v[:-q]*v[q:])
    assert abs(expected-ratio(q,1.))<1e-11
    print('q',q,'ideal reference overlaps, visibility, mean work',fmt(expected,.8*expected,2*q*q))
    for N in [1,4,8,16,64,256,4096]:
        # Intersect final flux support and compute actual energy packet overlaps
        def ov(i,j):
            return max(0,min(i+N,j+N)-max(i,j))/N
        wc=0.;ws=0.
        for i in range(len(k)-q):
            j=i+q
            weight=v[i]*v[j]
            wc+=weight*ov(104-da[i],104-db[j])
            ws+=weight*np.prod([ov(104-u,104-w) for u,w in zip(a[i]**2-k[i]**2,b[j]**2-k[j]**2)])
        loss=abs(2*q*k[:-q]+q*q)
        assert abs(wc-(v[:-q]*v[q:])@np.maximum(1-4*loss/N,0))<1.e-12
        assert abs(ws-(v[:-q]*v[q:])@np.maximum(1-loss/N,0)**4)<1.e-12
        assert 0<=wc<=ws+1e-12 and ws<=expected+1e-12
        # Computational tag copied before reception. Balanced exit ports.
        vals=[]
        for tau in [1.,0.,1.]:
            bright=(1+2*np.sqrt(p*(1-p))*tau*wc)/2
            dim=1-bright
            assert abs(bright+dim-1)<1.e-12
            vals.append(bright)
        print('width',N,'carried,stationary,bright(untag,tag,restore)',fmt(wc,ws,*vals))
    if q==1:
        assert np.min(loss)==1
    if q==2:
        assert np.min(loss)==0
h=-p*log(p)-(1-p)*log(1-p)
print('classical tag reset nats',fmt(h),'Born power refined',fmt(p,p**2/(p**2+(1-p)**2),4*(p/4)**2/(4*(p/4)**2+(1-p)**2)))
