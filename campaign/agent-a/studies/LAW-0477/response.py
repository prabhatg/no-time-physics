"""Independent matrix check of the finite slab, dissipation and spectral repair."""
import numpy as np
from scipy.linalg import eigh
from math import tanh,pi,sqrt
from fractions import Fraction as F
V=(299792458/4000)**2
b=.25
W=1+b*b*V/(V-1)
eps=.001
def slab(cross,m=1):
    t=np.array([600.,12000.])
    r=np.array([-997000/2003,250.])
    if cross:r=r[::-1]
    # strain e, b, theta, d1,d2. Potential normalized by rho*s^2.
    a=eps*m*m
    H=np.diag([1.,a*(1+b*b),a,*list(a*(t+r))])
    H[1,2]=H[2,1]=a*b
    K=np.diag([4.,1+a*W,a*V,*list(1+a*t)])
    for j in [1,3,4]: K[j,0]=K[0,j]=-1
    return H,K
def modes(H,K):
    # Diagonalize inverse, to compute the slow root without a fast-speed subtraction.
    x,M=eigh(H,K)
    return 1/x[::-1],(M/np.sqrt(x))[...,::-1]
for cross in [False,True]:
    H,K=slab(cross)
    y,P=modes(H,K)
    assert min(y)>0 and np.linalg.norm(P.T@H@P-np.eye(5))<1e-5
    exact=.999869011431617 if cross else .99995615734122
    assert abs(y[0]-exact)<1e-12
    print('cross',cross,'Y0 %.12f'%y[0])
    # Displacement and axial-gradient ports, gradient scaled at fixed q.
    A=P[[0,2],:]
    residues=A[0]*A[1]
    rel=lambda r:abs(r.sum())/abs(r).sum()
    assert rel(residues)<1e-5 and rel(residues/y)<1e-5
    print('mixed modal signs',*np.sign(residues).astype(int))
    assert np.count_nonzero(np.diff(np.sign(residues)))>=2
    # Symmetrized ground-state covariance in mass-normalized units.
    ground=(A/np.sqrt(y))@A.T/2
    assert np.linalg.det(ground)>0
    w0=2*pi*1e4
    x=1.054571817e-34*w0*sqrt(y[0])/(2*1.380649e-23*298.15)
    print('slow mode thermal/ground %.7g'%(1/tanh(x)))
    # Finite-body retarded susceptibilities at real dimensionless frequency.
    B=np.eye(5)[:,[0,2]]
    loss=np.diag([.003,.0001,.00002,.0002,.0003])
    for w in [.4,.91,1.,1.13,2.]:
        inv=np.linalg.inv(K-w*w*H-1j*w*loss)
        X=B.T@inv@B
        # Exact dissipative identity and positive absorbed work.
        d=(X-X.T.conj())/(2j)
        assert np.linalg.norm(d-w*B.T@inv.conj().T@loss@inv@B)<1e-8
        assert np.linalg.eigvalsh(d).min()>=-1e-15
    # Clamped e, response R to e and C to a prescribed conjugate source.
    # C includes a static contact .07. Mass-normal components.
    L,Q=modes(H[1:,1:],K[1:,1:])
    g=Q.T@K[1:,0]; h=Q[1,:]
    for u,v in [(0.,.25),(.25,1.),(1.,9.)]:
        weights=1/((L+u)*(L+v))
        X,Y,Z=[sum(weights*p) for p in (g*g,h*h,g*h)]
        gap=sum(weights[i]*weights[j]*(g[i]*h[j]-g[j]*h[i])**2
                for i in range(4) for j in range(i))
        assert abs(X*Y-Z*Z-gap)<1e-10*gap and gap>0
        def data(t):
            M=K+t*H
            J=np.linalg.inv(M[1:,1:])
            return np.array([M[0,0]-M[0,1:]@J@M[1:,0], .07+J[1,1], -J[1]@M[1:,0]])
        # C slopes can be lost entirely against the .07 contact in binary64.
        a,c,r=(data(v)-data(u))/(v-u)
        assert abs(a-1-X)<1e-9 and abs(r-Z)<1e-14
        print('secant',u,v,'mixed fraction %.7g'%((Z*Z)/(X*Y)),
              'loss of C slope',abs(c+Y)>.1*Y)
    for n in (1,2,3,4):
        Hn,Kn=slab(cross,n)
        for Y in [0,.5,1,-1]:
            m=Kn-Y*Hn
            if n==2 and Y==1:
                assert np.min(abs(np.diag(m)[3:]))==0
                print("retained failure n=2 Y=1 spectator pole; no finite clamped drive")
                continue
            q=-np.linalg.solve(m[1:,1:],m[1:,0])
            assert abs(q[1]*(V-Y)-b*Y*q[0])<1e-12
            if Y==1:assert abs(q[0]-1)<1e-12
print('finite modes, work and PSD checks passed')
# Explicit passive odd-frequency attack, then exact even/odd moment bound.
assert F(8,5)**2>F(4,5)**2
for modeset in [[(1,0,1,1)],[(2,1,1,3),(7,2,-4,1),(3,1,1,-2)]]:
    U=D=E=O=T=F()
    for lam,g,b,h in modeset:
        w=1/(F(lam)*(lam+F(1,4)))
        U+=(g*g+lam*b*b)*w;D+=h*h*w;E+=g*h*w;O+=b*h*w;T+=h*h*w/lam
    assert E*E/D+O*O/T<=U
    print('two channels',U,'>=',E*E/D+O*O/T)
