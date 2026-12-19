"""Finite thermal patches pinned to the LAW-0320 joint calibration."""
import sys
import numpy as np
from math import factorial
from functools import lru_cache
from itertools import permutations,product
from scipy.special import softmax,logsumexp,expit
from staggered import graph
def save(name,data):
    if '--write' in sys.argv: np.savetxt(name,data,fmt='%.13g')
    assert np.allclose(np.loadtxt(name),data,rtol=2e-8,atol=2e-10)
def weight(n):
    logs=[]
    for p in permutations(range(n)):
        # C^2 counts elements between comparable endpoints.
        u=np.arange(n);v=np.array(p)
        C=(u[:,None]<u)&(v[:,None]<v)
        for b in (4,16):
            assert np.array_equal(C,((u[:,None]-u)*b<0)&((v[:,None]-v)/b<0))
        nk=np.bincount((C.astype(int)@C)[C],minlength=3)
        logs.append(-.05*(n-2*nk[0]+4*nk[1]-2*nk[2]))
    return logsumexp(logs)+n*np.log(5)-2*np.log(factorial(n))
weights={n:weight(n) for n in range(3,8)}
counts=np.array(list(product(weights,repeat=3)))
prior=np.array([sum(weights[i] for i in n) for n in counts])
W=counts/5
ref=62
assert (counts[ref]==5).all()
@lru_cache(None)
def links(n):
    T,L,M=graph(n,0,0)
    i,j=T.nonzero();b=np.argmax(abs(L[i]-L[j]),1)
    assert np.all(abs(L[i]-L[j]).sum(1)==1)
    X=L-.25*(-1.)**np.arange(n-1)
    charge=np.diff(L,axis=1,prepend=0,append=0)
    assert np.all(charge.sum(1)==0)
    return X,charge,i,j,b,L
def chain(w,q=(0,0,0),split=1):
    n=1+3*split
    X,charge,i,j,b,L=links(n)
    rate=np.repeat(np.sqrt(w),split)
    a=rate/split
    v=(np.r_[0,a]+np.r_[a,0])/2
    lapse=np.r_[rate[0],(rate[1:]+rate[:-1])/2,rate[-1]]
    Q=np.repeat(q,split)
    diag=charge@(lapse*(-1.)**np.arange(n))+.5*(X+Q)**2@(rate*a)
    H=np.diag(diag)
    H[i,j]=-rate[b]/(2*np.sqrt(v[b]*v[b+1]))
    return H
def color(w,j,on=False):
    return np.array([[j*(j+1)/2*(sum(w)+int(on)*w[1]),.1],[.1,np.sqrt(w[0])+np.sqrt(w[2])]])
def eig(h):
    E,V=np.linalg.eigh(h)
    return E,V,softmax(-2*E),logsumexp(-2*E)
def switch(h0,h1):
    # indexed by target j, input i
    E,U,p,z0=eig(h0); F,V,r,z1=eig(h1)
    M=V.T@U
    T=M**2
    assert np.max(abs(T.sum(0)-1))<1e-11 and np.max(abs(T.sum(1)-1))<1e-11
    work=F[:,None]-E
    B=128-work
    assert B.min()>0 and np.max(abs(F[:,None]+B-(128+E)))<1e-10
    m=T*p
    assert abs(m.sum()-1)<1e-11
    expw=np.exp(-2*work)
    ratio=(m*expw).sum()
    assert abs(np.log(ratio)-(z1-z0))<1e-10
    assert np.max(abs((m*expw).sum(1)/ratio-r))<1e-10
    return np.array([np.log(ratio),(m*work).sum(),(m*(expw/ratio)**2).sum()-1,work.min(),work.max()])
def summary(w,middle=0,contact=0,jtoggle=0):
    h=chain(w,[0,middle,0])+contact*middle**2*w[1]*np.eye(6)
    e,U,p,z=eig(h)
    odd=(U**2@p)@(links(4)[-1][:,1]%2)
    vals=[e]
    stats=[];strings=[]
    for j in (.5,1):
        y,V,g,r=eig(color(w,j,j==jtoggle))
        vals.append(y);strings.append(V[0]**2@g)
    total=np.array([sum(x) for x in product(*vals)])
    prob=softmax(-2*total)
    return total,np.r_[logsumexp(-2*total),total[0]/sum(np.sqrt(w)),prob@(total-total[0]),
        -prob@np.log(prob),e[1]-e[0],(e[2]-e[0])/(e[1]-e[0]),odd,*strings]
def collect(middle=0,contact=0,jtoggle=0):
    E,S=zip(*(summary(w,middle,contact,jtoggle) for w in W))
    return np.array(E),np.array(S)
E0,S0=collect()
P0=softmax(prior+2*S0[:,0])
old=np.loadtxt('joint.dat')
assert np.max(abs(P0-old[:,19]))<1e-10 and np.max(abs(S0[:,4]-old[:,8]))<1e-9
def describe(x,p=P0):
    u=p@x
    return np.array([u,np.sqrt(p@(x-u)**2)])
def fmt(x):return ' '.join('%.10g'%v for v in x)
