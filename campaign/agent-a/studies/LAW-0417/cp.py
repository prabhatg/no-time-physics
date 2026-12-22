"""Exact Fourier coupling, diagnostic one-loop and a symmetry-breaking control."""
import sympy as s
import numpy as np
from numpy.linalg import inv,eigh,det
I=s.I
omega=(-1+I*s.sqrt(3))/2
Z=s.Matrix([[1,omega,omega**2]])
P=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
Y=s.Matrix([[3,1,2],[1,3,2],[2,2,5]])
U=s.Matrix([[2,1,1],[1,2,1],[1,1,6]])
A=U*U.T; R=Y*Y.T
assert s.simplify(Z.conjugate()*P-omega**2*Z)==s.zeros(1,3)
assert s.simplify(Z*Z.T)==s.zeros(1)
def trial(b):
 H=R-Y*b.H*b*Y.T/(1+(b*b.H)[0])
 cyc=s.simplify((A*H-H*A).det().expand(complex=True))
 slopes=[s.simplify(s.im((b*Y.inv()*W*Y*b.H)[0])) for W in [A,A*R,R*A*R,A*A,A*A*R*A]]
 print('commutator det and slopes',cyc,slopes)
 return cyc
assert trial(Z)==0
assert trial(Z+s.Matrix([[0,0,1]]))!=0
# One-loop scalar diagnostic in the real parity basis. Unitary changes
# of basis and common heavy rephasing set CP X=diag(+,−,+,+).
Q=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
b=np.array(Z,dtype=complex).ravel()@Q.T
b*=np.exp(-1j*np.angle(b[0]))
F=np.zeros((4,4),complex);F[:3,:3]=Q@np.array(Y,float)@Q.T
F[-1,:3]=7*b;F[-1,3]=7
X=np.diag([1,-1,1,1])
G=np.zeros_like(F);G[:3]=F[:3]/10
E=np.zeros_like(F);E[3,:3]=F[3,:3]/30
O=np.zeros_like(F);O[3,:3]=1j*F[3,:3].real/30
for M,sign in [(F,1),(G,1),(E,1),(O,-1)]:
 assert np.allclose(X@M.conj()@X,sign*M)
assert abs(det(F)-7*int(Y.det()))<1e-10
d,V=eigh(F@F.conj().T)
def loop(B):
 res=0j
 for g,m in [((G+B)/np.sqrt(2),4),((G-B)/np.sqrt(2),40)]:
  # log integral from 0 to 1, common subtraction cancels the imaginary part
  l=(d*np.log(d)-m*m*np.log(m*m))/(d-m*m)-1
  res+=np.trace(inv(F)@g@F.conj().T@((V*l)@V.conj().T)@g)
 return res.imag/(16*np.pi**2)
assert abs(loop(E))<1e-15 and abs(loop(O))>1e-8
print('CP conserving trace below 1e-15, explicitly broken control %.8g'%loop(O))
# J basis invariant at fixed mass data. Interchanging handedness changes sign.
for sign in [1,-1]:
 phi=np.array([1,sign*1j])/np.sqrt(2)
 J=np.array([[0,1],[-1,0]])
 assert abs(phi@phi)<1e-15 and abs(phi.conj()@J@phi-sign*1j)<1e-15
print('circular CP-odd contractions +i and -i')
