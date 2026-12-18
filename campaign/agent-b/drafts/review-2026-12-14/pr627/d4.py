# B checks for LAW-0294 (#627)
import numpy as np, itertools, sympy as sp
from fractions import Fraction as Fr
print("1. Paired model: g from fronts c+ = 17/13, c- = 7/13 (c^2 = 1 +- g at large p):")
g=Fr(289,169)-1; print("   g =",g," and 1-g =",1-g,"= (7/13)^2:",1-g==Fr(49,169))
F=float(g)**2/3*2*np.exp(-1); print(f"   force excess at Mr=1: (g^2/3)(1+Mr)e^-Mr = {F:.4%} (A: 12.37%); potential excess {F/2:.4%}")
print("   low-energy photon quartic: E^2 = p^2 - g^2 p^4/M^2, so effective Lambda = M/g =",f"{1/float(g):.4f} M")
print("   above p ~ M light branches move at 7/13 and 17/13; seen photons reach about 1.4 PeV, so M must exceed that,")
print(f"   and the Yukawa range 1/M is then below {1.973e-16/1.4e6:.1e} m (hbar c = 1.973e-16 GeV m); torsion balances reach about 1e-5 m.")
print("2. Species quartics: E^2 = m^2 + p^2 - eta p^4 a^2. Collinear thresholds (photon eta_g, fermion eta_f), random scan:")
def Ee(p,m,eta): return np.sqrt(m*m+p*p-eta*p**4)
rng=np.random.default_rng(4); m=1e-3
for eg,ef in [(1/12,1/3),(1/3,1/3),(1/3,1/12)]:
    conv=-1; ch=-1
    for _ in range(200000):
        k=rng.uniform(0,0.8); x=rng.uniform(0,1); conv=max(conv,Ee(k,0,eg)-Ee(x*k,m,ef)-Ee((1-x)*k,m,ef))
        p=rng.uniform(0,0.8); y=rng.uniform(0,1); ch=max(ch,Ee(p,m,ef)-Ee((1-y)*p,m,ef)-Ee(y*p,0,eg))
    print(f"   eta_gamma={eg:.4f}, eta_f={ef:.4f}: conversion {'OPEN' if conv>1e-12 else 'closed'} ({conv:.1e}), Cherenkov {'OPEN' if ch>1e-12 else 'closed'} ({ch:.1e})")
print("   so both channels close at all energies only when the quartics are equal.")
print("3. Lattice symmetry and quartic invariants (Reynolds averaging of degree-4 monomials):")
def group(gens):
    G={tuple(np.eye(4,dtype=int).flatten())}; frontier=list(G); Gm=[np.array(x).reshape(4,4) for x in G]
    gens=[np.array(g) for g in gens]
    while frontier:
        new=[]
        for x in frontier:
            X=np.array(x,dtype=float).reshape(4,4)
            for h in gens:
                Y=np.round(h@X,6); t=tuple(Y.flatten())
                if t not in G: G.add(t); new.append(t)
        frontier=new
    return [np.array(x,dtype=float).reshape(4,4) for x in G]
perm=[np.eye(4)[list(p)] for p in [(1,0,2,3),(1,2,3,0)]]
sign=[np.diag([-1,1,1,1])]
B4=group(perm+sign); H=0.5*np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
# keep H only if it preserves D4 (integer vectors with even sum)
roots=[v for v in itertools.product([-1,0,1],repeat=4) if sum(abs(c) for c in v)==2]
ok=all((lambda w: np.allclose(w,np.round(w)) and int(round(sum(w)))%2==0)(H@np.array(r)) for r in roots)
H2=H@np.diag([1,1,1,-1]) if not ok else H
ok2=all((lambda w: np.allclose(w,np.round(w)) and int(round(sum(w)))%2==0)(H2@np.array(r)) for r in roots)
F4=group(perm+sign+[H2])
print(f"   hypercubic group order {len(B4)}; D4-lattice group order {len(F4)} (W(F4) = 1152); generator preserves D4: {ok or ok2}")
x=sp.symbols('x0:4'); X=sp.Matrix(x)
def ninv(G,deg):
    mons=[sp.Mul(*c) for c in itertools.combinations_with_replacement(x,deg)]
    vecs=[]
    for mo in mons:
        s=0
        for Mx in G:
            s+=mo.subs({x[i]:(sp.Matrix(np.round(Mx,6).tolist()).applyfunc(sp.nsimplify)*X)[i] for i in range(4)},simultaneous=True)
        vecs.append(sp.Poly(sp.expand(s/len(G)),*x))
    allm=sorted({mm for v in vecs for mm in v.as_dict()})
    A=sp.Matrix([[v.as_dict().get(mm,0) for mm in allm] for v in vecs]); return A.rank()
print("   independent invariant quartics: hypercubic",ninv(B4,4),", D4 lattice",ninv(F4,4),"(1 means only (p^2)^2)")
print("   independent invariant sextics : hypercubic",ninv(B4,6),", D4 lattice",ninv(F4,6))
print("4. Free D4 nearest-neighbour Laplacian, sum over 24 roots of (1 - cos p.r): check quartic part is a multiple of (p^2)^2")
pp=sp.symbols('p0:4'); P=sp.Matrix(pp)
L4=sum(((sp.Matrix(r).T*P)[0])**4 for r in roots); p2=sum(q*q for q in pp)
print("   sum (p.r)^4 =",sp.factor(sp.expand(L4)),"; ratio to (p^2)^2:",sp.simplify(sp.expand(L4)/p2**2))
H4=sum(((sp.Matrix(r).T*P)[0])**4 for r in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)])
print("   hypercubic sum (p.e)^4 =",sp.expand(H4),"(not a multiple of (p^2)^2)")
