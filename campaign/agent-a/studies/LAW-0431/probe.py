"""Coherent and tagged transport on the graph. Hop length set to one."""
import numpy as np
from math import cos,pi,sqrt
from itertools import product,permutations
from scipy.stats import binom,hypergeom
rng=np.random.default_rng(43131)
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
def scatter(a,b,c):
    return np.array([[0,a,b,c],[a,0,1j*c,-1j*b],[b,-1j*c,0,1j*a],[c,1j*b,-1j*a,0]])
C=scatter(*([1/sqrt(3)]*3))
I=np.eye(4)
P=(I+C)/2
def ck(x,y,tol=1e-10):assert np.allclose(x,y,atol=tol,rtol=0),(x,y)
ck(C,C.conj().T);ck(C@C,I)
# Spectral polynomial and both projected cones.
for i in range(600):
    k=rng.uniform(-6,6,size=3)
    z=np.exp(-1j*T@k)
    ev=np.linalg.eigvals(z[:,None]*C)
    ck(ev**4-2*np.mean(np.cos(2*k/sqrt(3)))*ev**2+1,0)
    ck(abs(ev),1)
print('dispersion and unitarity 600 points')
for t in [np.ones(3)/sqrt(3),np.sqrt([.6,.3,.1]),np.array([1,0,0])]:
    M=scatter(*t)
    ck(M@M,I)
    _,U=np.linalg.eigh(M)
    for sign,V in enumerate([U[:,2:],U[:,:2]]):
        B=[V.conj().T@np.diag(n)@V for n in T.T]
        metric=np.array([[np.trace(b@c).real/2 for c in B] for b in B])
        ck(metric,np.diag(t*t/3))
        triple=np.trace(B[0]@B[1]@B[2]).imag/2
        print('branch',sign,'speed',' '.join('%.8f'%x for x in np.sqrt(np.maximum(0,np.diag(metric)))),'oriented %.8f'%(0 if abs(triple)<1e-10 else triple))
# Negative and positive momentum limits and phase gap.
for delta in [pi/3,pi/2,pi,1.7*pi]:
    L=P+np.exp(1j*delta)*(I-P)
    for i in range(100):
        k=rng.normal(size=3);k*=1e-6/np.linalg.norm(k)
        e=np.linalg.eigvals(np.exp(-1j*T@k)[:,None]*L)
        ck(sorted(abs(np.angle(e)))[:2],np.ones(2)*1e-6/3,2e-12)
print('400 phase-gap checks')
# Sum histories for fixed first color, retain final port. Route marks after each hop.
def ret(v=1,ph=(0,0,0,0)):
    paths=[]
    for p in permutations(range(4)):
        if p[0]!=0:continue
        amp=np.prod([C[j,i] for i,j in zip(p,p[1:])])*np.exp(1j*ph[p[1]])
        paths.append((p,amp))
    return sum((x*y.conjugate()).real*v**sum(a!=b for a,b in zip(p,q))
        for p,x in paths for q,y in paths if p[-1]==q[-1])
for v in (0,.25,.5,.75,1):
    aligned=ret(v)
    winding=ret(v,[0,0,2*pi/3,4*pi/3])
    ck(aligned,2*(1+v*v)/9);ck(winding,(2-v*v)/9)
    print('overlap %.2f aligned %.9f winding %.9f'%(v,aligned,winding))
# Full position amplitudes, evolve by actual edge shifts and port mixing.
def walk(N):
    wave={(1,0,0,0):np.array([1,0,0,0],complex)}
    for n in range(2,N+1):
        nex={}
        for x,a in wave.items():
            for i,b in enumerate(C@a):
                if b==0:continue
                y=list(x);y[i]+=1;y=tuple(y)
                if y not in nex:nex[y]=np.zeros(4,complex)
                nex[y][i]=b
        wave=nex
        if n in (4,8,16,32,64):
            R=np.array(list(wave))@T
            weights=np.sum(abs(np.array(list(wave.values())))**2,axis=1)
            ck(weights.sum(),1)
            coherent=weights@(R**2).sum(axis=1)
            tagged=n/2+3/8*(1-(-1/3)**n)
            if n==4:ck(np.linalg.norm(wave[(1,1,1,1)])**2,ret(1))
            print('steps',n,'mean square coherent %.8f tagged %.8f normalized %.8f'%(coherent,tagged,coherent/n**2))
walk(64)
# power tests
def fisher(p,q,n):
    i=np.arange(n+1)
    m=i[:,None]+i[None,:]
    reject=hypergeom.sf(i[:,None]-1,2*n,m,n)<=.01
    return binom.pmf(i,n,p)@reject@binom.pmf(i,n,q)
for n in (60,100,160):
    print('n',n,'fisher power %.8f conservative %.8f'%(fisher(4/9,1/9,n),fisher(.40,.15,n)))
for n in (100,160):
    k=int(binom.isf(.01,n,2/9))+1
    print('calibrated n',n,'k',k,'size %.8f power %.8f'%(binom.sf(k-1,n,2/9),binom.sf(k-1,n,4/9)))
