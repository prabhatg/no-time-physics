"""Spinless fermions. Sparse Fock states on complete slices, including discarded modes."""
import numpy as np
from itertools import combinations,product
from functools import lru_cache
from collections import defaultdict
from math import sqrt,pi,cos
from scipy.stats import binom
C=np.array([[0,1,1,1],[1,0,1j,-1j],[1,-1j,0,1j],[1,1j,-1j,0]])/sqrt(3)
omega=np.exp(2j*pi/3)
col=np.array([[0,0,1,-1],[0,0,-1,1],[1,-1,0,0],[-1,1,0,0]])
basis=[s for k in range(5) for s in combinations(range(4),k)]
def site(theta):
    d=np.array([np.exp(1j*theta*sum(col[i,j] for i,j in combinations(x,2))) for x in basis])
    W=np.array([[np.linalg.det(C[np.ix_(a,b)]) if len(a)==len(b) else 0 for b in basis] for a in basis])
    W=W*d
    assert np.allclose(W.conj().T@W,np.eye(16))
    return W
W=site(2*pi/3)
# Coordinates are four unbounded integers in the bulk. Translation embeds in an
# arbitrarily deep nonnegative layer. Each edge mode is a (site, port) pair.
def ray(j):return (j,0,0,0)
def wedge(y):
    assert len(set(y))==len(y)
    return tuple(sorted(y)),(-1)**sum(x>z for x,z in combinations(y,2))
def shifted(y,sign):
    return wedge([(tuple(x[j]+sign*(j==i) for j in range(4)),i) for x,i in y])
def clean(d):
    return {y:v for y,v in d.items() if abs(v)>2e-13}
@lru_cache(None)
def scat(ports,inverse):
    U=W.conj().T if inverse else W
    return [(q,v) for q,v in zip(basis,U[:,basis.index(ports)]) if abs(v)>1e-13]
def step(state,inverse=False):
    out=defaultdict(complex)
    for y,v in state.items():
        if inverse:
            y,s=shifted(y,-1);v*=s
        slots=defaultdict(list)
        for x,i in y:slots[x].append(i)
        for choices in product(*(scat(tuple(p),inverse) for p in slots.values())):
            z=[];u=v
            for x,(q,w) in zip(slots,choices):
                z.extend((x,i) for i in q);u*=w
            if not inverse:
                z,s=shifted(z,1);u*=s
            out[tuple(z)]+=u
    out=clean(out)
    assert abs(sum(abs(x)**2 for x in out.values())-1)<1e-9
    return out
def insert(state,j,amps):
    out=defaultdict(complex)
    for y,v in state.items():
        assert all(x!=ray(j) for x,i in y) or (j==0 and len(amps)==1)
        for i,b in amps.items():
            z,s=wedge([(ray(j),i)]+list(y))
            out[z]+=s*v*b
    return clean(out)
def occupation(state,j):
    return sum(abs(v)**2 for y,v in state.items() if (ray(j),0) in y)
def stream(N,theta):
    env={():1}
    for j in reversed(range(N)):
        env=insert(env,j,{1:1/sqrt(3),2:np.exp(-1j*theta)/sqrt(3),3:np.exp(1j*theta)/sqrt(3)})
        if j:env=step(env,True)
    return env
for N in (1,2,3):
    for theta in (2*pi/3,pi/2):
        env=stream(N,theta)
        for bit in [0,1]:
            st=env if not bit else insert(env,0,{0:1})
            read=[occupation(st,0)]
            for j in range(N):
                st=step(st)
                read.append(occupation(st,j+1))
            p=bit
            for x in read:
                assert abs(p-x)<1e-9
                p=p*(1+2*cos(2*pi/3-theta))**2/9+(1-p)*(1+2*cos(theta))**2/9
            print('steps',N,'phase/pi %.5f'%(theta/pi),'initial configs',len(env),'bit',bit,'p',' '.join('%.7f'%x for x in read))
# Detuned local 16-dimensional Fock operator (four modes).
for theta in [0,pi/6,pi/2,2*pi/3,pi]:
    A=site(theta)
    num=np.diag([int(0 in s) for s in basis])
    op=A.conj().T@num@A
    assert np.allclose(op@num,num@op)
    sub=[s for s in basis if 0 not in s]
    def block(b):
        j=[basis.index(((0,) if b else ())+s) for s in sub]
        return op[np.ix_(j,j)]
    Z=block(1)-block(0)
    eta=sqrt(max(0,1-((1+2*cos(theta))/3)**2))
    assert abs(np.linalg.norm(Z,2)-eta)<1e-9
    print('theta/pi %.6f'%(theta/pi),'eta %.9f'%eta,'contrast16 %.9f'%(eta**16))
# Distinct output memory modes when both logical values use the same side packet.
chi=np.array([0,1,omega.conjugate(),omega])/sqrt(3)
assert abs(np.vdot(C[:,0],C@chi))<1e-14
for n in (24,40,80):
    k=int(binom.isf(.01,n,.5))+1
    print('guess n',n,'reject at',k,'size %.9f'%binom.sf(k-1,n,.5),'power .8 %.9f'%binom.sf(k-1,n,.8))
