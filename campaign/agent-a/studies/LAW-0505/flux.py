"""Fixed-modulus determinant checks. No sampling of a finite-flavor path integral."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from math import pi,sqrt,cos,log
from itertools import product
t=.5
rng=np.random.default_rng(505)
def gain(mu,L):
    r=(t/mu)**2
    f=max(0.,1-sum((2*j+1)*r**j for j in range(1,L//2)))
    return t**4*f*f/((1+r)**2*(mu+2*t+t*t/mu)**4)
def coeff(m,L):
    a=np.sin((2*np.arange(L)+1)*pi/L)**2
    return np.mean([gain(sqrt(m*m+x+y),L) for x,y in product(a,repeat=2)])/12
def matrix(U,m):
    L=U.shape[0]; d=U.ndim-1; V=L**d
    A=np.eye(V,dtype=complex)*m
    i=np.arange(V)
    a=np.array(np.unravel_index(i,(L,)*d))
    for j in range(d):
        h=np.roll(i.reshape((L,)*d),-1,axis=j).ravel()
        amp=t*(-1.)**(a[:j].sum(0)+(a[j]==L-1))*U[...,j].ravel()
        A[i,h]=amp;A[h,i]=-np.conj(amp)
    return A
def logdet(A):
    s,l=np.linalg.slogdet(A)
    assert abs(s-1)<1e-8
    return l
def defect(U):
    h=0.
    for j in range(U.ndim-1):
        for k in range(j):
            q=U[...,j]*np.roll(U[...,k],-1,j)-U[...,k]*np.roll(U[...,j],-1,k)
            h+=float(np.sum(abs(q)**2))
    return h
print('L    m=0 lower coefficient   m=.3 lower coefficient per squared plaquette defect')
for L in (4,6,8,10,12,16,32,64):
    print(L,'%.7g %.7g'%(coeff(0,L),coeff(.3,L)))
L=4
u=np.ones((L,L,L,L,4),complex)
print('L=4 log det per flavor. m, AP, one link pi loss, random loss, conservative lower bound for random')
for m in [0.,.01,.3,2.]:
    A=matrix(u,m); ref=logdet(A); g=np.linalg.inv(A)[0,0].real
    b=(1-m*g)/(8*t)
    assert abs(ref-L**4/2*log(m*m+2))<1e-9
    for phi in [pi/6,pi/2,pi]:
        v=u.copy();v[0,0,0,0,0]=np.exp(1j*phi)
        r=1-2*t*(b-t*(g*g+b*b))*(1-cos(phi))
        loss=ref-logdet(matrix(v,m))
        assert abs(loss+log(r))<1e-9
        assert loss>=coeff(m,L)*defect(v)
    v=np.exp(2j*pi*rng.random(u.shape)); w=ref-logdet(matrix(v,m))
    print('%.2f %.8f %.8f %.8f %.8g'%(m,ref,loss,w,coeff(m,L)*defect(v)))
    for n in range(12):
        v=np.exp(1j*rng.normal(size=u.shape)*(.1+n/3))
        assert ref-logdet(matrix(v,m))>=coeff(m,L)*defect(v)
    # Full transverse decomposition, arbitrary planar profile.
    v=u.copy();v[...,:2]=np.exp(1j*rng.normal(size=(L,L,1,1,2)))
    a=np.sin((2*np.arange(L)+1)*pi/L)**2
    ll=sum(logdet(matrix(v[:,:,0,0,:2],sqrt(m*m+x+y))) for x,y in product(a,repeat=2))
    assert abs(ll-logdet(matrix(v,m)))<1e-8
    # Periodic rather than AP spin structure on one axis: allowed flat competitor.
    v=u.copy();v[-1,...,0]=-1
    assert logdet(matrix(v,m))<ref
print('48 random challenges, 12 link kicks, four planar decompositions and four flat twist competitors passed')
count=0
for L in [4,6,8,12]:
    for mu in [1.01,1.21,1.4,2.]:
        for trial in range(6):
            U=np.exp(1j*rng.normal(size=(L,L,2)))
            q=U[...,0]*np.roll(U[...,1],-1,0)-U[...,1]*np.roll(U[...,0],-1,1)
            h=np.max((abs(q)**2).sum(1))
            U=np.roll(U,-1-int(np.argmax((abs(q)**2).sum(1))),axis=0)
            D=matrix(U,mu)
            a=np.arange(L*L).reshape(L,L)[:L//2].ravel()
            b=np.arange(L*L).reshape(L,L)[L//2:][::-1].ravel()
            A=D[np.ix_(a,a)]; B=D[np.ix_(b,b)]; X=D[np.ix_(a,b)]
            phase=np.diag(X).copy()
            phase[abs(phase)<1e-10]=1
            phase/=abs(phase)
            B=phase[:,None]*B*phase.conj()[None,:]
            X=X*phase.conj()[None,:]
            assert np.max(abs(X-abs(X)))<1e-12
            left=np.block([[A,X],[-X,A.conj().T]])
            right=np.block([[B.conj().T,X],[-X,B]])
            delta=.5*(logdet(left)+logdet(right))-logdet(D)
            assert delta+1e-10>=gain(mu,L)*h
            count+=1
print('maximal-cut reflection lower bounds checked',count)
