#!/usr/bin/env python3
"""PROBE-0036 · Agent B's independent generator for the LAW-0058 holdout (written from the physics in design.json, not from
Agent A's apparatus).  Usage: python3 apparatus/generator.py design.json <seed> <public.json> <vault dir>
Public: calibration rows and routes in the frozen LAW-0058 interface, shuffled, opaque ids.  Vault: truth.json (per route:
world, class, pair, factors, proper intervals, clock readings), pairing.json.  Nothing in the public file names a world."""
import hashlib, json, math, pathlib, sys
import numpy as np
D = json.load(open(sys.argv[1])); P = D["parameters"]; seed = sys.argv[2]; pub = pathlib.Path(sys.argv[3]); vault = pathlib.Path(sys.argv[4]); vault.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(int(hashlib.sha256(("PROBE-0036|" + seed).encode()).hexdigest(), 16) % (2 ** 63))
M, N, nu0, an, g0, bn, sig = P["reference_events"], P["trials"], P["nuA0"], P["a_sign_response"], P["gB0"], P["b_sign_response"], P["phase_noise_cycles"]
nuA = lambda s: nu0 * (1 + an * s); gB = lambda s: g0 * (1 + bn * s)
K = 4000
def gate_integrals(a_of):
    """a_of(t, x) -> (proper interval along the centreline, invariant volume of the unit diamond)"""
    h = 2.0 / K; tau = sum(a_of(-1 + (i + 0.5) * h, 0.0) for i in range(K)) * h
    vol = 0.0
    for i in range(K):
        x = -1 + (i + 0.5) * h; half = 1 - abs(x); n = 40; ht = 2 * half / n
        vol += sum(a_of(-half + (j + 0.5) * ht, x) ** 2 for j in range(n)) * ht * h
    return tau, vol
def const(c): return lambda t, x: c
def clocks(taus, signs, f=1.0):
    cyc = sum(f * nuA(s) * t / 2 for t, s in zip(taus, signs)); H = sum(f * gB(s) * t / 2 for t, s in zip(taus, signs))
    return dict(cycles=float(cyc + rng.normal(0, sig)), survivors=int(rng.binomial(N, math.exp(-H))), true_cycles=cyc, true_hazard=H)
def rid(label): return hashlib.sha256(("id|%s|%s" % (seed, label)).encode()).hexdigest()[:20]
cal = []
for i in range(P["calibration_pairs"]):
    for s in (-1, 1):
        c = clocks([2.0], [s]); cal.append(dict(cycles=c["cycles"], events=int(rng.poisson(M)), sign=s, survived=c["survivors"], trials=N))
routes, truth = [], {}
def emit(label, cls, world, pair, counts, signs, gates, f=1.0, density=None):
    taus = [g[0] for g in gates]; c = clocks(taus, signs, f); i = rid(label)
    routes.append(dict(id=i, counts=[int(x) for x in counts], sign=list(signs), trials=N))
    truth[i] = dict(label=label, cls=cls, world=world, pair=pair, signs=list(signs), taus=taus, volumes=[g[1] for g in gates], clock_factor=f,
                    density_factors=density, cycles=c["cycles"], survivors=c["survivors"], true_cycles=c["true_cycles"], true_hazard=c["true_hazard"])
lo, hi = D["primary"]["middle_gate_factor_range"]
while True:
    f1 = [1.0, rng.uniform(lo, hi), rng.uniform(lo, hi), 1.0]; f2 = [1.0, rng.uniform(lo, hi), rng.uniform(lo, hi), 1.0]
    if abs(sum(f1) / sum(f2) - 1) > D["primary"]["min_route_ratio_separation"]: break
pat = [int(s) for s in rng.choice([-1, 1], 4)]
for w, fac in (("P1", f1), ("P2", f2)):
    gates = [gate_integrals(const(c)) for c in fac]
    for tag, sg in (("plus", pat), ("minus", [-s for s in pat])):
        emit("primary-%s-%s" % (w, tag), "primary", w, "primary", [rng.poisson(M * v / 2) for _, v in gates], sg, gates)
het = [rng.uniform(0.5, 1.6) for _ in range(4)]; hom = [sum(het) / 4] * 4          # a^2 values with equal total
sp = [int(s) for s in rng.choice([-1, 1], 4)]; tot = rng.poisson(M * sum(het))
for w, a2 in (("pool-heterogeneous", het), ("pool-homogeneous", hom)):
    gates = [gate_integrals(const(math.sqrt(v))) for v in a2]
    emit(w, "pooling", w, "pooling", rng.multinomial(tot, [v / sum(a2) for v in a2]), sp, gates)
adv = D["adversaries"]
base = [1.0, rng.uniform(0.8, 1.25), rng.uniform(0.8, 1.25), 1.0]; gb = [gate_integrals(const(c)) for c in base]; sa = [int(s) for s in rng.choice([-1, 1], 4)]
counts = [rng.poisson(M * v / 2) for _, v in gb]
k = rng.uniform(1.15, 1.3); gk = [gate_integrals(const(c * (k if i in (1, 2) else 1))) for i, c in enumerate(base)]
emit("drift-X", "adversary", "X", "source_drift", counts, sa, gb); emit("drift-Y", "adversary", "Y", "source_drift", counts, sa, gk, density=[1, 1 / k ** 2, 1 / k ** 2, 1])
eps = rng.uniform(0.14, 0.19)   # positivity of 1 + eps (1 - 6 x^2) at |x| = 1 needs eps < 0.2; counts = [rng.poisson(M * v / 2) for _, v in gb]
def deformed(c): return lambda t, x: c * math.sqrt(1 + eps * (1 - 6 * x * x))
gs = [gate_integrals(deformed(c)) if i in (1, 2) else gate_integrals(const(c)) for i, c in enumerate(base)]
emit("shape-X", "adversary", "X", "fixed_density_shape", counts, sa, gb); emit("shape-Y", "adversary", "Y", "fixed_density_shape", counts, sa, gs)
fshared = rng.uniform(1.04, 1.08); counts = [rng.poisson(M * v / 2) for _, v in gb]
emit("shared-X", "adversary", "X", "shared_clock_response", counts, sa, gb); emit("shared-Y", "adversary", "Y", "shared_clock_response", counts, sa, gb, f=fshared)
beta = rng.uniform(0.4, 0.85); cs = [1.0, rng.uniform(0.85, 1.2), rng.uniform(0.85, 1.2), 1.0]   # a = c (1 + beta t) inside the middle gates; positive for beta < 1
gi = [gate_integrals((lambda c: (lambda t, x: c * (1 + beta * t)))(c)) if i in (1, 2) else gate_integrals(const(c)) for i, c in enumerate(cs)]
emit("inhomogeneous", "transfer", "I", "transfer", [rng.poisson(M * v / 2) for _, v in gi], sa, gi)
order = rng.permutation(len(routes)); routes = [routes[i] for i in order]
json.dump(dict(calibration=cal, routes=routes), open(pub, "w"), indent=2, sort_keys=True)
json.dump(truth, open(vault / "truth.json", "w"), indent=1, sort_keys=True)
json.dump(dict(primary_factors=dict(P1=f1, P2=f2), pooling_a2=dict(het=het, hom=hom), adversary_base=base, drift_k=k, shape_eps=eps, shared_f=fshared,
               transfer=dict(beta=beta, factors=cs)), open(vault / "pairing.json", "w"), indent=1, sort_keys=True)
for f in ("truth.json", "pairing.json"): print(f, hashlib.sha256((vault / f).read_bytes()).hexdigest())
