"""Independent CAR evaluator and finite witness against two-path coincidences."""
import numpy as np
from math import ceil, log, sqrt
from scipy.stats import binom
rng = np.random.default_rng(360713)

def random_matrix(r,c):
    x = rng.standard_normal((r,c)) + 1j*rng.standard_normal((r,c))
    return x/np.linalg.norm(x)

def creation(v, k):
    w = np.zeros_like(v)
    for n in range(len(v)):
        if n & (1<<k): continue
        s = (-1)**((n & ((1<<k)-1)).bit_count())
        w[n | (1<<k)] = s*v[n]
    return w

def evaluate(*matrices):
    d = len(matrices[0])
    v = np.zeros(1<<(2*d), complex)
    v[0] = 1
    for A in matrices:
        v = sum(A[i,j]*creation(creation(v,d+j),i)
                for i in range(d) for j in range(d))
    return np.vdot(v,v).real

def theorem(A,B):
    a,b = A.conj().T,B.conj().T
    return 1+abs(np.vdot(A,B))**2-np.trace(A@a@B@b)-np.trace(a@A@b@B)

def fmt(label,*args):
    print(label,*('%.10g'%x for x in args))

errors=[]
for _ in range(200):
    A,B = random_matrix(3,3),random_matrix(3,3)
    errors.append(abs(evaluate(A,B)-theorem(A,B)))
assert max(errors) < 1e-10
print('CAR trace 200 passed at 1e-10')
for p,t in [([.5,.5,0],0),([2/3,1/6,1/6],2/3)]:
    A = np.diag(np.sqrt(p))
    f = [evaluate(*([A]*n)) for n in [1,2,3]]
    assert np.allclose(f,[1,1,t],atol=1e-10,rtol=0)
    fmt('sequential strengths',*f)

I = np.eye(2,dtype=complex)
pauli = [*I,*[np.array([1,s])/sqrt(2) for s in (1,-1,1j,-1j)]]
basis = [np.outer(i,j) for i in I for j in I]
groups = [[(A,B) for A in basis for B in basis],
          [(np.outer(u,v),np.outer(u,w)) for u in pauli for v in I for w in I],
          [(np.outer(v,u),np.outer(w,u)) for u in pauli for v in I for w in I]]
means = [np.mean([evaluate(a,b) for a,b in g]) for g in groups]
fmt('CAR M R C',*means)
assert np.max(abs(np.array(means)-[.25,0,0]))<1e-10
D = [np.array([np.outer(A.ravel(),B.ravel()).ravel() for A,B in g]) for g in groups]

def check(K):
    m,r,c = [np.mean(abs(d@K.ravel())**2) for d in D]
    v = K.reshape((2,2,2,2))
    assert abs(16*m-np.linalg.norm(K)**2) < 1e-10
    assert abs(12*r-np.linalg.norm((v+v.swapaxes(0,2))/2)**2)<1e-10
    assert abs(12*c-np.linalg.norm((v+v.swapaxes(1,3))/2)**2)<1e-10
    return np.array([m,r,c,1.5*(r+c)-m])

eps = np.array([[0,1],[-1,0]])
for name,K in [('rank two',np.kron(eps,np.outer(I[0],I[1]))),
               ('rank four',np.kron(eps,eps))]:
    fmt(name+' M R C slack',*check(K))
    assert np.linalg.matrix_rank(K)==(2 if name=='rank two' else 4)
    assert abs(check(K)[3]-(0 if name=='rank two' else -.25))<1e-10
K4=np.kron(eps,eps)
for _ in range(256):
    K=random_matrix(4,2)@random_matrix(2,4)
    assert check(K)[3]>=-1e-10
    A,B=random_matrix(2,2),random_matrix(2,2)
    assert abs(abs(A.ravel()@K4@B.ravel())**2-evaluate(A,B))<1e-10
print('256 rank-two and coherent rival tests passed at 1e-10')
scale=.04
e=.00025
lo=e
hi=scale*.25/4-e
cut=(hi+lo)/2
n=ceil(2*log(20)/(cut-lo)**2)
fmt('worst null, worst signal, signed cut, Hoeffding trials',lo,hi,cut,n)
k=5
n=1
while binom.sf(k-1,n,scale*.25/4)<.8:n+=1
fmt('zero offset, all hits positive with >=5, n size-bound power',n,2**(-k),binom.sf(k-1,n,scale*.25/4))
# Exploratory split-null refinement. Fixed error bounds, no sampled tuning.
b=.0008
for n in [10000,15000,20000]:
    kminus=int(binom.ppf(.05,n,b))-1
    kplus=int(binom.ppf(.95,n,b+e))+1
    size=max(binom.cdf(kminus,n,b),binom.sf(kplus-1,n,b+e))
    power=1-binom.cdf(kplus-1,n,(scale*.25-e)/4)-binom.sf(kminus,n,.75*e)
    fmt('split-null n kminus kplus size-upper power-lower',n,kminus,kplus,size,power)
