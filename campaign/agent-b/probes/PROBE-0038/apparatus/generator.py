#!/usr/bin/env python3
"""PROBE-0038 · Agent B's generator (fringe spacing against a same-grid reference arm, with the T628 count channels).
Usage: python3 apparatus/generator.py design.json <seed> <public.json> <vault dir>
Public: calibration rows, the frozen reference band, routes in the frozen schema, shuffled, opaque ids.  All fringe arrays
are in increasing physical bin order whatever the scan order.  Vault: truth.json, pairing.json.  Nothing public names a
case, a world, a gain, a wavelength, a pitch or a scan direction."""
import hashlib, json, math, pathlib, sys
import numpy as np
D = json.load(open(sys.argv[1])); P = D["parameters"]; seed = sys.argv[2]; pub = pathlib.Path(sys.argv[3])
vault = pathlib.Path(sys.argv[4]); vault.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(int(hashlib.sha256(("PROBE-0038|" + seed).encode()).hexdigest(), 16) % (2 ** 63))
N, nu0, an, g0, bn, sig = P["trials"], P["nuA0"], P["a_sign_response"], P["gB0"], P["b_sign_response"], P["phase_noise_cycles"]
Bc = P["reference_counts"]; FR = P["fringe"]; BINS = FR["bins"]; F_CAL = FR["reference_carrier_cycles_per_bin"]
nuA = lambda s: nu0 * (1 + an * s); gB = lambda s: g0 * (1 + bn * s)
STD, STRESS = FR["detector_standard"], FR["detector_stress"]

def detect(freq, phase, det, direction):
    """stateful detector: bins visited in scan order (direction +1 or -1) with unit dwell; Poisson arrivals uniform in each
    dwell; non-paralysable dead time carried across bins; counts returned in increasing physical bin order"""
    j = np.arange(BINS)
    lam = det["rate"] * (1 + det["contrast"] * np.cos(2 * math.pi * freq * (j - (BINS - 1) / 2) + phase)) + det["background"]
    counts = [0] * BINS; free = -1.0
    for step, b in enumerate(j if direction > 0 else j[::-1]):
        for t in np.sort(rng.random(rng.poisson(lam[b]))) + step:
            if t >= free: counts[b] += 1; free = t + det["tau"]
    return counts
def fringe(scale_over_lambda_pitch, det, direction=None, phase=None):
    """carrier f = a q / lambda in cycles per bin; F_CAL is the carrier of the calibration diamond (a = 1, nominal q and lambda)"""
    d = direction if direction is not None else int(rng.choice([-1, 1]))
    return detect(F_CAL * scale_over_lambda_pitch, rng.uniform(0, 2 * math.pi) if phase is None else phase, det, d)
def counts(scales, gains):
    """count channels as T628, homogeneous gates: means g_j b_j a^j"""
    return {"V": [int(rng.poisson(g["V"] * Bc["V"] * a * a)) for a, g in zip(scales, gains)],
            "L": [int(rng.poisson(g["L"] * Bc["L"] * a)) for a, g in zip(scales, gains)],
            "Z": [int(rng.poisson(g["Z"] * Bc["Z"])) for a, g in zip(scales, gains)]}
def clocks(scales, signs, f=1.0):
    taus = [2.0 * a for a in scales]
    cyc = sum(f * nuA(s) * t / 2 for t, s in zip(taus, signs)); H = sum(f * gB(s) * t / 2 for t, s in zip(taus, signs))
    return dict(cycles=float(cyc + rng.normal(0, sig)), survivors=int(rng.binomial(N, math.exp(-H))), true_cycles=cyc, true_hazard=H, taus=taus)
def rid(label): return hashlib.sha256(("id|%s|%s" % (seed, label)).encode()).hexdigest()[:20]
shared = lambda g: [dict(V=g, L=g, Z=g)] * 4
pattern = lambda: [int(s) for s in rng.choice([-1, 1], 4)]
draw_gain = lambda: float(rng.uniform(*P["gain_drift_range"]))
# calibration: reference diamonds; each fringe row and its phase-step partner share scan direction and baseline phase
cal = []
for i in range(P["calibration_pairs"]):
    for s in (-1, 1):
        c = clocks([1.0], [s]); n = counts([1.0], shared(1.0)); d = int(rng.choice([-1, 1])); ph = float(rng.uniform(0, 2 * math.pi))
        cal.append(dict(counts={k: v[0] for k, v in n.items()}, cycles=c["cycles"], sign=s, survived=c["survivors"], trials=N,
                        fringe=detect(F_CAL, ph, STD, d), fringe_phase_step=detect(F_CAL, ph + FR["phase_step_rad"], STD, d)))
routes, truth = [], {}
def emit(label, case, world, pair, payload, signs, scales, ref_scale, gains, extra, f=1.0):
    c = clocks(scales, signs, f); i = rid(label)
    routes.append(dict(id=i, sign=list(signs), trials=N, **payload))
    truth[i] = dict(label=label, case=case, world=world, pair=pair, signs=list(signs), scales=list(scales), reference_scale=ref_scale,
                    scale_ratios=[a / ref_scale for a in scales], gains=gains, clock_factor=f, extra=extra,
                    cycles=c["cycles"], survivors=c["survivors"], true_cycles=c["true_cycles"], true_hazard=c["true_hazard"], taus=c["taus"])
def payload(scales, gains, det=STD, lam=1.0, pitch=1.0, ref_scale=1.0):
    """fringe carrier for scale a: a * pitch / lambda (relative to calibration); reference arm of length ref_scale on the same grid and light"""
    return dict(counts=counts(scales, gains), fringe=[fringe(a * pitch / lam, det) for a in scales], reference_fringe=fringe(ref_scale * pitch / lam, det))
