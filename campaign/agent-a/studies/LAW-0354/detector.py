"""Algebraic timelike transfer test. All lengths and times in inverse pair masses."""
import numpy as np
from math import sqrt,pi
eta=np.diag([-1.,1.,1.,1.])
# Orthonormal rest stress basis, five traceless and one scalar.
basis=[np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    b=np.zeros((3,3)); b[i,j]=b[j,i]=1/sqrt(2);basis.append(b)
basis.append(np.eye(3)/sqrt(3))
def channels(u):
    w,k=sqrt(1+u),sqrt(u)
    p=np.array([-w,0.,0.,k])
    # Mode exp(i p_mu x^mu). E_ij is R_0i0j. Set 8 pi G=1.
    def R(h):
        v=p[1:]; a=np.outer(v,h[0,1:])
        return (w*w*h[1:,1:]+w*(a+a.T)+np.outer(v,v)*h[0,0])/2
    for e in np.eye(4):
        assert np.max(abs(R(np.outer(p,e)+np.outer(e,p))))<1e-12
    # Covariant tensor boost from pair rest to lab.
    M=np.array([[0.,0.,-k],[1.,0.,0.],[0.,1.,0.],[0.,0.,w]])
    X=[]
    for b in basis:
        T=M@b@M.T
        assert np.max(abs(p@eta@T))<1e-12
        h=-2*(T-eta*np.trace(eta@T)/2) # unit timelike s
        E=R(h)
        K=np.trace(E);Z=E[2,2];D=K+u*Z;H=(E[0,0]-E[1,1])/sqrt(2)
        np.testing.assert_allclose([K,Z,D,H],[T[0,0]+np.trace(b)/2,-b[2,2]+np.trace(b)/2,
            (1+u)*np.trace(b)/2,-(1+u)*(b[0,0]-b[1,1])/sqrt(2)],rtol=0,atol=1e-10)
        X.append([K,Z,D,H])
    return np.array(X).T

def noise(x,A,B):
    return (x*np.array([A]*5+[B]))@x.T
def gain(w):
    a=.001; t=.7
    # Trailing clock gate and damped rod with causal first-order readout
    Y=a*a/2*np.exp(1j*w*t/2)*np.sinc(w*t/(2*pi))
    X=-1/((9-w*w-.3j*w)*(1-1j*w/2))
    return Y,X

print('s=1 8piG=1 A=1')
print('u B VarK naiveKoverH DoverH XYabsRatio XYphase_rad inferredDoverH')
for u in [0,3,15]:
    x=channels(u);Y,X=gain(sqrt(1+u))
    for B in [0,.4,4.]:
        V=noise(x,1,B)
        assert abs(V[0,0]-(2*u**2+(u+1.5)**2*B)/3)<1e-9
        assert abs(V[2,3])<1e-9
        assert abs(V[2,2]/V[3,3]-.75*B)<1e-10
        # Compare scalar clock power against tensor rod power, with known gains
        obs=abs(Y)**2*V[2,2]/(abs(X)**2*V[3,3])
        inferred=obs/abs(Y/X)**2
        assert abs(inferred-.75*B)<1e-10
        print(u,B,*('%.8g'%(0 if abs(v)<1e-24 else v) for v in [V[0,0],V[0,0]/V[3,3],V[2,2]/V[3,3],
                   abs(X/Y),np.angle(X/Y),inferred]))
    # Wrong boost reconstruction leaks spin two into scalar.
    err=.01*(1+u)
    y=x.copy();y[2]=x[0]+(u+err)*x[1]
    leak=noise(y,1,0)
    assert abs(leak[2,2]/leak[3,3]-2e-4/3)<1e-11

print('scalar-channel leakage at 1 percent error on 1+u, A=1 B=0',format(2e-4/3,'.8g'))
Y,X=gain(2*pi/.7)
assert abs(Y)<1e-20 and abs(X)>.001
print('first clock null w=%.8g rodGain=%.8g'%(2*pi/.7,abs(X)))
# Correlated readout exactly mimics the geometric covariance.
Y,X=gain(2.)
g=np.array([Y,X])
V=np.outer(g,g.conj())
assert np.allclose(4*V+1*V,2*V+3*V,rtol=1e-14,atol=0)
print('common-mode covariance degeneracy K+support powers (4+1)=(2+3)')
