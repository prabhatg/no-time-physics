"""Staggered shifts, exact Wilson decomposition and an untwisted reflection test."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import product
from math import log,cos,acosh,pi
import numpy as np
k=np.kron
I=np.eye(4)
s=np.eye(2)
x=np.array([[0.,1.],[1.,0.]])
y=np.array([[0.,-1j],[1j,0.]])
z=np.diag([1.,-1.])
gamma=[k(x,x),k(x,y),k(x,z),k(y,s)]
g5=gamma[0]@gamma[1]@gamma[2]@gamma[3]
def check(a,b):
    assert np.max(abs(a-b))<2.e-10
def tens(g):
    result=np.ones((1,1))
    for op in g:
        result=k(result,op)
    return result
# At zero offset: eta (spin, lower bits) and zeta (shift, higher bits).
S=[tens([s]*i+[x]+[z]*(3-i)) for i in range(4)]
G=[tens([z]*i+[x]+[s]*(3-i)) for i in range(4)]
for i,j in product(range(4),repeat=2):
    for op in [S,G,gamma]:
        check(op[i]@op[j]+op[j]@op[i],2*(i==j)*np.eye(len(op[0])))
    check(S[i]@G[j],G[j]@S[i])
    # Neutral endpoint pair has commuting shift products.
    check(k(S[i]@S[j],S[i]@S[j]),k(S[j]@S[i],S[j]@S[i]))
def clifford(ops):
    out=[np.eye(len(ops[0]))]
    for g in ops:
        out=out+[m@g for m in out]
    return out
ss,gg=clifford(S),clifford(G)
basis=np.stack([(a@b).ravel() for a,b in product(ss,gg)])
check(basis@basis.T,16*np.eye(256))
print('16 spin and 16 shift monomials span all 256 independent corner operators')
Q=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
T=(np.ones((4,4))-I)/3
check(Q.T@T@Q,np.diag([1,-1/3,-1/3,-1/3]))
rng=np.random.default_rng(506)
L=2
corners=list(product(range(L),repeat=4))
V=L**4
B=np.eye(V*4)
eps=np.diag(np.repeat([(-1)**sum(p) for p in corners],4))
W=k(Q,B)@np.block([[eps if i==j and i else B if i==j else np.zeros_like(B)
                      for j in range(4)] for i in range(4)])
for t in range(12):
    H=np.zeros_like(B,dtype=complex)
    m=[.01,.1,1.][t%3]
    for i,p in enumerate(corners):
        for j,g in enumerate(gamma):
            q=list(p)
            q[j]=(q[j]+1)%L
            a=slice(4*i,4*i+4)
            b=corners.index(tuple(q))
            b=slice(4*b,4*b+4)
            U=np.exp(2j*pi*rng.random())
            H[a,b]+=U*(I-g)/2
            H[b,a]+=U.conjugate()*(I+g)/2
    check(eps@H@eps,-H)
    A=4+m
    old=A*np.eye(4*len(H))-k(T,H)
    new=W.T@old@W
    check(new,A*np.eye(len(old))-k(np.diag([1,1/3,1/3,1/3]),H))
    det1=np.linalg.slogdet(old)
    det2=np.linalg.slogdet(A*B-H)
    det3=np.linalg.slogdet((8+3*m+4)*B-H)
    for sig,ld in (det1,det2,det3):check(sig,1)
    check(det1[1],det2[1]+3*(det3[1]-len(H)*log(3)))
print('12 random compact 2^4 backgrounds satisfy exact determinant identity')
# Saturate every site except one crossing pair. No spatial hopping remains.
def propagator(t,A,U,g):
    h=np.zeros((8,8),complex)
    h[:4,4:]=t*U*(I-g)/2
    h[4:,:4]=t*U.conjugate()*(I+g)/2
    check(h@h,np.zeros_like(h))
    return np.linalg.inv(A*np.eye(8)-h)
def mixed(A,U,g,t):
    a=propagator(1,A,U,g)
    b=propagator(t,A,U,g)
    return np.trace(g5@a[:4,4:]@g5@b[4:,:4])
for m in [.0,.1,1.]:
    A=4+m
    for g in gamma:
        for U in np.exp(2j*pi*np.arange(13)/13):
            for t in [-1/3,1/3]:
                check(mixed(A,U,g,t),2*t/A**4)
    print('m %g mixed reflection %.10g rephased %.10g'%(m,-2/(3*A**4),2/(3*A**4)))
for m in (0.,1.e-3,.1,1.):
    for M in [m,8+3*m]:
        masses=[log(1+M+2*j) for j in range(4)]
        for j in range(4):
            v=1+M+2*j
            assert abs(acosh((1+v*v)/(2*v))-masses[j])<1e-10
        print('free mass %g corner energies'%M,*['%.9g'%q for q in masses])
print('mixed reflection checks',3*4*13*2)
# Directional extension. Time = last axis, spatial gamma indices 0,1,2.
from scipy.linalg import null_space
v=Q[:,1:]*2/np.sqrt(3.)
proj=[np.outer(u,u) for u in v]
check(sum(proj),4/3*np.eye(3))
V=np.column_stack([v[-1],null_space(v[-1,None])])
W=k(V,I)
check(V.T@proj[3]@V,np.diag([1,0,0]))
g=gamma[-1]
for m in (0.,.1,1.):
    for n in range(81):
        p=np.zeros(3) if n==0 else rng.uniform(-pi,pi,3)
        D=(4+m)*np.eye(12)-sum(k(proj[j],np.cos(t)*I-1j*np.sin(t)*gamma[j]) for j,t in enumerate(p))
        S=W.T@D@W
        R=S[:4,:4]-S[:4,4:]@np.linalg.solve(S[4:,4:],S[4:,:4])
        a=np.trace(R).real/4
        b=np.array([np.trace(R@j).imag/4 for j in gamma[:3]])
        check(R,a*I+1j*sum(z*j for z,j in zip(b,gamma)))
        assert a>=8/3+m-1e-10
        E=acosh((a*a+1+b@b)/(2*a))
        pole=D-k(proj[3],np.cosh(E)*I+np.sinh(E)*g)
        sv=np.linalg.svd(pole,compute_uv=False)
        assert sv[-3]>.01 and sv[-2]<1.e-10
        if n==0:
            check(E,log(11/3+m))
            check(S[4:,4:],(8/3+m)*np.eye(8))
            print('directional m %g rest E %.10g'%(m,E))
print('243 free Schur complement and pole checks, each finite pole nullity 2')