lo, hi = D["primary"]["middle_gate_factor_range"]; mid = lambda a, b: [1.0, float(rng.uniform(a, b)), float(rng.uniform(a, b)), 1.0]
# 1 · primary
while True:
    f1, f2 = mid(lo, hi), mid(lo, hi)
    if abs(sum(f1) / sum(f2) - 1) > D["primary"]["min_route_ratio_separation"]: break
pat = pattern()
for w, fac in (("P1", f1), ("P2", f2)):
    for tag, sg in (("plus", pat), ("minus", [-s for s in pat])):
        g = draw_gain(); emit("primary-%s-%s" % (w, tag), "primary", w, "primary", payload(fac, shared(g)), sg, fac, 1.0, shared(g), dict(gain=g))
# 2 · gain-law pair at a physical thinning g (counts coupled; fringes are each world's own)
g = P["gain_law"]["g"]; r = float(rng.uniform(*P["gain_law"]["r_range"])); base = mid(0.8, 1.25); sg = pattern()
sX = [c * (r if i in (1, 2) else 1.0) for i, c in enumerate(base)]
gY = [dict(V=g * r * r, L=g * r, Z=g) if i in (1, 2) else dict(V=g, L=g, Z=g) for i in range(4)]
nX = counts(sX, shared(g))
emit("gainlaw-X", "gain_law", "X", "gain_law", dict(counts=nX, fringe=[fringe(a, STD) for a in sX], reference_fringe=fringe(1.0, STD)), sg, sX, 1.0, shared(g), dict(r=r))
emit("gainlaw-Y", "gain_law", "Y", "gain_law", dict(counts=nX, fringe=[fringe(a, STD) for a in base], reference_fringe=fringe(1.0, STD)), sg, base, 1.0, gY, dict(r=r))
# 3 · detector stress: strong dead time and background at the signal level together, two runs
for k in (1, 2):
    fac = mid(lo, hi); gg = draw_gain()
    emit("stress-%d" % k, "stress", "S", "stress", payload(fac, shared(gg), det=STRESS), pattern(), fac, 1.0, shared(gg), dict(gain=gg))
# 4 · low contrast (refusal registered)
fac = mid(lo, hi); gg = draw_gain(); low = dict(STD, contrast=FR["low_contrast"])
emit("low-contrast", "low_contrast", "L", "low_contrast", payload(fac, shared(gg), det=low), pattern(), fac, 1.0, shared(gg), dict(gain=gg))
# 5a · exact collision: gates, reference arm and wavelength all x rc in world Y; counts follow a global rescaling (intensive
#      densities: gains (1, 1/rc, 1/rc^2)); the whole payload is drawn once and issued for both worlds
rc = float(rng.uniform(*P["coscaled_reference"]["r_range"])); b5 = mid(0.8, 1.25); s5 = pattern(); g5 = draw_gain()
p5 = payload(b5, shared(g5))
sY5 = [rc * a for a in b5]
emit("coscaled-X", "coscaled_reference", "X", "coscaled_reference", p5, s5, b5, 1.0, shared(g5), dict(rc=rc))
emit("coscaled-Y", "coscaled_reference", "Y", "coscaled_reference", p5, s5, sY5, rc, [dict(V=g5 / rc ** 2, L=g5 / rc, Z=g5)] * 4, dict(rc=rc, wavelength_factor=rc))
# 5b · exact collision: shared clock response (optical target and calibration fixed)
fs = float(rng.uniform(*P["shared_clock_response"]["f_range"])); b6 = mid(0.8, 1.25); s6 = pattern(); g6 = draw_gain(); p6 = payload(b6, shared(g6))
emit("shared-X", "shared_clock", "X", "shared_clock", p6, s6, b6, 1.0, shared(g6), dict(f=fs))
emit("shared-Y", "shared_clock", "Y", "shared_clock", p6, s6, b6, 1.0, shared(g6), dict(f=fs), f=fs)
# 6 · drifts seen by the same-grid reference (reference-free reading reported as a sensitivity)
dw = float(rng.uniform(*P["drift"]["factor_range"])); fac = mid(lo, hi); gg = draw_gain()
emit("drift-wavelength", "drift", "W", "drift", payload(fac, shared(gg), lam=dw), pattern(), fac, 1.0, shared(gg), dict(wavelength_factor=dw))
dp = float(rng.uniform(*P["drift"]["factor_range"])); fac = mid(lo, hi); gg = draw_gain()
emit("drift-pitch", "drift", "Q", "drift", payload(fac, shared(gg), pitch=1 / dp), pattern(), fac, 1.0, shared(gg), dict(pitch_factor=1 / dp))
order = rng.permutation(len(routes)); routes = [routes[i] for i in order]
json.dump(dict(calibration=cal, reference_band=FR["reference_band"], routes=routes), open(pub, "w"), indent=1, sort_keys=True)
json.dump(truth, open(vault / "truth.json", "w"), indent=1, sort_keys=True)
json.dump(dict(primary=dict(P1=f1, P2=f2), gain_law=dict(r=r, base=base), coscaled=dict(rc=rc, base=b5), shared=dict(f=fs, base=b6),
               drift=dict(wavelength=dw, pitch=1 / dp)), open(vault / "pairing.json", "w"), indent=1, sort_keys=True)
for f in ("truth.json", "pairing.json"): print(f, hashlib.sha256((vault / f).read_bytes()).hexdigest())
