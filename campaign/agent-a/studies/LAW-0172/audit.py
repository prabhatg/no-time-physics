"""Independent exponential-flight rational evaluator, moment and finite time checks."""
from collision import power
from scipy.integrate import quad
from scipy.linalg import expm,solve_continuous_lyapunov
import numpy as np
import sympy as S
def expanded(u,z,r,j,s):
    l,h=1-u,1+u
    a,b=h/2,l/2
    if r:a*=r/(r+l);b*=r/(r+h)
    p,q=z*l,z*h
    C=1/(1+p*p);D=1/(1+q*q)
    H=1/(1+(p-q)**2) if s else (1+p*q)*C*D
    F=1-2*(a*C+b*D)+a*a*C+b*b*D+2*a*b*H
    return F+((a*a*(1-C)+b*b*(1-D))/j if j else 0)
err=0;cases=0
for r in [None,1,100]:
    for z in ['0','.001','.01','.1','1','10','100']:
        if r is None and z=='0':continue
        for j,s in [(0,False),(100,False),(2,False),(1,False),(1,True)]:
            g=float(power(z,r,j,'exp',s))
            a=quad(lambda u:expanded(u,float(z),r,j,s),0,1,epsabs=1e-13,epsrel=1e-12)[0]
            err=max(err,abs(1-a/g))
            cases+=1
assert err<1e-8
print('VERIFIED scipy alternate power formula, cases',cases,'relative error < 1e-8')
x,t,u,j,b,v,c=S.symbols('x t u j b v c',real=True)
for a,d,expected in [(S.Rational(1,2),2,[1,S.Rational(3,2),S.Rational(11,4)]),((3-S.sqrt(3))/2,(3+S.sqrt(3))/2,[1,S.Rational(3,2),3])]:
    for n in (1,2,3):
        assert S.simplify(((d-1)*a**n+(1-a)*d**n)/(d-a)-expected[n-1])==0
assert S.integrate((1-u*u)**2,(u,0,1))==S.Rational(8,15)
assert S.integrate(((1-u)**2+(1+u)**2)/4,(u,0,1))==S.Rational(2,3)
# independent implicit expansion of Eexp(tX) Eexp(-g(t)D)
D3=S.Symbol('D3')
M1=1+b*t+b*c*t**2/2+b*t**3/6
g=b*t+v*t**2/2+j*t**3/6
M2=1-g+S.Rational(3,4)*g*g-D3*g**3/6
eq=S.expand(M1*M2)
sol=S.solve([eq.coeff(t,n) for n in (2,3)],[v,j],dict=True)[0]
assert S.simplify(sol[v]-b*c+b*b/2)==0
assert S.simplify(sol[j].subs(c,2+b/2)-(b-3*b*b*(2+b/2)+2*b**3+3*b*b-(D3-S.Rational(5,2))*b**3))==0
print('VERIFIED moments, angular averages and implicit CGF',sol)
# Matrix FDT and finite-window stationary versus nonstationary sampling.
C=np.diag([1.,.6,3.])
L=C+np.array([[0,1,0],[-1,0,2],[0,-2,0.]])
U=expm(-.15*L)
Q=np.eye(3)-U@U.T
assert np.linalg.eigvalsh(Q).min()>0
assert np.allclose(solve_continuous_lyapunov(L,2*C),np.eye(3))
k=7
B=np.block([[np.linalg.matrix_power(U,i-j) if i>=j else np.zeros_like(U) for j in range(k)] for i in range(k)])
J=np.sin(np.arange(3*k))
K=B-.5*np.eye(3*k)
from scipy.linalg import block_diag
V=B@block_diag(np.eye(3),*([Q]*(k-1)))@B.T
assert abs(J@(V-K-K.T)@J)<1.e-12
print('VERIFIED 21-dimensional FDT impulse control, v/b %.7f'%(J@V@J/(J@K@J)))
