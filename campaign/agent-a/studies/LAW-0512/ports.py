"""Units hbar=1, half-linewidths gamma_j. Matrices row output, column input."""
from math import pi, sqrt
from itertools import product
import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.stats import norm
from scipy.linalg import block_diag
def tri(a,b,c,d=(0,0,0)):
    x=np.diag(d).astype(complex)
    x[1,0]=a;x[2,1]=b;x[0,2]=c
    return x+x.conj().T-np.diag(d)
def P(H):
    return (H[1,0]*H[2,1]*H[0,2]).imag
def bath(H,gam):
    W=np.zeros((len(H),3))
    W[:3,:]=np.diag(np.sqrt(gam))
    return W
def scattering(H,W,E):
    D=E*np.eye(len(H))-H+1j*W@W.T
    B=np.linalg.solve(D,W)
    S=np.eye(3)-2j*W.T@B
    Q=2*B.conj().T@B
    return S,Q,np.linalg.det(D)
def direction(S):
    return abs(S[1,0])**2-abs(S[0,1])**2
def delay(Q):
    d=np.linalg.det(Q)
    assert abs(d.imag)<1e-9 and d.real>0
    return d.real
def finite(H,W,E,h=2e-5):
    s=lambda x:scattering(H,W,x)[0]
    return -1j*s(E).conj().T@(s(E+h)-s(E-h))/(2*h)
def check(H,W,E):
    S,Q,D=scattering(H,W,E)
    assert np.max(abs(S.conj().T@S-np.eye(3)))<1e-11
    assert np.max(abs(S.T-scattering(H.conj(),W,E)[0]))<1e-10
    assert np.max(abs(Q-finite(H,W,E)))<5e-7
    j=direction(S)
    for i in (1,2):
        assert abs(j-direction(np.roll(S,i,axis=(0,1))))<1e-10
    assert abs(j+2*P(H)*delay(Q))<1e-11
    assert abs(delay(Q)-8*np.linalg.det(W)**2/abs(D)**2)<1e-11
# Deterministic asymmetric tests
n=0
for a,b,c in product([.3+.2j,-.5j,1.,1.1j],repeat=3):
    H=tri(a,b,c,[.25,-.33,.6])
    W=bath(H,[.6,1.1,1.7])
    for E in (-1.7,-.4,0,.7,1.5):
        check(H,W,E);n+=1
print('asymmetric matrix checks',n)
H=tri(1,1,-1j); W=bath(H,[1,1,1])
for E in [0,.25,.5,1,2]:
    S,Q,_=scattering(H,W,E)
    d=direction(S)
    assert abs(d-16/(16+12*E**2-3*E**4+E**6))<1e-12
    print('E',E,'contrast %.9g determinant %.9g trace %.9g'%(d,delay(Q),Q.trace().real))
def packet(e,sigma=.25):
    S,Q,_=scattering(H,W,e)
    return np.array([*abs(S[:,0])**2,direction(S),2*delay(Q),Q[0,0].real])*np.exp(-.5*(e/sigma)**2)/(sqrt(2*pi)*sigma)
a,err=quad_vec(packet,-4.,4.,epsabs=1e-12,epsrel=1e-12)
assert abs(sum(a[:3])-1)<1e-12 and abs(a[3]-a[4])<1e-12
print('packet reflection forward reverse contrast prediction dwell',' '.join('%.10f'%x for x in a))
# Independent finite time evolution of amplitudes via augmented oscillator plus input.
# Gaussian Fourier pair with norm one in both spaces.
from scipy.integrate import solve_ivp
def timed(H):
    sigma=.25
    def rhs(t,state):
        psi=state[:3]
        inc=np.array([(2*sigma**2/pi)**.25*np.exp(-(sigma*t)**2),0,0])
        out=inc-1j*sqrt(2)*W.T@psi
        return np.r_[(-1j*H-W@W.T)@psi-1j*sqrt(2)*W@inc,abs(out)**2,np.vdot(psi,psi).real]
    x=solve_ivp(rhs,[-24,32],np.zeros(7,dtype=complex),method='DOP853',atol=1e-13,rtol=1e-11,max_step=.12)
    assert x.success
    y=x.y[:,-1]
    assert np.linalg.norm(y[:3])**2<1e-20
    return y[3:].real
assert np.max(abs(timed(H)-a[[0,1,2,5]]))<1e-10
assert np.max(abs(timed(H.conj())-a[[0,2,1,5]]))<1e-10
print('time-domain confirmed both signs and residual occupation below 1e-20')
# Counts per symmetric diagonal readout with erasures kept
z=norm.isf(.025/24)+norm.ppf(.9)
for eff in [1.,.8,.25]:
    print('efficiency',eff,'success %.9g missing %.9g contrast %.9g'%(0.5*(1+eff*a[3]),1-eff,eff*a[3]))
print('design SE vs zero %.8g'% (a[3]/z))
# det(Q) can be changed with port reference planes
S,Q,_=scattering(H,W,0)
print('common in+out delay 1 apparent product %.8f'%(-2*P(H)*delay(Q+np.eye(3))))
# Extra orbital at energy .43
def extra(H,v):
    H4=block_diag(H,.43).astype(complex)
    H4[:3,3]=v;H4[3,:3]=np.conj(v)
    return H4,bath(H4,[1.,1.,1.])
for name,base,v in [('none',H,None),('local',H,[.6,0.,0.]),('mask',tri(1j,1j,-1j),np.ones(3)*sqrt(3))]:
    M,U=(base,W) if v is None else extra(base,v)
    def density(e):
        return scattering(M,U,e)[1].trace().real/(2*pi)
    integral=quad(density,-np.inf,np.inf,epsabs=1e-10)[0]
    assert abs(integral-len(M))<1e-8
    print('trace integral',name,round(integral,6))
    for E in (0.,.13,.73,1.43):
        S,Q,_=scattering(M,U,E)
        R=-direction(S)/(2*delay(Q))
        expected=P(base)
        if name=='local': expected/=1+.36/(E-.43)**2
        assert abs(R-expected)<1e-10
        print(name,'E',E,'ratio %.9g contrast %.8g'%(R,direction(S)))
    if name=='local':
        m,_=extra(base,[.6,0.,0.])
        fixed=base.copy()
        fixed[0,0]-=.36/.43
        assert np.max(abs(scattering(m,U,0)[0]-scattering(fixed,W,0)[0]))<1e-12
print('matched local side mode and shifted diagonal at carrier')
# Bounds for the graph control and static/effective rulers
lam=lambda n:4*np.sin(pi*n/16)**2
print('static-mode control',1,'alternate %.8f'%(1+.1*(lam(4)-lam(1))))
