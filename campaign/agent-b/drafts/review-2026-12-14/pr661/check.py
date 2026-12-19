# Agent B independent checks of LAW-0311 (#661). Run with python-flint + mpmath + numpy.
import mpmath as mp, numpy as np, random, math
mp.mp.dps = 40
print("== 1. Finite-memory SU(3) model: rates, weights, offsets, ratio 36 ==")
lam = mp.mpf('0.01'); nu = 10000 - 1 - lam; p = (1 - lam) / nu; q = 1 - p
sharp = {3: q, 8: (9*q*q - 1)/8, 6: (9*q*q - 3*q)/6}
# reset means from first principles: half centre (uniform Z3), half A-jump (two classes equally)
def chars(g):
    t = np.trace(g); t2 = np.trace(g @ g)
    return {3: (t/3).real, 8: ((abs(t)**2 - 1)/8), 6: (((t*t + t2)/2)/6).real}
w3 = np.exp(2j*np.pi/3)
cent = [chars(np.diag([z, z, z])) for z in (1, w3, w3*w3)]
Aj = [chars(np.diag([1, -1, -1])), chars(np.diag([1, 1j, -1j]))]
d = {r: 0.5*np.mean([c[r] for c in cent]) + 0.5*np.mean([c[r] for c in Aj]) for r in (3, 8, 6)}
print("reset character means d_3,d_8,d_6 =", {r: round(float(d[r]), 12) for r in d}, " (A: 0, 1/2, 1/12)")
# sharp element diag(e^{it},e^{-it},1) with normalized triplet trace 1-p: check octet/sextet formulas
th = mp.acos(1 - mp.mpf(3)/2*p)
g = np.diag([complex(mp.cos(th), mp.sin(th)), complex(mp.cos(th), -mp.sin(th)), 1])
cg = chars(g)
print("sharp chars direct vs A formula: 8:", cg[8], float(sharp[8]), " 6:", cg[6], float(sharp[6]))
res = {}
for r, b, dr in [(8, 0, mp.mpf(1)/2), (6, 1, mp.mpf(1)/12)]:
    a = lam + nu*(1 - sharp[r]); qq = lam*dr; w = qq**2/(a**2 - b**2)
    h = lambda x: (1 - w)*mp.e**(-a*x) + w*mp.e**(-b*x)
    F = lambda x: -mp.diff(h, x)/h(x)
    res[r] = (a, w)
    print(f"rep {r}: a={mp.nstr(a,13)} w={mp.nstr(w,9)} force(2)={mp.nstr(F(2),10)} force(20)={mp.nstr(F(20),8)} "
          f"V(40)-b*40={mp.nstr(-mp.log(h(40))-b*40,10)} -log w={mp.nstr(-mp.log(w),10)}")
a8, w8 = res[8]; a6, w6 = res[6]
print("offset ratio w8 a8^2/(w6 (a6^2-1)) =", mp.nstr(w8*a8**2/(w6*(a6**2-1)), 15), " = (d8/d6)^2 =", (mp.mpf(1)/2/(mp.mpf(1)/12))**2)
print("Casimir targets 9/4, 5/2 ; model intermediate a/a3 =", mp.nstr(a8, 10), mp.nstr(a6, 10))
print("model a_r = lam + (1-lam)(1-chi_r)/(1-q): leading order in p gives C2(r)/C2(3) exactly for ANY near-identity class:")
for name, H in [("diag(1,-1,0)", (1, -1, 0)), ("diag(1,1,-2)", (1, 1, -2)), ("diag(2,-1,-1)", (2, -1, -1))]:
    for eps in (1e-2, 1e-4):
        gg = np.diag([np.exp(1j*eps*h) for h in H]); c = chars(gg)
        print(f"  class {name} eps={eps}: (1-chi8)/(1-chi3)={(1-c[8])/(1-c[3]):.8f} (1-chi6)/(1-chi3)={(1-c[6])/(1-c[3]):.8f}")
print("  => intermediate Casimir ratios are the heat-kernel property of any small conjugation-invariant walk;")
print("     at lam=0.01 the deviation from 9/4 is", mp.nstr(a8/mp.mpf(9)*4 - 1, 4), "and from 5/2 is", mp.nstr(a6/mp.mpf(5)*2 - 1, 4))
print("  crossover (octet screened) where a8 x = -log w8: x =", mp.nstr(-mp.log(w8)/a8, 6),
      "; sextet slope change where (a6-1)x = -log w6: x =", mp.nstr(-mp.log(w6)/(a6-1), 6))
