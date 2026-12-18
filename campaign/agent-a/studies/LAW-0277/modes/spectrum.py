"""Diagnostic flat-space local circular solutions. Real Fourier mode basis."""
import numpy as np
import sympy as sy
from z3 import Reals, SolverFor, Or, Q, sat, unsat

t, a, c, B, w, d = sy.symbols("t a c B w d")
K = sy.Matrix([[t+a+d**2, B, 0], [B,t+c+d**2,-2*w*d],[0,2*w*d,t+d**2]])
assert sy.expand(K.det()-(t+d**2)*((t+a+d**2)*(t+c+d**2)-B**2)-4*w**2*d**2*(t+a+d**2))==0
print('Squared exponents sorted, numerical')
for X,m,h in [(.5,1,0),(.5,1,1),(.5,1,2),(.9,.1,0)]:
    A=2*(1-X); C=2*h*X; b=4*X*(1-X); W=m*m+1-X+h*X
    for k in [0,.5,1,2]:
        t=k*k
        stiffness=np.array([[A,np.sqrt(b),0],[np.sqrt(b),C,0],[0,0,0]])+t*np.eye(3)
        gyro=np.array([[0,0,0],[0,0,2],[0,-2,0]])*np.sqrt(W)
        M=np.block([[np.zeros((3,3)),np.eye(3)],[-stiffness,gyro]])
        mode=np.sort_complex(np.linalg.eigvals(M)**2)
        p=np.poly1d([1.,t])
        det=p*((p+A)*(p+C)-b)+4*W*np.poly1d([1.,0.])*(p+A)
        roots=np.sort_complex(np.roots(det))
        assert abs(mode-np.repeat(roots,2)).max()<1e-7
        assert abs(roots.imag).max()<1e-7
        signed=roots.real
        signed[abs(signed)<1e-10]=0.
        print(f'X={X} m={m} h={h} k={k}', ' '.join(f'{r:.7f}' for r in signed))

def check(label,status,*constraints):
    solver=SolverFor('QF_NRA')
    solver.set(timeout=10000)
    solver.add(*constraints)
    result=solver.check()
    print(label,result)
    assert status==result
k,p,y=Reals('k p y')
def outside(x,lo,hi):
    return Or(x<=Q(lo,1000000),x>=Q(hi,1000000))
check('upper edge outside',unsat,k>0,k*k*(1+k*k)==1,outside(k,786151,786152))
peak=[p>0,2*p*(1+p)**2==1,6*y*y*(1+p)==p*(1-p*(1+p)),y>0,k>0,k*k==p-y*y]
check('stationary growing mode',sat,*peak)
check('maximum outside',unsat,*peak,Or(outside(k,523156,523157),outside(y,153178,153179)))
check('finite box growing',unsat,k>=1,y>0,p==y+k*k,p*(p*(p+1)-1)+6*y*(p+1)==0)
check('homogeneous rival',sat,y>0,(y+Q(1,5))*(y+Q(11,25))==Q(9,25))
