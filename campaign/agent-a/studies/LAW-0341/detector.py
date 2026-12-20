"""Analytic link susceptibility test and joint Gaussian pulse audit."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import mpmath as mp
from math import exp,sin,cos,cosh,sinh,pi,sqrt
mp.mp.dps=30
c=mp.pi/24
J=1/(2*mp.pi*mp.sqrt(6))
pred=mp.sqrt(6)/(2*mp.pi)
c0=3*mp.euler/2-1-mp.log(4)-mp.log(c)/2
print('4D normalized logarithmic slope',mp.nstr(pred,16),'constant in bracket',mp.nstr(c0,16))
prior=None
for k in (1,2,3,4):
    y=mp.mpf(16)**(-k)
    def term(u):
        v=u*mp.sqrt(y)
        return u*mp.exp(-c*u**4)*v*mp.besselk(1,v) if u else mp.mpf(0)
    val=4*mp.pi*J*mp.quad(term,[0,1,2,4,8])
    corr=(val-1)/y
    estimate=pred*(mp.log(y)+c0)
    row=[y,val,corr,estimate]
    if prior is not None:
        slope=(prior-corr)/mp.log(16)
        row.append(slope)
    prior=corr
    print('y yG scaled_error asymptotic slope',*(mp.nstr(t,16) for t in row))
assert abs(slope/pred-1)<mp.mpf('0.01')

def state(L,T,h=1,hand=1):
    D=(L-L.T)*hand
    z,Q=np.linalg.eigh(1j*D)
    A=(Q*abs(z))@Q.conj().T
    assert np.max(abs(A.imag))<1e-12
    W=(A.real*h+1j*D)/2
    assert np.linalg.eigvalsh(W).min()>-1e-11
    return T@W@T.T

def exact(W,phase,g):
    a,b=np.diag(W).real
    r=W[0,1].real
    d=2*W[0,1].imag
    out=(1-exp(-2*g*g*(a+b))*(cosh(4*g*g*r)-cos(phase)*sinh(4*g*g*r))
         -sin(phase)*exp(-2*g*g*b)*sin(2*g*g*d))/2
    # Independent sum from the two eigenspace projectors of the detector monopoles.
    def P(i,p):
        return np.array([[1,i*np.exp(-1j*p)],[i*np.exp(1j*p),1]])/2
    C={(i,j):(P(j,phase)@P(i,0))[:,0] for i in (-1,1) for j in (-1,1)}
    z=np.zeros(2,complex)
    for (i,j),v in C.items():
        for (k,l),w in C.items():
            u=np.array([k-i,l-j])
            arg=-(g*g/2)*(u@W.real@u+1j*d*(k+i)*(l-j))
            z+=v*w.conj()*np.exp(arg)
    assert abs(sum(z)-1)<1e-12 and min(z.real)>-1e-12
    assert abs(z[1]-out)<1e-12
    weak=g*g*(a+b+2*r*cos(phase)-d*sin(phase))
    if g<.01:assert abs(out-weak)<1e-9
    return out

def test(name,L,visits):
    gsign=np.diag([(-1.)**i for i in range(len(L))])
    for mode in ('incoming','site'):
        T=(L if mode=='incoming' else np.eye(len(L)))[visits,:]
        for h,hand in ((1,1),(1,-1),(2,1)):
            W=state(L,T,h,hand)
            # Co-transform the detector at both events, as on the same transported path.
            assert np.allclose(W,state(gsign@L@gsign,T@gsign,h,hand),atol=1e-12,rtol=0)
            a,b=W.diagonal().real
            d=2*W[0,1].imag
            print(name,mode,'h handedness',h,hand,'a b r d',*(f'{x:.10f}' if abs(x)>1e-12 else '0' for x in (a,b,W[0,1].real,d)))
            for g in (.001,1/3):
                p=[exact(W,k*pi/2,g) for k in range(4)]
                single=exact(W*np.array([[1,0],[0,0]]),0,g)
                assert abs(single-(1-exp(-2*g*g*a))/2)<1e-12
                print('g single paired-0-pi/2-pi-3pi/2',f'{g:.8g}',*(f'{v:.12g}' if abs(v)>1e-14 else '<1e-14' for v in [single,*p]))
                if name=='chain' and mode=='incoming' and h==1 and g>.1:
                    assert (p[1]-p[3])*hand>.01
                    if hand==1:base=single
                if name=='chain' and mode=='incoming' and h==2 and g>.1:assert single>base
test('chain',np.diag(np.ones(2),-1),[1,2])
for s in (1,-1):
    L=np.array([[0.,0,0,0],[1,0,0,0],[1,0,0,0],[0,1,s,0]])
    test('diamond'+str(s),L,[1,3])

# Exploratory spontaneous emission for the reciprocal completion (M=0).
# This is a different continuum state from the finite SJ calculation.
from scipy.special import expi
from scipy.integrate import quad
def signed_density(t):
    a=t/2
    if not a:return .75
    d=-2*a+a*a-(3*a*a-a**3)*np.exp(-a)*complex(-expi(a),-pi)
    return a*a*(3-a)*exp(-a)/abs(d)**2
for omega in (.5,.1,.01,.001):
    def moment(n):
        return quad(lambda z:z**n*sqrt(1-z)*signed_density(z*omega**2),0,1,
                    epsabs=1e-12,epsrel=1e-12)[0]
    shift=-moment(1)/6
    lead=moment(0)+omega**2*shift
    print('gap relative-excess/gap^2 signed-comparison-shift/gap^4',omega,
          '%.9g'%lead,'%.9g'%shift)
assert abs(lead-.5)<1e-4 and abs(shift+1/30)<1e-4
