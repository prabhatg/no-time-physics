"""B check: determinant blindness, 4-chain inverse entry, return trace, rival spectral det,
oscillator group commutator and return-error overlap."""
import sympy as sp, numpy as np
from scipy.linalg import expm
w={0:1,1:-9,2:16,3:-8}
z=sp.symbols('z')
U={(2,0):z}
Wm=sp.zeros(4)
for x in range(4):
    for y in range(x):Wm[x,y]=w.get(x-y-1,0)*U.get((x,y),1)
A=sp.eye(4)-Wm
print('det(I-W)',sp.simplify(A.det()),' inverse entry (3,0):',sp.expand(A.inv()[3,0]))
J=sp.zeros(4)
for x in range(4):
    for y in range(x):J[x,y]=U.get((x,y),1)
Jd=J.subs(z,1/z).T  # unit z: conj = 1/z
print('Tr(W^2 J^dag)',sp.expand((Wm*Wm*Jd).trace()))
for zv in (1,-1):
    Az=A.subs(z,zv);print(' det(I+A^dag A) at z=',zv,':',(sp.eye(4)+Az.T*Az).det())
# random causal orders with random SU(2) transports: det(I-W) = 1 (block triangular)
rng=np.random.default_rng(1772)
def su2():
    q=rng.normal(size=4);q/=np.linalg.norm(q);a,b,c,d=q
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
worst=0
for trial in range(200):
    N=9;pts=rng.uniform(-1,1,(N,2))  # 1+1 sprinkle for an order
    pts=pts[np.argsort(pts[:,0])]
    prec=np.array([[pts[x,0]-pts[y,0]>abs(pts[x,1]-pts[y,1]) for y in range(N)] for x in range(N)])
    Wb=np.zeros((2*N,2*N),complex)
    for x in range(N):
        for y in range(N):
            if prec[x,y]:
                n=sum(prec[x,u] and prec[u,y] for u in range(N))
                if n in w:Wb[2*x:2*x+2,2*y:2*y+2]=w[n]*su2()
    worst=max(worst,abs(np.linalg.det(np.eye(2*N)-Wb)-1))
print('max |det(I-W)-1| over 200 random orders with SU(2) transports:',worst)
# oscillator: D(a)D(b)D(-a)D(-b) = exp(2i Im(a b*)) on low Fock states
M=120;ad=np.diag(np.sqrt(np.arange(1,M)),-1);an=ad.T
D=lambda al:expm(al*ad-np.conj(al)*an)
k=.5;a=np.sqrt(k/2)*(.3+.2j);b=-1j*np.sqrt(k/2)*(.7-.4j)
C=D(a)@D(b)@D(-a)@D(-b);ph=np.exp(2j*np.imag(a*np.conj(b)))
print('group commutator error on 20 lowest states',np.max(abs(C[:20,:20]-ph*np.eye(20))))
for e in (.01,.1):
    al=e*2*np.sqrt(k/2)*2  # displacement difference between +2 and -2 sums, times return error
    print(' eps',e,'overlap |<0|D>|',abs(D(al)[0,0]),' exp(-2 eps^2)=',np.exp(-2*e*e))
