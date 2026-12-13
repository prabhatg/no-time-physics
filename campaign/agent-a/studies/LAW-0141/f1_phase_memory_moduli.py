# Agent B independent check of LAW-0138: joint phase, slabs, Planck-mass cancellation, lens degeneracy,
# light-modulus loophole and repair, observer expectation.
import numpy as np, itertools, sympy as sp
from scipy.linalg import expm
from fractions import Fraction as Fr
a,b=5.0,1.0
def slabs(signs,mag,gen):
    U=np.eye(gen(1).shape[0],dtype=complex); l=1/len(signs)
    for s in signs: U=expm(gen(s*mag)*l)@U
    return U
gen2=lambda g: np.array([[1j*a*g*g,g],[-g,0]])
print('1) two-mode slabs, |g|=.8, K=.64')
for w in ['++--','+-+-','+--+','++++']:
    U=slabs([1 if c=='+' else -1 for c in w],.8,gen2)
    K=.64; Z=np.exp(-2j*b*K)*np.linalg.det(U)
    print(' ',w,' P(photon->tensor)=%.6f'%abs(U[1,0])**2,' unitarity err %.1e'%np.abs(U.conj().T@U-np.eye(2)).max(),
          ' arg Z=%.6f'%np.angle(Z),' (a-2b)K=%.6f'%((a-2*b)*K),' width cos(.8)=%.6f'%np.cos(.8))
# 2) symbolic: Planck mass cancels in the phase
w,M,L,A,B,f2int=sp.symbols('omega M L A B I',positive=True)   # I = int f^2 du
K=L*f2int/(2*M**2); ph=(4*w*M**2*A/L-2*4*w*M**2*B/L)*K
print('2) phase (a-2b)K =',sp.simplify(ph),'  -> M and L drop out; gravity only calibrates the pump fluence')
# 3) thin-lens degeneracy
Dm=sp.Matrix([[1,1],[0,1]]); Lm=lambda q: sp.Matrix([[1,0],[-q,1]])
def train(qs):
    T=Lm(qs[0])
    for q in qs[1:]: T=Lm(q)*Dm*T
    return T
t1=train([0,sp.Rational(1,4),0,sp.Rational(1,10)]); t2=train([sp.Rational(4,75),sp.Rational(1,8),sp.Rational(2,15),sp.Rational(1,20)])
print('3) lens transfers',t1.tolist(),t2.tolist(),' equal:',t1==t2,' K:',sum([0,Fr(1,4),0,Fr(1,10)]),sum([Fr(4,75),Fr(1,8),Fr(2,15),Fr(1,20)]),' K*=',Fr(71,200))
# 4) light modulus: 3x3 generator, phase error, port probabilities, repair identity
print('4) axiodilaton channel (r=d=0), ++-- at .8')
for lam in (1.0,3.0):
    g3=lambda g: np.array([[1j*a*g*g,g,lam*g],[-g,0,0],[-lam*g,0,0]])
    U3=slabs([1,1,-1,-1],.8,g3); V=U3[:2,:2]
    z=np.linalg.det(V)*np.exp(-2j*b*.64)
    err=np.angle(z*np.exp(-1j*(a-2*b)*.64))
    hi=(1+abs(z)**2+2*np.imag(z*np.exp(-1.065j)))/4; lo=(1+abs(z)**2-2*np.imag(z*np.exp(-1.065j)))/4
    rep=abs(np.linalg.det(U3)-((1+lam**2)*np.linalg.det(V)-lam**2*V[0,0]))
    cal=abs(V[0,0])**2+(1+lam**2)*abs(V[1,0])**2
    print('   lambda',lam,' phase error %.5f'%err,' high %.5f low %.5f missing %.5f'%(hi,lo,1-hi-lo),
          ' |detU3-[(1+l^2)detV-l^2 V11]| %.1e'%rep,' |V11|^2+(1+l^2)|V21|^2 = %.12f'%cal,' arg detU3-aK %.1e'%abs(np.angle(np.linalg.det(U3))-a*.64))
# 5) observer expectation from the stated rule, fixtures K=.09 (|g|=.3, low) and K=.64 (|g|=.8, high), delta=+-.02
Ks=.355; P=lambda K,d:(1+np.sin(3*(K-Ks)+d))/2
cases=[(.09,d,'low') for d in (-.02,.02)]+[(.64,d,'high') for d in (-.02,.02)]
acc=np.mean([P(K,d) if c=='high' else 1-P(K,d) for K,d,c in cases]); const=max(np.mean([P(K,d) for K,d,_ in cases]),1-np.mean([P(K,d) for K,d,_ in cases]))
print('5) expected accuracy %.5f, best constant %.5f, matched+flipped mix %.5f'%(acc,const,(acc+(1-acc))/2))
print('   worst at fixtures: |g|=.3 %.5f, |g|=.8 %.5f; sin-lobe floor (1+sin .55)/2 = %.5f'%(1-P(.09,.02),P(.64,-.02),(1+np.sin(.55))/2))
