"""Finite witness, resource counts and matched controls. No apparatus data."""
from itertools import permutations, product
from math import acos, pi, sqrt
import numpy as np
from scipy.spatial.transform import Rotation

def check(a,b):
    assert np.max(np.abs(a-b)) < 1e-11

def turn(R):
    return acos(np.clip((np.trace(R)-1)/2,-1,1))

S=(np.eye(9)+np.eye(9).reshape(3,3,9).transpose(1,0,2).reshape(9,9))/2
P=np.outer(np.eye(3).ravel(),np.eye(3).ravel())/3
T=S-P
D=np.diag(np.eye(3).ravel())
def contact(R,z):
    Q=np.kron(R,R)
    return S+(z-1)*Q@D@Q.T

p=(5-2*sqrt(5))/75
roots=np.sort(np.roots([1,-1,.2,-p]))
assert np.all(roots>0)
check(roots.sum(),1)
check(roots@roots,.6)
print("squared axis",*(f"{x:.10f}" for x in roots))
R=Rotation.from_rotvec((4*pi/5)*np.sqrt(roots)).as_matrix()
Q=np.kron(R,R)
check(np.linalg.matrix_power(R,5),np.eye(3))
B=R**2
for M in [B,B@B,(R@R)**2]:
    check(M.trace(),1)

# Right signed permutations leave the diagonal contact projector fixed.
A=np.array([[-1,0,0],[0,0,1],[0,1,0]])
C=np.array([[0,0,1],[1,0,0],[0,1,0]])
gauges=[np.eye(3)]
for h in (A,A,C,C,C):
    gauges.append(h@gauges[-1])
O=[np.linalg.matrix_power(R,-i)@h for i,h in enumerate(gauges)]
check(O[-1],np.eye(3))
L=sum(turn(u.T@v) for u,v in zip(O,O[1:]))
print("closed turn lower %.10f construction %.10f"%(pi/sqrt(2),L))
# Minimize over this ordered orbit's signed-permutation lifts.
cart=[np.eye(3)[list(perm)]*v for perm in permutations(range(3))
      for v in product((-1,1),repeat=3) if np.linalg.det(np.eye(3)[list(perm)]*v)>.9]
i0=next(i for i,H in enumerate(cart) if np.all(H==np.eye(3)))
dist=np.array([[turn(a.T@R.T@b) for b in cart] for a in cart])
cost=np.full(len(cart),np.inf)
cost[i0]=0
for _ in range(5):
    cost=(cost[:,None]+dist).min(axis=0)
check(cost[i0],L)
print("minimum among lifted frames in this 5-pulse order verified")
for t in np.linspace(0,2*pi,137):
    z=np.exp(-1j*t)
    expected=z**5*P+z**2*T
    F=Q@(S+(z-1)*D)
    check(np.trace(F@T),0)
    check(np.trace(F@F@T),0)
    check(np.linalg.matrix_power(F,5),expected)
    U=S
    # Physical rotations between fixed-address collisions undo the frame O.
    actual=S
    for u,v in zip(O,O[1:]):
        U=contact(u,z)@U
        h=v.T@u
        actual=np.kron(h,h)@(S+(z-1)*D)@actual
    check(U,expected)
    check(actual,expected)
print("137 phases matched in both frames")
target=S-2*P
for label,sequence in [("designed",O[:-1]),("frozen",[O[0]]*5),
                       ("swap middle",[O[i] for i in [0,2,1,3,4]])]:
    U=S
    for u in sequence:
        U=contact(u,np.exp(-1j*pi/3))@U
    f=(6+abs(np.trace(target@U))**2)/42
    print("%s fidelity %.10f"%(label,f))
    if label=="designed": check(f,1)
    else: assert f<.999
for F in (.90,.99,1.):
    eps=2*acos((sqrt(42*F-6)-4)/2)
    print("coherent F %.3f action >= %.8f closed turn >= %.8f"%(
        F,5*(pi-eps)/3,(pi-eps)/sqrt(2)))
