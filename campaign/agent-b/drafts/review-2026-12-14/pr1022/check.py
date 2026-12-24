# B: LAW-0481's record Gram matrix equals that of partially distinguishable particles
# with n internal states of pairwise overlap sqrt(p) (standard partial distinguishability)
import numpy as np, itertools
def sign(perm):
    s=1; seen=set()
    for i in range(len(perm)):
        if i in seen: continue
        j=i; L=0
        while j not in seen: seen.add(j); j=perm[j]; L+=1
        s*= (-1)**(L-1)
    return s
def moved(perm): return sum(1 for i,x in enumerate(perm) if i!=x)
for n in (3,4,5):
    perms=list(itertools.permutations(range(n)))
    for p in (0.64,0.99):
        r=np.sqrt(p)
        # A's rule: overlap of record sigma with tau = sign(sigma^-1 tau) * p^{s/2}, s = particles moved
        K=np.array([[sign(tuple(np.argsort(s)[list(t)])) * r**moved(tuple(np.argsort(s)[list(t)])) for t in perms] for s in perms])
        # internal-state model: phi_i with <phi_i|phi_j> = r (i != j); record sigma = sign * tensor phi_sigma(k)
        G=(1-r)*np.eye(n)+r*np.ones((n,n)); L=np.linalg.cholesky(G).T   # columns are phi_i in R^n
        vecs=[]
        for s in perms:
            v=np.array([1.0])
            for k in range(n): v=np.kron(v,L[:,s[k]])
            vecs.append(sign(s)*v)
        V=np.array(vecs); K2=V@V.T
        ev=np.linalg.eigvalsh(K/len(perms)); ev=ev[ev>1e-12]
        S=-(ev*np.log(ev)).sum()
        print(f"n {n} p {p}: max|K-K_internal| {np.abs(K-K2).max():.2e}  rank {np.linalg.matrix_rank(K)} of {len(perms)}  S {S:.4f}  log n! {np.log(len(perms)):.4f}  internal dim per particle {n}")
