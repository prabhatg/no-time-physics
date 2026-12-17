# Noncommuting flavor mixing on a two by two by two spatial interior.
import numpy as np
from scipy.linalg import block_diag
rng=np.random.default_rng(191213)
T=5
B=np.array([[2.,.5],[.5,2.]])/3
U=np.eye(T)
D=(2*U+.5*(np.roll(U,1,axis=1)+np.roll(U,-1,axis=1)))/3
K=1.5*np.kron(D,np.kron(B,np.kron(B,B)))
n=len(K)
p=rng.uniform(-np.pi,np.pi,(n,n))
J=K*np.exp(1j*(p-p.T))
I=np.eye(n)
def H(t):return (1.5+t)*I-J
def total(s,m):
    A=H(m*m)
    return np.block([[A,-np.diag(s)],[-np.diag(s.conj()),A]])
def ell(s,m):
    return -np.linalg.slogdet(total(s,m))[1]
def blocks(R):return np.max(abs(R.reshape(2,n,2,n)),axis=(0,2))
for m in (.1,.05,.025,.0125):
    Hg=(1.5+m*m)*I-K
    G=np.linalg.inv(Hg)
    Z=np.linalg.inv(1.5*I-K)
    C=np.linalg.inv(Hg-.25*m*m*I)
    full=m*m*(.5+.49*rng.random(n))*np.exp(2j*rng.random(n)*np.pi)
    small=full/4
    A=np.linalg.inv(total(full,m))
    B=np.linalg.inv(total(small,m))
    assert (blocks(A)<=Z+1e-11).all() and (blocks(B)<=C+1e-11).all()
    assert (abs(A[:n,n:])<=Z-G+1e-12).all()
    assert (blocks(A-B)<=m*m*C@Z+1e-11).all()
    vals=[]
    for i,j in zip(range(n),np.roll(np.arange(n),1)):
        # mixed derivative of -logdet, unit phase perturbations
        M=B[np.ix_([i,n+i],[j,n+j])]
        u,v=np.exp(2j*np.pi*rng.random(2))
        F=lambda z:np.array([[0.,z],[z.conjugate(),0.]])
        vals.append(abs(np.trace(M@F(v)@M.conj().T@F(u)))/(2*C[i,j]**2))
    assert max(vals)<=1+1e-11
    print('m',m,'worst mixed ratio %.7g bound one'%max(vals))
