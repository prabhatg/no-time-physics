"""Agent B checks for LAW-0382 (#807). Independent code; sympy, numpy."""
import itertools, numpy as np, sympy as sp
from sympy import Rational as Q
n,e,p,j=sp.symbols('n e p j',positive=True)
w=[1,-9,16,-8]
# 1. A's thinning-averaged weight equals the Benincasa-Dowker smeared coefficient
W=sum(w[k]*sp.binomial(n,k)*e**k*(1-e)**(n-k) for k in range(4))
BD=(1-e)**n*(1-9*e*n/(1-e)+8*e**2*n*(n-1)/(1-e)**2-Q(4,3)*e**3*n*(n-1)*(n-2)/(1-e)**3)
print('1 W(n,e) - Benincasa-Dowker f(n,eps), n = 0..12, symbolic in e:',[sp.simplify(sp.expand_func((W-BD).subs(n,m))) for m in range(13)])
# 2. composition: E W(Bin(m,p), e/p) = W(m,e), exact for m = 0..8
Wn=lambda m,x: sum(w[k]*sp.binomial(m,k)*x**k*(1-x)**(m-k) for k in range(min(4,m+1)))
ok=all(sp.simplify(sum(sp.binomial(m,i)*p**i*(1-p)**(m-i)*Wn(i,e/p) for i in range(m+1))-Wn(m,e))==0 for m in range(9))
print('2 thinning composition exact for interval sizes 0..8:',ok)
# 3. conditional mean of the rebuilt path-sum kernel, exact enumeration over all retained subsets
rng=np.random.default_rng(382)
def order(N):
    u,v=rng.random(N),rng.random(N); u=np.r_[0,u,1]; v=np.r_[0,v,1]; o=np.argsort(u+v,kind='stable'); u,v=u[o],v[o]
    return (u[None,:]<u[:,None])&(v[None,:]<v[:,None])   # R[y,x]: x precedes y
def kernel(R,idx,x_e):
    m=len(idx); A=sp.zeros(m,m)
    for a in range(m):
        for b in range(m):
            if R[idx[a],idx[b]]:
                k=sum(1 for c in idx if R[idx[a],c] and R[c,idx[b]])
                A[a,b]=Wn(k,x_e)
    G=sp.zeros(m,m); P=sp.eye(m)
    for l in range(1,m):
        P=P*A*x_e; G+=P
    return G[m-1,0]   # top tip from bottom tip, without the common rho/c factor
R=order(7); N=R.shape[0]; inner=list(range(1,N-1))
for (ev,pv) in [(Q(1,4),Q(1,2)),(Q(2,5),Q(2,5))]:
    full=sp.nsimplify(kernel(R,list(range(N)),ev))
    mean=0
    for keep in itertools.product([0,1],repeat=len(inner)):
        idx=[0]+[c for c,k in zip(inner,keep) if k]+[N-1]; kk=sum(keep)
        mean+=pv**kk*(1-pv)**(len(inner)-kk)*pv*kernel(R,idx,ev/pv)   # density factor p rho
    print('3 7-event interior, e=%s p=%s: full %s, rebuilt mean %s, equal %s'%(ev,pv,full,sp.nsimplify(mean),sp.simplify(mean-full)==0))
# 4. passive noise composition
X1,X2=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]*0.7,np.linalg.qr(rng.normal(size=(3,3)))[0]*0.5
Y=lambda X: 1.3*(np.eye(3)-X@X.conj().T)
print('4 Y(X1X2) - [X1 Y(X2) X1^dagger + Y(X1)], max abs: %.1e'%np.abs(Y(X1@X2)-(X1@Y(X2)@X1.conj().T+Y(X1))).max())
# 5. corrections to B's #806
print('5 one-loop d ln(m_O/m_T)/d ln U = -4 pi^2 * 0.2/(8 pi^2) =',-4*0.2/8,'(B #806 wrongly said cutoff-independent)')
print('5 99.35/143.50 =',round(99.35/143.50,5),'; 9/13 =',round(9/13,5),'; pi/(3 alpha)*9/13 =',round(np.pi*137.035999/3*9/13,3))
