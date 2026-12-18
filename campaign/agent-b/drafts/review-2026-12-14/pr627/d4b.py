# fast numerical part 3-4 of B's LAW-0294 checks
import numpy as np, itertools, sympy as sp
def group(gens):
    I=np.eye(4); G={tuple(np.round(I,6).flatten())}; frontier=[I]
    while frontier:
        new=[]
        for X in frontier:
            for h in gens:
                Y=np.round(h@X,6); t=tuple(Y.flatten())
                if t not in G: G.add(t); new.append(Y)
        frontier=new
    return np.array([np.array(t).reshape(4,4) for t in G])
perm=[np.eye(4)[list(p)] for p in [(1,0,2,3),(1,2,3,0)]]; sign=[np.diag([-1.,1,1,1])]
H=0.5*np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
roots=np.array([v for v in itertools.product([-1,0,1],repeat=4) if sum(abs(c) for c in v)==2])
def keepsD4(M):
    W=roots@M.T; return np.allclose(W,np.round(W)) and np.all(np.round(W).sum(1)%2==0)
print("H maps D4 roots into D4:",keepsD4(H))
B4=group(perm+sign); F4=group(perm+sign+[H])
print("orders: hypercubic",len(B4),", D4-lattice group",len(F4))
print("every element maps the 24 roots onto themselves:",all(sorted(map(tuple,np.round(roots@M.T).astype(int)))==sorted(map(tuple,roots)) for M in F4))
rng=np.random.default_rng(1); P=rng.normal(size=(60,4))
def ninv(G,deg):
    mons=list(itertools.combinations_with_replacement(range(4),deg))
    GP=np.einsum('gij,nj->gni',G,P)          # (g, n, 4)
    A=np.array([np.prod(GP[:,:,list(m)],axis=2).mean(0) for m in mons])
    s=np.linalg.svd(A,compute_uv=False); return int((s>1e-9*s[0]).sum())
for d in (2,4,6,8):
    print(f"   independent invariants of degree {d}: hypercubic {ninv(B4,d)}, D4 lattice {ninv(F4,d)}")
print("   (W(F4) has basic invariants of degree 2,6,8,12, so degree 4 gives only (p^2)^2; hypercubic adds sum p_i^4)")
pp=sp.symbols('p0:4'); p2=sum(q*q for q in pp)
L4=sp.expand(sum(sum(int(r[i])*pp[i] for i in range(4))**4 for r in roots))
print("   D4 nearest-neighbour quartic: sum over 24 roots of (p.r)^4 =",sp.factor(L4))
print("   ratio to (p^2)^2:",sp.simplify(L4/p2**2))
print("   hypercubic nearest-neighbour quartic: sum_i p_i^4 (ratio to (p^2)^2 not constant)")
# 3. Planck lattice threshold
mE=0.511e-3; aGeV=1/1.22e19; dEta=1/4  # eta_f - eta_gamma for A's Wilson numbers (1/3-1/12)
K=(64*mE**2/aGeV**2)**0.25
print(f"3. Photon conversion threshold for a at Planck length with A's species gap: K = (64 m^2/a^2)^(1/4) = {K:.2e} GeV")
print(f"   LHAASO photons at 1.4e6 GeV need K above that: a < {(64*mE**2/1.4e6**4)**0.5*1.973e-16:.1e} m")