print("  coupling bound e^{-x/2}+e^{-lam x/2} at x=1000:", mp.nstr(mp.e**-500 + mp.e**(-lam*500), 12))

print("\n== 2. Gaussian probe exponent equals LAW-0302 threshold t1 ==")
t1_0302 = mp.mpf('1.51021464422'); print("A 311 exponent 1.510214644 vs LAW-0302 t1 1.51021464422: diff", mp.nstr(mp.mpf('1.510214644') - t1_0302, 3))
print("  e^{-t1 S^2}/S^5 means rho(s) ~ (s-t1)^{3/2} at the edge: int_0^inf u^{3/2} e^{-u S^2} du * S^5 =", mp.nstr(mp.gamma(mp.mpf(5)/2), 12), "(constant, so p=5 is the edge exponent)")

print("\n== 3. Readout criterion (coherent binary drive) ==")
for eta_a in (0.1, 1, 4, 16, 64):
    Pe = (1 - mp.sqrt(1 - mp.e**(-2*eta_a)))/2
    print(f"  eta*a={eta_a}: Helstrom error {mp.nstr(Pe,6)}")
print("  -> P_err -> 0 iff eta*a -> infinity (Helstrom bound for overlap e^{-eta a}); records.md fixed-cost error rises .0245 -> .0320 so eta falls with size")

print("\n== 4. Induced gauge action: does a fundamental-matter loop expansion leave free links? ==")
# Sprinkle a 1+1 causal diamond, build the cover (link) graph, count bridges.
# A bridge is the only kind of edge no closed hopping loop passes through; on every non-bridge edge a
# fundamental determinant det(1 - k M[U]) depends on U, so the local sign-flip witness of loops.md fails there.
def bridges(nv, adj):
    sys_rec = 0
    disc = [-1]*nv; low = [0]*nv; t = [0]; out = []
    for s in range(nv):
        if disc[s] >= 0: continue
        stack = [(s, -1, iter(adj[s]))]; disc[s] = low[s] = t[0]; t[0] += 1
        while stack:
            v, pe, it = stack[-1]
            for (u, eid) in it:
                if eid == pe: continue
                if disc[u] < 0:
                    disc[u] = low[u] = t[0]; t[0] += 1; stack.append((u, eid, iter(adj[u]))); break
                low[v] = min(low[v], disc[u])
            else:
                stack.pop()
                if stack:
                    pv = stack[-1][0]; low[pv] = min(low[pv], low[v])
                    if low[v] > disc[pv]: out.append(pe)
    return out
random.seed(311)
for n in (64, 128, 256, 512):
    fr = []; fr_int = []
    for trial in range(8):
        pts = sorted([(random.random(), random.random()) for _ in range(n)])  # null coords u,v
        prec = [[j for j in range(n) if pts[i][0] < pts[j][0] and pts[i][1] < pts[j][1]] for i in range(n)]
        ps = [set(x) for x in prec]
        edges = []
        for i in range(n):
            for j in prec[i]:
                if not any(j in ps[k] for k in prec[i] if k != j): edges.append((i, j))
        adj = [[] for _ in range(n)]
        for e, (i, j) in enumerate(edges): adj[i].append((j, e)); adj[j].append((i, e))
        br = set(bridges(n, adj))
        # interior edges: both ends have u,v in (0.1,0.9)
        inter = [e for e, (i, j) in enumerate(edges) if all(0.1 < c < 0.9 for c in pts[i] + pts[j])]
        fr.append(len(br)/len(edges)); fr_int.append(sum(1 for e in inter if e in br)/max(1, len(inter)))
    print(f"  n={n}: links per event {len(edges)/n:.3f}; bridge fraction all {np.mean(fr):.4f}, interior {np.mean(fr_int):.4f}")
print("  -> bridges sit only at the boundary; a matter-induced (hopping-loop) action couples essentially every")
print("     interior link, so the free-edge zero of loops.md need not recur. Caveat: Kazakov-Migdal adjoint")
print("     matter keeps a local Z3 symmetry and gives <W_fund>=0 identically; the induced matter must be")
print("     fundamental, and then the triplet string must break too (full QCD), unlike the model's x->inf slope 1.")
