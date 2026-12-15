"""Independent finite checks of the complex integration and random walk.
Two-site positive Hamiltonian with a pinned exterior. Quadrature in u=|sigma|^2.
Fix the redundant common phase, integrate the relative phase on a circle.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from returns import prob,Q
def walks():
    row={0:1}
    for n in range(101):
        for j in (0,1,3,5,10,20,40):
            l,h=prob(j)[n]
            assert l*6**n<=row.get(j,0)*Q<=h*6**n
        row={i:row.get(i-1,0)+4*row.get(i,0)+row.get(i+1,0) for i in range(-n-1,n+2)}
    print("walk comparisons",707)
def quadrature(n,N):
    m=.65
    R=m**4
    b=.45*np.exp(.47j)
    H=np.array([[m*m+.55,-b],[-b.conjugate(),m*m+.55]])
    P=np.linalg.inv(H)
    r,w=leggauss(n)
    u=R*(1+r)*.5
    def p(s):return ((1-s/R)*np.exp(s/R-s/.84))**N
    tau=(R-u)*.5*(p(u[:,None]+(R-u[:,None])*(1+r)*.5)@w)/p(u)
    x,y=0,1
    i,j,k=np.indices((n,n,32)).reshape(3,-1)
    S=np.column_stack([np.sqrt(u[i]),np.sqrt(u[j])*np.exp(2j*np.pi*k/32)])
    M=np.zeros((len(i),4,4),complex)
    M[:,:2,:2]=M[:,2:,2:]=H
    for z in range(2):
        M[:,z,z+2]=-S[:,z]
        M[:,z+2,z]=-S[:,z].conj()
    W=w[i]*w[j]*p(u[i])*p(u[j])*np.linalg.det(M).real**(-N)
    W/=W.sum()
    G=np.linalg.inv(M)
    ex=G[:,x,y]*G[:,2+y,2+x]
    diag=N*G[:,x,2+x]*G[:,2+y,y]
    a=P[x,y]*G[:,2+y,2+x]
    c=np.zeros(len(W),complex)
    for z,idx in enumerate((i,j)):
        # Derivatives of the inverse, computed by rank-one updates
        d=G[:,:,z+2,None]*G[:,None,z,:]
        l=N*G[:,z,z+2]
        a+=P[x,z]*tau[idx]*((d[:,2+z,y]+l*G[:,2+z,y])*G[:,2+y,2+x]+G[:,2+z,y]*d[:,2+y,2+x])
        c+=N*P[x,z]*tau[idx]*((d[:,2+z,2+x]+l*G[:,2+z,2+x])*G[:,2+y,y]+G[:,2+z,2+x]*d[:,2+y,y])
    # local SD with explicit contact. Omitting the 1 is the negative control.
    s=u[i]/R
    lhs=N*(u[i]*(1/.84+s/((1-s)*R))-S[:,0].conj()*G[:,0,2])
    assert abs(W@lhs-1)<2e-11 and abs(W@lhs)>.99
    assert max(abs(W@(ex-a)),abs(W@(diag-c)))<2e-11
    return np.array([W@ex,W@diag]).real
walks()
for N in (1,2,4,8):
    a=quadrature(16,N)
    b=quadrature(24,N)
    assert np.max(abs(a-b))<1e-10
    print("N",N,"exchange %.9f diagonal %.9f"%tuple(b),"Stein and SD PASS, missing contact rejected")
