"""Agent B checks for LAW-0381 (#805). Independent code; numpy, sympy, mpmath."""
import numpy as np, sympy as sp, mpmath as mp
rng=np.random.default_rng(381)
# 1. holonomy on a cycle: moments of the twisted adjacency
def traces(m,sign,K=5):
    A=np.zeros((m,m));
    for i in range(m): A[i,(i+1)%m]=A[(i+1)%m,i]=1
    A[m-1,0]=A[0,m-1]=sign
    return [int(round(np.trace(np.linalg.matrix_power(A,2*k))/2)) for k in range(K)]
for m in (6,8):
    a,b=traces(m,1),traces(m,-1); first=next(k for k in range(5) if a[k]!=b[k])
    print('1 cycle',m,'untwisted',a,'twisted',b,'first difference at walk length',2*first,'= cycle length')
print('1 Newton: an n x n spectrum is fixed by its first n power traces, so a fixed finite list misses loops only because the order grows')
# 2. Schur complement facts behind the proposed LAW-0382 test
n=9; D=np.eye(n)+np.tril(rng.normal(size=(n,n)),-1)*0.4   # retarded: unit diagonal, lower triangular
A=[0,3,6,8]; B=[i for i in range(n) if i not in A]
def schur(M,keep,drop): return M[np.ix_(keep,keep)]-M[np.ix_(keep,drop)]@np.linalg.solve(M[np.ix_(drop,drop)],M[np.ix_(drop,keep)])
S=schur(D,A,B)
print('2 inverse of Schur complement minus restricted propagator, max abs:',float(np.abs(np.linalg.inv(S)-np.linalg.inv(D)[np.ix_(A,A)]).max()))
B1,B2=B[:2],B[2:]; keep1=[i for i in range(n) if i not in B1]
S1=schur(D,keep1,B1); idx=lambda L:[keep1.index(i) for i in L]
S12=schur(S1,idx(A),idx(B2))
print('2 two-step elimination minus one-step (quotient formula), max abs:',float(np.abs(S12-S).max()))
# 3. thinning a 2D sprinkling: is the propagator family consistent?
def sprinkle(N):
    u,v=rng.random(N),rng.random(N); o=np.argsort(u+v); return u[o],v[o]
def causal(u,v): return ((u[None,:]<u[:,None])&(v[None,:]<v[:,None])).astype(float)  # C[x,y]=1 if y precedes x
def links(C):
    C2=(C@C>0); return C*(~C2)
def johnston(C,rho,m2):
    n=len(C); return 0.5*C@np.linalg.inv(np.eye(n)+(m2/(2*rho))*C)
rho=600; u,v=sprinkle(rho); C=causal(u,v)
keep=np.sort(rng.choice(rho,rho//2,replace=False)); Ck=C[np.ix_(keep,keep)]
for m2 in (0.0,4.0):
    G=johnston(C,rho,m2)[np.ix_(keep,keep)]; Gt=johnston(Ck,rho/2,m2)
    mask=Ck>0; rel=np.abs(G-Gt)[mask].mean()/np.abs(G[mask]).mean()
    print('3 2D Johnston propagator, m^2=%g: restricted-full vs rebuilt-thinned, mean relative difference %.4f'%(m2,rel))
L=links(C)[np.ix_(keep,keep)]; Lt=links(Ck)
print('3 link matrix: links of the thinned order that were not links before: %d of %d'%(int(((Lt>0)&(L==0)).sum()),int(Lt.sum())))
# 4. octet/triplet projection
K1,K2,K3=sp.symbols('K1 K2 K3'); P=K1/2-3*K2/2+K3
print('4 P coefficients sum:',sp.simplify(P.subs({K1:1,K2:1,K3:1})))
db=dict(trip=(0,sp.Rational(4,3),0),octet=(0,0,2)); l=sp.symbols('l')
dP=lambda d: -(sp.Rational(1,2)*d[0]-sp.Rational(3,2)*d[1]+d[2])/(8*sp.pi**2)
print('4 one-loop shift of P from triplet and octet:',sp.simplify(dP(db['trip'])*sp.log(sp.Symbol('U')/sp.Symbol('mT'))+dP(db['octet'])*sp.log(sp.Symbol('U')/sp.Symbol('mO'))).rewrite(sp.log),'(U cancels: the ratio is cutoff-independent at one loop)')
R=-0.4018908823
print('4 one-loop required ratio exp(-4 pi^2 R) = %.3g; A two-loop bound 33,463; A fit %.3g'%(float(mp.e**(-4*mp.pi**2*R)),1.045e15/2.282e9))
# 5. vacuum bound
C_,N_=0.44,56
print('5 3/(16 pi^2 C N) = %.8f; 2 pi C N = %.3f'%(3/(16*np.pi**2*C_*N_),2*np.pi*C_*N_))
x=sp.symbols('x',positive=True); r=sp.symbols('r',positive=True)
F1=sp.integrate(1,(x,0,r)); F2=sp.integrate(x,(x,0,r))
print('5 step profile: 2F2 - F1^2 =',sp.simplify(2*F2-F1**2),'(the bound is sharp)')
# 6. clock slope
s,al=sp.symbols('sigma alpha',positive=True)
dinvalpha=4*sp.pi*(-sp.Rational(4,3)*s/(8*sp.pi**2)); dlnal=-al*dinvalpha
dinvas=4*sp.pi*(-2*s/(8*sp.pi**2)); dlnmu=-sp.Rational(2,9)*sp.pi*dinvas
slope=sp.simplify(dlnmu/dlnal); print('6 slope =',slope,'=',float(slope.subs(al,1/137.035999)))
