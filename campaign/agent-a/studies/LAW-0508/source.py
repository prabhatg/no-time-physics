"""Dyadic certificate for a transverse index crossing and the invertible side."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.linalg import eigh

L=4
n=4*L**4
s=np.arange(n//4)
x=np.array(np.unravel_index(s,(L,)*4)).T
pauli=[np.array(a,complex) for a in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
g=[np.kron(pauli[0],a) for a in pauli]+[np.kron(pauli[1],np.eye(2))]
G=np.tile([-1.,-1.,1.,1.],n//4)
def matrix(U,derivative=False):
    A=np.zeros((len(s),4,len(s),4),complex)
    for j in range(4):
        t=np.roll(s.reshape((L,)*4),-1,j).ravel()
        A[s,:,t,:]=-U[:,j,None,None]*(np.eye(4)-g[j])/2
        A[t,:,s,:]=-U[:,j,None,None].conj()*(np.eye(4)+g[j])/2
    return G[:,None]*(A.reshape(n,n)+(0 if derivative else 3*np.eye(n)))
# All floating spectral computations below just propose witnesses.
A=np.zeros((n//4,4))
for a,b in ((0,1.),(2,.544770498786105)):
    A[:,a+1]=b*x[:,a]*np.pi/8
    A[:,a]=-b*np.where(x[:,a]==3,x[:,a+1],0)*np.pi/2
def rnd(A):return np.rint(A.real)+1j*np.rint(A.imag)
P=2**27
Z=rnd(P*np.exp(1j*A))
# The exact reference consists of Z/|Z|. Use Z/P for the checks.
assert np.max(abs(Z.real))<=P and np.max(abs(Z.imag))<=P
norms=Z.real.astype(np.int64)**2+Z.imag.astype(np.int64)**2
assert np.max(abs(norms-P*P))<2*P
H=matrix(Z/P)
J=matrix(1j*Z*np.array([0,0,1,0])/P,True)
w,S=eigh(H,driver="evd")
i=n//2-1
D=2**20
d=np.rint(D*w)
d[i]=0
assert np.all(d[:i]<-.6*D) and np.all(d[i+1:]>.6*D)
assert np.max(abs(d))<=8*D
Y=rnd(D*S)
v=rnd(P*S[:,i])
sign=np.where(d>0,1,-1)
C=G[:,None]*Y+Y*sign
Zinv=rnd(D*np.linalg.inv(C/D))
# Dense real dot products on integer arguments. Verify a sufficient
# bound on sums of absolute products. Every partial sum fits 53 bits.
def mul(A,B):
    m=A.shape[1]
    def size(X):return max(abs(X.real).max(),abs(X.imag).max())
    assert m*size(A)*size(B)*2 < 2**52
    return (A.real@B.real-A.imag@B.imag)+1j*(A.real@B.imag+A.imag@B.real)
def frob2(A):
    # All real and imaginary entries of A are integers.
    assert max(abs(A.real).max(),abs(A.imag).max())<2**52
    return sum(int(a)**2 for X in (A.real,A.imag) for a in X.ravel())
def sparse(M,B):
    # 17 nonzero entries per row at most. Two real products per component.
    assert np.max(np.count_nonzero(M,axis=1))<=17
    assert max(abs(M.real).max(),abs(M.imag).max())<=6*P
    assert max(abs(B.real).max(),abs(B.imag).max())<=D
    # Split B into base 128 digits to keep products and sums exactly representable.
    U=rnd(B/128)
    V=B-128*U
    def limb(X):
        assert max(abs(X.real).max(),abs(X.imag).max())<=8192
        assert 34*6*P*8192<2**53
        from scipy.sparse import csr_matrix
        return csr_matrix(M.real)@X.real-csr_matrix(M.imag)@X.imag+1j*(csr_matrix(M.real)@X.imag+csr_matrix(M.imag)@X.real)
    T=limb(U)
    assert max(abs(T.real).max(),abs(T.imag).max())<2**44
    return 128*T+limb(V)
E=np.eye(n)
assert frob2(mul(Y.T.conj(),Y)-D**2*E)*1000**2 < D**4
R=sparse(H*(2*P),Y)-Y*d*(2*P//D)
assert frob2(R)*200**2 < (2*P*D)**2
assert frob2(mul(C,Zinv)-D**2*E)*100**2<D**4
assert frob2(Zinv)<(20*D)**2
def action(M,v):
    def gaussian(u):return int(u.real),int(u.imag)
    z=[gaussian(t) for t in v]
    r=[]
    for row in M:
        a=b=0
        for i in np.nonzero(row)[0]:
            c,d=gaussian(row[i])
            e,f=z[i]
            a+=c*e-d*f
            b+=c*f+d*e
        r.append((a,b))
    return sum(a*a+b*b for a,b in r),sum(a*c+b*d for (a,b),(c,d) in zip(z,r))
assert 999**2*P**2<1000**2*frob2(v)<1001**2*P**2
assert action(H*(2*P),v)[0]*1000000**2 < (2*P*P)**2
assert 1000*action(J*(2*P),v)[1]>105*(2*P**3)
print("L 4 dimension",n,"integer scales",P,D)
print("reference radial link defect below 2/P")
print("Gram residual < .001 and spectral residual < .005")
print("511 negative and 512 positive trial modes beyond .6")
print("inverse witness Frobenius < 20 residual < .01")
print("trial norm .999 to 1.001, residual < 1e-6, derivative > .105")
print("Dyadic spectral certificate passed")
