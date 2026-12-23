"""Permutation-symmetric birth into orthogonal edge sectors.
Direct calculation in the reachable basis with one possible edge per branch."""
from math import pi
import numpy as np
from scipy.linalg import expm
def solve(n,s):
    # Two blocks retain the sender's classical bit. In each, index 0 is
    # vacuum, j=1..n has a sender-side edge tag and a record at j.
    W=np.zeros((2*n+2,2*n+2))
    for x in (0,1):
        i=x*(n+1)
        W[i+1:i+1+n,i]=1/np.sqrt(n)
    P=W.T@W
    assert np.allclose(P@P,P) and np.allclose(W@W,0)
    H=W+W.T
    assert abs(np.linalg.norm(H,2)-1)<1e-12
    U=expm(-1j*s*H)
    assert np.allclose(U.conj().T@U,np.eye(2*n+2))
    # Degenerate record energies. Initial state is arbitrary within P.
    assert np.max(abs(P@H@P))<1e-12 and np.max(abs(U@H-H@U))<1e-12
    assert np.allclose(P@U@P,np.cos(s)*P)
    alice=np.array([0,n+1])
    # The other sender tag is orthogonal on every distinct j. A receiver's
    # trace is diagonal on the reachable basis (silence, 0, 1).
    z=np.zeros((2,n,3))
    for x,i in enumerate(alice):
        z[x,:,1+x]=abs(U[i+1:i+1+n,i])**2
        z[x,:,0]=1-z[x,:,1+x]
    win=.5+.25*np.sum(abs(z[1]-z[0]),axis=1)
    assert np.allclose(win,.5+.5*np.sin(s)**2/n)
    print('receivers area/pi active named_success %.0f %.3f %.8f %.8f'%(n,s/pi,1-abs(U[0,0])**2,win[0]))
for n in (1,2,4,8,16):
    for s in (0,pi/4,pi/2,pi):solve(n,s)
