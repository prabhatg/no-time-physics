# Agent B check of LAW-0488 (#1038) and LAW-0489 (#1039)
import itertools, numpy as np
from scipy.stats import norm
# LAW-0488: one-qubit record, A = Z, B = Hadamard. Reads the LAW-0487 closure bit at every even-even word?
Z=np.diag([1.,-1.]); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def ctrl(word):
    a=b=c=0
    for m in word:
        if m=='A': a^=1; c^=b
        else: b^=1
    return a,b,c
bad=0; n=0
for L in range(2,13,2):
    for w in itertools.product('AB',repeat=L):
        a,b,c=ctrl(w)
        if a or b: continue
        U=np.eye(2)
        for m in w: U=(Z if m=='A' else H)@U
        v=U@np.array([1.,0.]); n+=1
        bit=int(abs(v[1])>0.5)
        if not (np.isclose(abs(v[bit]),1) and bit==c): bad+=1
print(f"LAW-0488 one-qubit record: {n} even-even words up to length 12, mismatches {bad}")
p=0.25; print("gap ceiling 2 sqrt(p(1-p)) at p=1/4:",2*np.sqrt(p*(1-p)),"= sqrt3/2:",np.sqrt(3)/2)
# LAW-0489: Bondi k-calculus
for s in (1.5,2,3):
    beta=(s*s-1)/(s*s+1); gamma=(s+1/s)/2
    print(f"s={s}: beta={beta:.4f}, gamma={gamma:.4f}, 1/sqrt(1-beta^2)={1/np.sqrt(1-beta**2):.4f}")
alpha=7.2973525643e-3; print("alpha/(4 pi) =",alpha/(4*np.pi))
pz=2*norm.sf(2); print("P(at least one of 7 true readings beyond 2 sigma) =",1-(1-pz)**7)
print("two-sided p of -2.20:",2*norm.sf(2.2),"; times 7 (Bonferroni):",7*2*norm.sf(2.2))
# muon inputs: flight lifetime over gamma vs rest
for name,fl,efl,rest,er in (("mu+",2.1966,0.0020,2.1969803,0.0000022),("mu-",2.1948,0.0010,2.196998,0.000031)):
    d=fl/rest-1; e=np.hypot(efl/rest,fl*er/rest**2); print(f"{name}: {d*1e4:.1f} +- {e*1e4:.1f} x1e-4, z={d/e:.2f}")
