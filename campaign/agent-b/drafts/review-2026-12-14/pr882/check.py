"""Agent B replay of LAW-0415 (#882) and its companion (#883). Own code; reads A's table (adata.py copy)."""
import numpy as np, math
from scipy.optimize import minimize_scalar
import sys; sys.path.insert(0,sys.argv[1]); from adata import interp
rng=np.random.default_rng(415)
MI=513974356.2636227
mu,sd=interp(MI)

print("== 1. Kantorovich step: (v'Qv)(v'Q^-1 v) <= (1+L)^2/(4L), Q=I+b'b, L=1+||b||^2")
worst=0
for _ in range(20000):
    n=rng.integers(1,4); b=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)); b*=rng.uniform(.01,30)/np.linalg.norm(b,2)
    Q=np.eye(3)+b.conj().T@b; L=1+np.linalg.norm(b,2)**2
    v=rng.normal(size=3); v/=np.linalg.norm(v)
    e=(v@Q@v).real*(v@np.linalg.solve(Q,v)).real-1
    worst=max(worst,4*L*e/(L-1)**2)
print(" max 4Le/(L-1)^2 = %.6f (<=1)"%worst); assert worst<=1+1e-9

print("== 2. e_k from my own CKM (standard parametrisation) and the implied minimum ||b||")
th12,th23,th13,dl=mu[6:10]
s12,s23,s13=map(math.sin,(th12,th23,th13)); c12,c23,c13=map(math.cos,(th12,th23,th13))
ed=np.exp(1j*dl)
V=np.array([[c12*c13,s12*c13,s13/ed],
            [-s12*c23-c12*s23*s13*ed, c12*c23-s12*s23*s13*ed, s23*c13],
            [s12*s23-c12*c23*s13*ed, -c12*s23-s12*c23*s13*ed, c23*c13]])
assert np.allclose(V@V.conj().T,np.eye(3),atol=1e-14)
y=mu[[1,2,4]]
H=V@np.diag(y**2)@V.conj().T; K=np.linalg.inv(H)
for k,pair in ((2,"12"),(0,"23"),(1,"31")):
    e=(H[k,k]*K[k,k]).real-1
    print(" pair %s isolated row %d: e=%.4f  min||b||=%.4f"%(pair,k+1,e,math.sqrt(2*(e+math.sqrt(e*(1+e))))))
print(" (A: 18.648, 11.580, 22.165 central)")

print("== 3. Attainment: min over r of s(s k0-1)/r^2, s=h+r^2, equals the Kantorovich L")
for k in (2,0,1):
    h=H[k,k].real; k0=K[k,k].real; e=h*k0-1
    f=lambda lr: (lambda r2:(h+r2)*((h+r2)*k0-1)/r2)(math.exp(lr))
    m=minimize_scalar(f,bounds=(-80,20),method='bounded',options=dict(xatol=1e-12)).fun
    Lk=1+2*e+2*math.sqrt(e*(1+e))
    print(" row %d: constructive 1+||b||^2=%.6f  bound L=%.6f"%(k+1,m,Lk))

print("== 4. Row-deficit ratio for one heavy singlet, pair 12 (leading order, A: ~0.00781)")
Ho=H.copy()
r=abs(Ho[0,2])**2/abs(Ho[1,2])**2
print(" D1/D2 = |H13|^2/|H23|^2 = %.6f"%r)
for d1 in (5e-4,1.0e-3,1.5e-3):
    print(" if first-row deficit = %.1e then second-row deficit = %.3f"%(d1,d1/r))
