from fractions import Fraction as F
from itertools import product
import numpy as np
U=np.array([[1,1j],[1j,1]])/np.sqrt(2)
def field(f,q,a,b,u=1):
    # Exterior fields f on both sides. E_int grows by q, Δp±=cost*(u,1/u).
    d=(f+q)**2-f*f
    L,R=a-u*d,b-F(d,u)
    return (L,R,L>0 and R>0 and L*R>=16)
assert field(0,1,5,5)==(4,4,True)
assert field(1,-1,3,3)==(4,4,True)
assert field(0,1,25,F(5,5))[2] is False
assert field(0,1,25,1,5)==(20,F(4,5),True)
for f,q,r in [(0,1,5),(1,-1,3)]:
    for u in [1,4,5,16]:
        L,R,available=field(f,q,r*u,F(r,u),u)
        assert available and L*R==16
        assert L+u*(f+q)**2==r*u+u*f*f
        assert R+F((f+q)**2,u)==F(r+f*f,u)
        # Both charge constraints on the two-dimensional physical sector.
        for n in (0,1):
            E=f+n*q
            assert (E-f,f-E)==(n*q,-n*q)
        print('f q u residual',f,q,u,L,R)
    for dr in [-1,0,1]:print('kinematically open',f,r+dr,field(f,q,r+dr,r+dr)[2])
    assert not field(f,q,r-1,r-1)[2]
# Coupled field and charge, fixed source rest frame. Exterior fields
# fixed, basis |radiation_r>, |pair_at_rest>, flux in 0,1 and q in -1,0,1.
for f,q,r in [(0,1,5),(1,-1,3)]:
    basis=list(product([0,1],[-1,0,1],[0,1]))
    a=basis.index((0,0,f));b=basis.index((1,q,f+q))
    V=np.eye(len(basis),dtype=complex)
    V[np.ix_([a,b],[a,b])]=U
    def diag(fn):return np.diag([fn(*v) for v in basis])
    fieldE=diag(lambda n,c,e:e*e)
    matterE=diag(lambda n,c,e:n*4+(1-n)*r)
    for A in [fieldE+matterE,diag(lambda n,c,e:e-f-c),diag(lambda n,c,e:f-e+c)]:
        assert np.max(abs(V@A-A@V))<1e-10
    assert np.max(abs(V@fieldE-fieldE@V))>.6
    assert np.max(abs(V.conj().T@V-np.eye(len(basis))))<1e-10
    p=abs(V[:,a])**2
    print('mean field work',round(p@fieldE.diagonal()-f*f,8))
    assert abs(p[b]-.5)<1e-10
    for phi in [0,np.pi/2,np.pi]:
        for eta in [0,.5,1]:
            # unobserved normalized two-state marker with overlap eta
            psi=np.zeros((len(basis),2),complex)
            psi[a]=[V[a,a],0]
            psi[b]=V[b,a]*np.exp(1j*phi)*np.array([eta,np.sqrt(1-eta**2)])
            prob=np.linalg.norm((V@psi)[b])**2
            assert abs(prob-(1+eta*np.cos(phi))/2)<1e-10
            print('phase/pi marker-overlap P',round(phi/np.pi,2),eta,round(prob,8))
# Coherent free return on a supplied ring of circumference 1. Find first
# common intersection of rays ±1 and ±3/5 (zero field).
for k in range(1,10):
    t=F(k,2)
    if len({v*t%1 for v in [1,-1,F(3,5),-F(3,5)]})==1:break
assert t==F(5,2)
print('free reunion T/L',t,'x/L',t%1)
