"""B check of LAW-0177 joint excitation identity <E> = (23/4) kappa^2 sum c^2.
Per edge and group: Haar mean of |grad Re tr U|^2 with generators tr(T_a T_b)=delta/2.
Exact by integration by parts: C_F * E[(Re tr U)^2]. Here a Monte Carlo with explicit
left-invariant derivatives, independent of that shortcut."""
import numpy as np
from scipy.stats import unitary_group
from scipy.linalg import expm
rng=np.random.default_rng(17702)
def gens(N):
    T=[]
    for i in range(N):
        for j in range(i+1,N):
            A=np.zeros((N,N),complex);A[i,j]=A[j,i]=.5;T.append(A)
            B=np.zeros((N,N),complex);B[i,j]=-.5j;B[j,i]=.5j;T.append(B)
    for k in range(1,N):
        D=np.zeros((N,N),complex)
        for i in range(k):D[i,i]=1
        D[k,k]=-k;D*=1/np.sqrt(2*k*(k+1));T.append(D)
    return T
def haar_su(N,n):
    out=[]
    for _ in range(n):
        U=unitary_group.rvs(N,random_state=rng)
        U=U/np.linalg.det(U)**(1/N);out.append(U)
    return out
def grad2(U,T,eps=1e-5):
    s=0
    for t in T:
        f=lambda e:np.trace(expm(1j*e*t)@U).real
        s+=((f(eps)-f(-eps))/(2*eps))**2
    return s
res={}
phi=rng.uniform(0,2*np.pi,200000);res['U(1)']=np.mean(np.sin(phi)**2)
for N in (2,3):
    T=gens(N)
    assert all(abs(np.trace(a@b)-(.5 if a is b else 0))<1e-12 for a in T for b in T)
    v=[grad2(U,T) for U in haar_su(N,20000)];res[f'SU({N})']=(np.mean(v),np.std(v)/np.sqrt(len(v)))
print('per-edge Haar mean |grad Re tr U|^2 (exact 1/2, 3/4, 2/3):')
for k,v in res.items():print(' ',k,v)
tot=res['U(1)']+res['SU(2)'][0]+res['SU(3)'][0]
print('three edges per triangle, total',3*tot,'exact 23/4 =',23/4,'; times kappa^2 at .5:',3*tot*.25,'(A: 1.4375)')
