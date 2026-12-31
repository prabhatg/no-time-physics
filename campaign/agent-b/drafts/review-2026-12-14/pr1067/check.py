# Agent B check of LAW-0503 (#1067): which Lie-algebra representations have no singular nonzero element?
import numpy as np, itertools
rng=np.random.default_rng(0)
def spin(j):
    m=np.arange(j,-j-1,-1); d=len(m)
    Jz=np.diag(m).astype(complex); Jp=np.zeros((d,d),complex)
    for i in range(1,d): Jp[i-1,i]=np.sqrt(j*(j+1)-m[i]*(m[i]+1))
    return [(Jp+Jp.conj().T)/2,(Jp-Jp.conj().T)/(2j),Jz]
def min_sv(gens,trials=20000):
    best=9
    for _ in range(trials):
        c=rng.normal(size=len(gens)); c/=np.linalg.norm(c)
        best=min(best,np.linalg.svd(sum(a*g for a,g in zip(c,gens)),compute_uv=False)[-1])
    return best
for j in (0.5,1,1.5,2,2.5):
    print(f"su(2) spin {j}: smallest singular value over unit directions = {min_sv(spin(j),4000):.3f}")
# su(3) fundamental (Gell-Mann): rank 2, so a diagonal combination is singular
l3=np.diag([1,-1,0]); l8=np.diag([1,1,-2])/np.sqrt(3)
a=np.array([l3,l8]); c=np.array([1/np.sqrt(3),-1.0]); c/=np.linalg.norm(c)
print("su(3) fundamental: diagonal direction", np.round(c,4), "eigenvalues", np.round(np.linalg.eigvals(c[0]*l3+c[1]*l8).real,4))
# su(2)+su(2) (rank 2) acting on (1/2,1/2): Jz1 - Jz2 kills a state
s=spin(0.5); I=np.eye(2)
M=np.kron(s[2],I)-np.kron(I,s[2]); print("su(2)+su(2) on (1/2,1/2): Jz1-Jz2 eigenvalues", np.round(np.linalg.eigvals(M).real,3))
# noncompact sl(2,R): a nilpotent element is singular
print("sl(2,R) fundamental: [[0,1],[0,0]] determinant", np.linalg.det(np.array([[0,1],[0,0]])))
