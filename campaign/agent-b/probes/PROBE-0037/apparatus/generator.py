#!/usr/bin/env python3
"""PROBE-0037 · Agent B's independent generator for the blind LAW-0058 extension (three event channels, shared gain).
Usage: python3 apparatus/generator.py design.json <seed> <public.json> <vault dir>
Public: calibration rows and routes in the frozen schema (design.json "public_schema"), shuffled, opaque ids.
Vault: truth.json (per route: case, world, pair, factors, gains, proper intervals, clock readings), pairing.json.
Nothing in the public file names a case, a world or a gain."""
import hashlib, json, math, pathlib, sys
import numpy as np
D = json.load(open(sys.argv[1])); P = D["parameters"]; seed = sys.argv[2]; pub = pathlib.Path(sys.argv[3])
vault = pathlib.Path(sys.argv[4]); vault.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(int(hashlib.sha256(("PROBE-0037|" + seed).encode()).hexdigest(), 16) % (2 ** 63))
N, nu0, an, g0, bn, sig = P["trials"], P["nuA0"], P["a_sign_response"], P["gB0"], P["b_sign_response"], P["phase_noise_cycles"]
B = P["reference_counts"]                       # expected counts per reference diamond (a = 1, gain 1) for V, L, Z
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
_cache = {}
def const_gate(c):
    if c not in _cache: _cache[c] = (2.0 * c, 2.0 * c * c)          # exact for constant a: tau = 2c, volume = 2c^2
    return _cache[c]
def counts(gates, gains):
    """gates: [(tau, vol)]; gains: per gate dict V, L, Z.  Production laws (design.json): Poisson, thinned by detection gain."""
    out = dict(V=[], L=[], Z=[])
    for (tau, vol), g in zip(gates, gains):
        out["V"].append(int(rng.poisson(g["V"] * B["V"] * vol / 2)))
        out["L"].append(int(rng.poisson(g["L"] * B["L"] * tau / 2)))
        out["Z"].append(int(rng.poisson(g["Z"] * B["Z"])))
    return out
def clocks(taus, signs, f=1.0):
    cyc = sum(f * nuA(s) * t / 2 for t, s in zip(taus, signs)); H = sum(f * gB(s) * t / 2 for t, s in zip(taus, signs))
    return dict(cycles=float(cyc + rng.normal(0, sig)), survivors=int(rng.binomial(N, math.exp(-H))), true_cycles=cyc, true_hazard=H)
def rid(label): return hashlib.sha256(("id|%s|%s" % (seed, label)).encode()).hexdigest()[:20]
shared = lambda g: [dict(V=g, L=g, Z=g)] * 4
cal = []
for i in range(P["calibration_pairs"]):
    for s in (-1, 1):
        c = clocks([2.0], [s]); n = counts([const_gate(1.0)], shared(1.0))
        cal.append(dict(counts=dict(V=n["V"][0], L=n["L"][0], Z=n["Z"][0]), cycles=c["cycles"], sign=s, survived=c["survivors"], trials=N))
routes, truth = [], {}
def emit(label, case, world, pair, n, signs, gates, gains, f=1.0, extra=None):
    taus = [g[0] for g in gates]; c = clocks(taus, signs, f); i = rid(label)
    routes.append(dict(id=i, counts=n, sign=list(signs), trials=N))
    truth[i] = dict(label=label, case=case, world=world, pair=pair, signs=list(signs), taus=taus, volumes=[g[1] for g in gates],
                    gains=gains, clock_factor=f, extra=extra, cycles=c["cycles"], survivors=c["survivors"],
                    true_cycles=c["true_cycles"], true_hazard=c["true_hazard"])
glo, ghi = P["gain_drift_range"]
draw_gain = lambda: float(rng.uniform(glo, ghi))
pattern = lambda: [int(s) for s in rng.choice([-1, 1], 4)]
# 1 · primary: two homogeneous worlds, each in a sign pattern and its negation, shared gain drift drawn per run
lo, hi = D["primary"]["middle_gate_factor_range"]
while True:
    f1 = [1.0, rng.uniform(lo, hi), rng.uniform(lo, hi), 1.0]; f2 = [1.0, rng.uniform(lo, hi), rng.uniform(lo, hi), 1.0]
    if abs(sum(f1) / sum(f2) - 1) > D["primary"]["min_route_ratio_separation"]: break
