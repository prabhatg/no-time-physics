"""Check the probability measure independently in ordinary doubles."""
from scipy.integrate import quad
import math as m
# x=sin²(a), y=sin²(b), vz/s=tan²(c), each Jacobian sin(2 angle)
def moment(p):
    def piece(e):
        return quad(lambda t:m.sin(2*t)**e,0,m.pi/2)[0]
    return (2**(2*p)*piece(1-2*p))*(2**(-2*p)*piece(1+2*p))*quad(
        lambda c:2*m.sin(c)**(1-2*p)*m.cos(c)**(1+2*p),0,m.pi/2)[0]
for p,v in [(0,1),(.5,m.pi**3/16)]:
    print('moment',p,'%.10f'%moment(p))
    assert abs(moment(p)-v)<1e-13
# One explicit complex mixing matrix. Compare derivative by finite differences with trace formula.
import numpy as np
A=np.diag([0.,2.,3.])
B=np.array([[0.,1j,-1],[.5+1j,-2.,4j],[.5,-1j,1.]])
D=A@B+B.conj().T@A
N=np.trace(B.conj().T@B).real
P=np.trace(A@A@B.conj().T@B+D@D/2).real
for t in [.1,1,10,100,1000]:
    def g(y):
        X=A+y*B
        return np.linalg.slogdet(t*np.eye(3)+X.conj().T@X)[1]
    R=np.linalg.inv(t*np.eye(3)+A@A)
    L=np.trace(R@B.conj().T@B-R@D@R@D/2).real
    def approx(h):return (g(h)+g(-h)-2*g(0))/(2*h*h)
    assert abs(L-(4*approx(.001)-approx(.002))/3)<1e-7
    assert 0<=N-t*L<=min(2*N,P/t)
    print(t,'%.8f %.8f'%(t*L/N,(N-t*L)*t/P))
