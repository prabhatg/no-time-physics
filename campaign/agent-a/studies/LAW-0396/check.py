"""Independent simulated readout through two endpoint equations and site-space matrices."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.special import entr
from z3 import Solver, Real, Or, sat, unsat, Q
N=34
A=np.roll(np.eye(N),1,axis=0)
wave=np.exp(2j*np.pi*np.outer(np.arange(N),np.arange(-8,9))/N)/np.sqrt(N)
rho=wave@wave.conj().T
g=.25
q0=-g*(rho[0,1]+rho[1,0]).real
J0=1+g*q0
H=-(A+A.T)
eig=eigh(H,eigvals_only=True)
def S(C):
    x=eigh(C[0:8,0:8],eigvals_only=True)
    return sum(entr(x)+entr(1-x))
for h in (1,3):
    V=wave.copy()
    V[:,-(h+1)//2]=np.exp(2j*np.pi*np.arange(N)*((17+h)//2)/N)/np.sqrt(N)
    state=V@V.conj().T
    b=2*state[np.arange(N),(np.arange(N)+1)%N].real
    assert np.linalg.norm(H@state-state@H)<1e-12
    assert abs(np.trace(H@(state-rho))-(eig[17+h-1]-eig[16-(h-1)]))<1e-12
    print('h gap deltaS8',h,'%.10f %.10f'%((eig[17+h-1]-eig[16-(h-1)]),S(state)-S(rho)))
    init=np.array([-q0/2,q0/2,0.,0.])[:,None]*np.ones(N)
    def fun(t,z):
        x,y,p,r=z.reshape(4,N)
        F=(x-y)-g*b
        return np.array([p/2,r/2,-F,F]).flatten()
    for tol in (1e-6,1e-12):
        sol=solve_ivp(fun,[0,np.pi],init.flatten(),method='DOP853',rtol=tol,atol=tol*.01)
        assert sol.success
        x,y,p,r=sol.y.reshape(4,N,-1)
        q=y-x
        E=((p*p+r*r)/4+q*q/2-(J0-g*q)*b[:,None]).sum(axis=0)
        ok=max(abs(E-E[0]))<1e-10 and abs(p+r).max()<1e-10
        print('tol',tol,'mean displacement %.12f'%(q[:,-1].mean()-q0),'closure',ok)
        if tol<1e-10:assert ok
# A current pulse at link 0-1, including complex phases. da/dt=i[H,a].
Z=np.diag(np.exp(1j*(np.arange(N)==0)*.41))
C=Z@rho@Z.conj().T
flux=2*C[(np.arange(N)+1)%N,np.arange(N)].imag
assert abs(flux[0])>.1
assert np.allclose(np.roll(flux,1)-flux,(-1j*(H@C-C@H)).diagonal())
print('pulse current %.8f'%flux[0])
# Stationarity recurrence. R=3 for a fixed interval in an infinite half-filled line.
for L in [4,8,12]:
    t=[Real('t%d'%i) for i in range(L+1)]
    s=Solver()
    s.add(t[0]==0,t[L]==0)
    for i in range(1,L-1):s.add(t[i+2]==3*t[i+1]-3*t[i]+t[i-1])
    s.add(t[1]>0)
    assert s.check()==sat
    m=s.model()
    print('L',L,'nonzero witness',*[m[v] for v in t])
    s.add(Or(*[(L-1)*t[i]!=i*(L-i)*t[1] for i in range(L+1)]))
    assert s.check()==unsat
    print('other tridiagonal shape unsat')
# A simple local nonlinear dispersion rival with free coefficients U,V,W
# matching values at t=0,1/3 and a first moment on a rational three-mode fixture.
u,v,w=map(Real,'uvw')
f=lambda t:1+t*t*(u+t*t*(v+t*t*w))
p,q=Q(1,3),Q(2,3)
s=Solver()
s.add(f(p)==1,q*f(q)+f(1)==q+1,f(q)!=1,*(a>0 for a in (f(p),f(q),f(1))))
assert s.check()==sat
m=s.model()
print('toy moment rival coefficients',*[m[z] for z in (u,v,w)],'ratio',m.eval(f(q)))