pat = pattern(); prim_g = {}
for w, fac in (("P1", f1), ("P2", f2)):
    gates = [const_gate(float(c)) for c in fac]
    for tag, sg in (("plus", pat), ("minus", [-s for s in pat])):
        g = draw_gain(); prim_g["%s-%s" % (w, tag)] = g
        emit("primary-%s-%s" % (w, tag), "primary", w, "primary", counts(gates, shared(g)), sg, gates, shared(g))
# 2 · volume-channel efficiency alone (on top of the shared gain), a pattern and its negation
hlo, hhi = D["volume_efficiency"]["extra_factor_range"]
fv = [1.0, rng.uniform(lo, hi), rng.uniform(lo, hi), 1.0]; gv = [const_gate(float(c)) for c in fv]; pv = pattern(); vol_h = {}
for tag, sg in (("plus", pv), ("minus", [-s for s in pv])):
    g = draw_gain(); h = float(rng.uniform(hlo, hhi)); vol_h[tag] = dict(gain=g, volume_factor=h)
    gains = [dict(V=g * h, L=g, Z=g)] * 4
    emit("volume-gain-%s" % tag, "volume_efficiency", "VE", "volume_efficiency", counts(gv, gains), sg, gv, gains)
# 3 · exact collision: gains (1, r, r^2) on (Z, L, V) in the middle gates against a true scale change by r there
rlo, rhi = D["gain_law_collision"]["r_range"]
base = [1.0, rng.uniform(0.8, 1.25), rng.uniform(0.8, 1.25), 1.0]; r = float(rng.uniform(rlo, rhi)); sc = pattern(); gc = draw_gain()
gX = [const_gate(float(c * (r if i in (1, 2) else 1.0))) for i, c in enumerate(base)]          # world X: scale r on the middle gates
gY = [const_gate(float(c)) for c in base]                                                     # world Y: no scale change
gainsX = shared(gc)
gainsY = [dict(V=gc * r * r, L=gc * r, Z=gc) if i in (1, 2) else dict(V=gc, L=gc, Z=gc) for i in range(4)]
nc = counts(gX, gainsX)                                                                      # drawn once, shared by X and Y
emit("gainlaw-X", "gain_law_collision", "X", "gain_law", nc, sc, gX, gainsX)
emit("gainlaw-Y", "gain_law_collision", "Y", "gain_law", nc, sc, gY, gainsY)
# 4 · exact collision: shared response of both target clocks, count channels held fixed
fs = float(rng.uniform(*D["shared_clock_response"]["f_range"])); gs = draw_gain(); base2 = [1.0, rng.uniform(0.8, 1.25), rng.uniform(0.8, 1.25), 1.0]
g2 = [const_gate(float(c)) for c in base2]; ss = pattern(); ns = counts(g2, shared(gs))
emit("shared-X", "shared_clock_response", "X", "shared_clock", ns, ss, g2, shared(gs))
emit("shared-Y", "shared_clock_response", "Y", "shared_clock", ns, ss, g2, shared(gs), f=fs)
# 5 · inhomogeneous transfer: a = c (1 + beta t) inside the middle gates, shared gain
blo, bhi = D["inhomogeneous_transfer"]["beta_range"]; beta = float(rng.uniform(blo, bhi))
cs = [1.0, rng.uniform(0.85, 1.2), rng.uniform(0.85, 1.2), 1.0]; gt = draw_gain(); st = pattern()
gi = [gate_integrals((lambda c: (lambda t, x: c * (1 + beta * t)))(float(c))) if i in (1, 2) else const_gate(float(c)) for i, c in enumerate(cs)]
emit("inhomogeneous", "transfer", "I", "transfer", counts(gi, shared(gt)), st, gi, shared(gt), extra=dict(beta=beta))
order = rng.permutation(len(routes)); routes = [routes[i] for i in order]
json.dump(dict(calibration=cal, routes=routes), open(pub, "w"), indent=2, sort_keys=True)
json.dump(truth, open(vault / "truth.json", "w"), indent=1, sort_keys=True)
json.dump(dict(primary_factors=dict(P1=f1, P2=f2), primary_gains=prim_g, volume_efficiency=dict(factors=fv, runs=vol_h),
               gain_law=dict(base=base, r=r, gain=gc), shared_clock=dict(base=base2, f=fs, gain=gs),
               transfer=dict(beta=beta, factors=cs, gain=gt)), open(vault / "pairing.json", "w"), indent=1, sort_keys=True)
for f in ("truth.json", "pairing.json"): print(f, hashlib.sha256((vault / f).read_bytes()).hexdigest())
