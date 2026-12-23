"""Independent finite chain, staggered differences. Fit no dipole matrix element."""
import numpy as np
from scipy.sparse import bmat,diags,eye,kron,block_diag
from scipy.sparse.linalg import eigsh
from math import sqrt
def check(N,forward):
    r=(np.arange(6*N)+.5)/N
    n=len(r)
    m=diags(4*np.sign(r-1))
    D=diags([-np.ones(n),np.ones(n-1)],[0,1])*N
    if not forward:D=-D.T
    A=D-diags(1/r)
    h=bmat([[m,A.T],[A,-m]],format='csr')
    def energy(H,e):
        return eigsh(H,k=1,sigma=e,return_eigenvectors=False,v0=np.linspace(.1,1,H.shape[0]),tol=1e-11)[0]
    l=energy(h,1.)
    H=bmat([[h,l*eye(2*n)],[l*eye(2*n),-h]],format='csr')
    E=energy(H,l*sqrt(2))
    X=np.array([[0.,1.],[1.,0.]])
    ans=[]
    for profile in (r,r**3-r):
        Z=kron(X,kron(X,diags(profile/3)))
        V=-(Z@H+H@Z)/2
        g=1e-5
        ans.append((energy(H+g*V,E)-energy(H-g*V,E))/(2*g))
    return np.array([l,*ans])
rows=[]
for n in [16,32,64,128]:
    f=check(n,True)
    b=check(n,False)
    rows.append((f+b)/2)
    print("cells/R spectrum linear cubic-minus-linear",n,*[f'{u:.7f}' for u in rows[-1]])
target=1.0328895*np.array([1,1.00303484/3,(1.10787347-1.00303484)/3])
assert np.max(abs(rows[-1]-target))<.001
print("independent chain matched within 0.001")
