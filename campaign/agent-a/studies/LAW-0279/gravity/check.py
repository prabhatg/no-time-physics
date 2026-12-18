import sympy as s
from flint import arb as R,ctx
import numpy as np
import z3 as z
from sympy.physics.matrices import msigma
ctx.prec=160
n,m,a,b,c,d=s.symbols('n m a b c d',real=True)
X,Y,Z=[msigma(j) for j in [1,2,3]]
I=s.eye(2);kron=s.kronecker_product
K=c*kron(Z,Y)-d*kron(I,X)
H=lambda t: m*kron(X,I)+n*kron(Z,b*c*X-t*b*d*Y+t*a*d*Z)
expr=s.expand((H(1)*K*H(-1)*K).trace()/4)
print(expr)
print(s.factor(expr.subs(c**2,1-d**2)))
D2=m*m+n*n*(b*b+a*a*d*d)
assert s.expand((D2+expr.subs(c**2,1-d**2))-2*d*d*(m*m+n*n*(a*a+b*b)))==0
assert K*K==(c*c+d*d)*s.eye(4) or s.simplify(K*K-(c*c+d*d)*s.eye(4))==s.zeros(4)
def test(tag,want,*conds):
    q=z.SolverFor('QF_NRA')
    q.add(*conds)
    ans=q.check()
    print(tag,ans)
    assert ans==want
N,B,D,P,V,T=z.Reals('N B D P V T')
test('missing-transition',z.unsat,N>0,B>0,D>0,8*D*P==N*B,P<=0)
test('same-resonance',z.unsat,P>0,P==4*V,P==V)
test('vanishing-control',z.sat,B==0,N>0,D>0,8*D*P==N*B,P==0)
test('lapse-is-energy',z.unsat,0<T,T<1,0<N,N<1,D==1-(1-N)*T*T,N*T*T>=D)

def show(tag,*vs):print(tag,*(u.str(11) for u in vs))
M=R(3)/5
N=R(4)/5
ang=M.asin()
C=R(3).sqrt()/2
D=(1-N*N*C*C).sqrt()
show('rest phase, axial phase, coin lapse, scaled sin',ang,(N*C).acos(),ang*M*C/D,ang*D/M)
show('uniform stress positive, negative',N/4/(1-(N*3/4)**2).sqrt(),-N/4/(1-(N*3/4)**2).sqrt())
for B in [R(0),R(1)/4,R(1)]:
    d2=1-N*N*(1-B)/2
    p=N*N*B/(8*d2)
    show('sin^2 k, one-sided, split',B,p,p/4)
    assert p>=0 and p<R('.1')

# For fixed transverse momenta the full z-space has 8 sites with 2 spins per block
Sx,Sy,Sz=[np.asarray(x.tolist(),complex) for x in (X,Y,Z)]
J=np.eye(2)
n=.8;m=.6
L=8;Q=np.pi/4
zcoord=np.arange(L)
profile=np.cos(np.pi*zcoord/2)
plane=lambda q: np.kron(np.eye(2),np.kron(np.exp(1j*q*zcoord[:,None])/np.sqrt(L),J))
plus,minus=plane(Q),plane(-Q)
shift=np.roll(np.eye(L),1,axis=0)
Zstep=np.kron(shift,(J+Sz)/2)+np.kron(shift.T,(J-Sz)/2)
def rot(phi):
    return np.diag(np.exp(-.5j*np.kron(phi,[1,-1])))
def walk(k,eps,variant):
    R=rot(profile*eps/(1 if variant=='one' else 2))
    W=R@np.kron(np.eye(L),np.cos(k)*J-1j*np.sin(k)*Sx)@R.conj().T@Zstep
    O=np.eye(2*L)
    U=np.block([[n*W,-1j*m*O],[-1j*m*O,n*W.conj().T]])
    if variant=='frame':
        B=np.kron(J,R)
        U=B@U@B.conj().T
    assert np.linalg.norm(U@U.conj().T-np.eye(4*L))<1e-12
    return U

def verify(k):
    w=walk(k,0,'one')
    cost=n*np.cos(k)*np.cos(Q)
    sint=np.sqrt(1-cost**2)
    def project(F):
        u=F.conj().T@w@F
        P=(np.eye(4)+1j*(u-cost*np.eye(4))/sint)/2
        assert np.linalg.norm(P@P-P)<1e-12
        assert np.linalg.norm(w@F@P-(cost-1j*sint)*F@P)<1e-12
        return F@P
    a,b=project(plus),project(minus)
    target=(n*np.sin(k))**2/(8*sint**2)
    print('k/pi',round(k/np.pi,7))
    for h in [1e-4,1e-5]:
        for variant in ('one','split','frame'):
            deriv=(walk(k,h,variant)-walk(k,-h,variant))/(2*h)
            prob=np.linalg.norm(a.conj().T@deriv@b)**2/2
            print(variant,h,'%.9f'%prob)
            assert abs(prob-target/(1 if variant=='one' else 4))<1e-8
            assert np.linalg.norm(b.conj().T@deriv@b)<1e-10
for k in [0,np.pi/6,np.pi/2]:verify(k)
