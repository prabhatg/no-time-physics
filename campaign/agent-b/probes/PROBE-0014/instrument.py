"""Agent B · PROBE-0014 · event-level instrument with a wall exchange that the second, fifth and sixth pointers cannot see.

Derived from the PROBE-0012 instrument (campaign/agent-b/probes/PROBE-0012).  Changes: flights 2 to 4 of every route
take one of three orders, long-short-long (unexchanged), short-long-long (flights 2 and 3 exchanged, "x23") or
long-long-short (flights 3 and 4 exchanged, "x34"), each with a sealed probability of its own on each route; a fourth
nonabsorbing timer reads the third wall return; source cohorts link (second, fifth), (second, sixth), (third, fifth) or
(third, sixth) and never more than two pointers; cohorts whose spin is not analysed skip the phase integral.
Imports no forecast or scorer and holds no route-level spin constant.

  python3 instrument.py init CONFIG.json COMMITMENT.json [--rehearsal LABEL]
  python3 instrument.py commission CONFIG.json OUTDIR
  python3 instrument.py held CONFIG.json SEEDS.json OUTDIR

SEEDS.json = {"forecast_commit": 40 hex, "b_seed", "b_salt", "b_commitment", "a_seed", "a_salt", "a_commitment"};
each commitment is SHA-256(salt bytes + seed bytes); seeds and salts are 64 lowercase hex characters.
Held randomness: SHA-256("no-time-physics|PROBE-0014|held|" + forecast_commit + "|" + b_seed + "|" + a_seed).
Cohort assignment in the held issue: preparations 1 to 800,000 carry the (second, fifth) pair, 800,001 to 1,600,000
the (second, sixth) pair; then 30,000 coil-off controls with each pair.  No held particle carries the third pointer.
Units: seconds, metres, tesla, radians.  Every count is per issued preparation of its cohort; misses are their own
category.  Spin +1 is "plus along +X".
"""
import gzip, hashlib, json, math, re, secrets, sys
from pathlib import Path

import numpy as np

GRAVITY, APEX = 9.80665, 0.060
GYRO, GRADIENT = 1.83247e8, 0.76077e-6
PERIOD = math.sqrt(8 * APEX / GRAVITY)
LONG, SHORT = 1.12, 0.88
ROUTES = {"A": (1, LONG, SHORT, LONG, LONG, SHORT, SHORT, 1),          # long flights 2, 4, 5 when unexchanged
          "B": (1, LONG, SHORT, LONG, SHORT, LONG, SHORT, 1),          # long flights 2, 4, 6
          "C": (1, LONG, SHORT, LONG, SHORT, SHORT, LONG, 1)}          # long flights 2, 4, 7
ORDERS = ("", "-x23", "-x34")                                          # unexchanged; flights 2 and 3 exchanged; flights 3 and 4 exchanged
STATES = [k + o for k in "ABC" for o in ORDERS]
THRESHOLD = {"second": 2.00 * PERIOD, "third": 3.12 * PERIOD, "fifth": 5.12 * PERIOD, "sixth": 6.00 * PERIOD}   # early below, late at or above
RETURN_INDEX = {"second": 1, "third": 2, "fifth": 4, "sixth": 5}
POINTERS = ("second", "third", "fifth", "sixth")
LAUNCH_SPREAD = 1e-4
N_PAIR_HELD, N_CONTROL, N_PURE, N_SINGLE, N_PAIR, N_ANALYZER = 800_000, 30_000, 10_000, 20_000, 120_000, 30_000
PAIRS = {"25": ("second", "fifth"), "26": ("second", "sixth"), "35": ("third", "fifth"), "36": ("third", "sixth")}   # the only linked records
HELD_PAIRS = ("25", "26")
WEIGHT_RAW = (0.35, 0.65)               # public: three raw route weights uniform on this interval, then normalised; every route weight is between 0.21 and 0.48
X23_BAND = (0.10, 0.40)                 # public: every route draws its x23 probability from this band
X34_LOW, X34_HIGH = (0.08, 0.18), (0.30, 0.45)   # public: route A draws its x34 probability from the low band; of routes B and C one has exactly zero and the other draws from the high band, in a sealed order
STANDARDS = {"gradient_scale": (1.0, 0.003), "apex_scale": (1.0, 0.0004), "drive_frequency_scale": (1.0, 0.00003),
             "analyzer_zero_rad": (0.0, 0.003), "visibility": (0.90, 0.004), "spin_efficiency": (0.98, 0.001)}
for _p in POINTERS:
    STANDARDS.update({_p + "_coherence": (0.994, 0.001), _p + "_efficiency": (0.970, 0.0012),
                      _p + "_timing_sd_s": (0.01055, 0.0003), _p + "_zero_s": (0.0, 0.00025)})
GL_X, GL_W = np.polynomial.legendre.leggauss(24)
TRITS = ("early", "late", "missing")
SYM = b"EL?"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=1, allow_nan=False) + "\n")


def rng_for(material, channel):
    return np.random.default_rng(int.from_bytes(hashlib.sha256((material + "|PROBE-0014|" + channel).encode("ascii")).digest(), "big"))


def ideal(state):
    """The bin each pointer would read for a state with no timing noise."""
    return {"second": "early" if state.endswith("x23") else "late", "third": "late" if state.endswith("x34") else "early",
            "fifth": "late" if state[0] == "A" else "early", "sixth": "early" if state[0] == "C" else "late"}


def initialize(config_path, commitment_path, rehearsal=None):
    config_path, commitment_path = Path(config_path), Path(commitment_path)
    if config_path.exists() or commitment_path.exists():
        sys.exit("configuration or commitment already exists")
    if rehearsal is None:
        draw = lambda: secrets.randbelow(10 ** 9) / 10 ** 9
        gauss = lambda: math.sqrt(-2 * math.log(1 - draw())) * math.cos(math.tau * draw())
        seed, salt = secrets.token_hex(32), secrets.token_hex(32)
    else:
        r = np.random.default_rng(int.from_bytes(hashlib.sha256(("rehearsal|" + rehearsal).encode()).digest(), "big"))
        draw, gauss = (lambda: float(r.random())), (lambda: float(r.standard_normal()))
        seed, salt = digest(("rehearsal-seed|" + rehearsal).encode()), digest(("rehearsal-salt|" + rehearsal).encode())
    raw = [WEIGHT_RAW[0] + (WEIGHT_RAW[1] - WEIGHT_RAW[0]) * draw() for _ in range(3)]
    x23 = [X23_BAND[0] + (X23_BAND[1] - X23_BAND[0]) * draw() for _ in range(3)]
    low = X34_LOW[0] + (X34_LOW[1] - X34_LOW[0]) * draw()
    high = X34_HIGH[0] + (X34_HIGH[1] - X34_HIGH[0]) * draw()
    x34 = {"A": low, "B": high, "C": 0.0} if draw() < 0.5 else {"A": low, "B": 0.0, "C": high}      # sealed: which of B and C carries the exchange
    config = {"schema": "PROBE-0014-sealed-instrument", "rehearsal": rehearsal,
              "weights": {k: v / sum(raw) for k, v in zip("ABC", raw)},
              "x23_probability": dict(zip("ABC", x23)), "x34_probability": x34,
              "standards_z": {k: gauss() for k in STANDARDS}, "commissioning_seed": seed, "salt": salt}
    write_json(config_path, config)
    write_json(commitment_path, {"schema": "PROBE-0014-commitment", "config_sha256": digest(config_path.read_bytes()),
                                 "instrument_sha256": digest(Path(__file__).resolve().read_bytes())})


def truth(config):
    return {k: m + s * config["standards_z"][k] for k, (m, s) in STANDARDS.items()}


def accumulated_phase(d, harmonic, drive_phase, std):
    """gamma G * integral of z(t) cos(omega t + phase) over all eight flights, 24-point Gauss-Legendre per flight per particle."""
    if harmonic == 0:
        return np.zeros(len(d))
    omega = math.tau * harmonic / PERIOD * std["drive_frequency_scale"]
    start = np.cumsum(d, axis=1) - d
    out = np.zeros(len(d))
    for lo in range(0, len(d), 20_000):
        dd, t0 = d[lo:lo + 20_000], start[lo:lo + 20_000]
        s = dd[:, :, None] * (GL_X[None, None, :] + 1) / 2
        height = GRAVITY * s * (dd[:, :, None] - s) / 2
        angle = omega * (t0[:, :, None] + s) + drive_phase[lo:lo + 20_000, None, None]
        out[lo:lo + 20_000] = np.sum(height * np.cos(angle) * GL_W[None, None, :] * dd[:, :, None] / 2, axis=(1, 2))
    return GYRO * GRADIENT * std["gradient_scale"] * out


def cohort(n, config, material, label, harmonic=1, pure=None, pointers=POINTERS, analyse=True):
    """Simulate n particles.  pure = a state name for calibration cohorts; otherwise the sealed source.
    analyse=False: the analyzer is not read, the phase integral is skipped and no spin is returned."""
    std = truth(config)
    r = lambda ch: rng_for(material, label + "/" + ch)
    if pure is None:
        route = r("route").choice(3, n, p=np.array([config["weights"][k] for k in "ABC"]))
        u = r("order").random(n)
        p23 = np.array([config["x23_probability"][k] for k in "ABC"])[route]
        p34 = np.array([config["x34_probability"][k] for k in "ABC"])[route]
        order = np.where(u < p23, 1, np.where(u < p23 + p34, 2, 0))
    else:
        route, order = np.full(n, "ABC".index(pure[0])), np.full(n, ORDERS.index(pure[1:]))
    mult = np.array([ROUTES[k] for k in "ABC"])[route].copy()
    for which, (i, j) in ((1, (1, 2)), (2, (2, 3))):                       # x23 exchanges flights 2 and 3; x34 exchanges flights 3 and 4
        idx = np.flatnonzero(order == which)
        mult[idx, i], mult[idx, j] = mult[idx, j].copy(), mult[idx, i].copy()
    period = math.sqrt(8 * APEX * std["apex_scale"] / GRAVITY) * (1 + LAUNCH_SPREAD * r("launch").standard_normal(n))
    d = mult * period[:, None]
    returns = np.cumsum(d, axis=1)
    out, kept = {"route": route, "order": order}, np.ones(n, bool)
    for p in POINTERS:
        if p in pointers:
            g = r(p)
            reading = returns[:, RETURN_INDEX[p]] + std[p + "_zero_s"] + std[p + "_timing_sd_s"] * g.standard_normal(n)
            trit = (reading >= THRESHOLD[p]).astype(np.int8)
            trit[g.random(n) >= std[p + "_efficiency"]] = 2
            kept &= r(p + "-coherence").random(n) < std[p + "_coherence"]
        else:
            trit = np.full(n, 2, np.int8)
        out[p] = trit
    if analyse:
        phase = accumulated_phase(d, harmonic, math.tau * r("drive").random(n), std) + std["analyzer_zero_rad"]
        spin = np.where(r("projection").random(n) < (1 + std["visibility"] * np.where(kept, np.cos(phase), 0.0)) / 2, 1, -1).astype(np.int8)
        spin[r("spin-loss").random(n) >= std["spin_efficiency"]] = 0
        out["spin"] = spin
    return out


def trits(b):
    return {t: int(np.sum(b == i)) for i, t in enumerate(TRITS)}


def cell_index(c, pair):
    return c[pair[0]].astype(int) * 3 + c[pair[1]]


CELLS = ["%s_%s" % (a, b) for a in TRITS for b in TRITS]                   # (first pointer of the pair, second pointer of the pair)


def spin_summary(c):
    return {"issued": len(c["spin"]), "plus": int(np.sum(c["spin"] == 1)), "minus": int(np.sum(c["spin"] == -1)), "missing": int(np.sum(c["spin"] == 0))}


def line(label, *columns):
    return label.encode() + b"".join(b"\t" + col for col in columns) + b"\n"


def tr(b):
    return bytes(SYM[i] for i in b)


def sp(s):
    return bytes({1: 43, -1: 45, 0: 63}[int(x)] for x in s)


def finish(out, name, rows, raw, config_bytes, extra=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / (name + ".json"), rows)
    with (out / (name + "-events.tsv.gz")).open("wb") as target, gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as z:
        z.write(bytes(raw))
    prov = {"instrument_sha256": digest(Path(__file__).resolve().read_bytes()), "config_sha256": digest(config_bytes),
            "counts_sha256": digest((out / (name + ".json")).read_bytes()), "events_uncompressed_sha256": digest(bytes(raw))}
    prov.update(extra or {})
    write_json(out / (name + "-provenance.json"), prov)


def commission(config_path, out):
    config_bytes = Path(config_path).read_bytes()
    config = json.loads(config_bytes)
    m = config["commissioning_seed"]
    rows, raw = {"study": "PROBE-0014", "status": "public commissioning; not held", "pointer_calibration": {p: {} for p in POINTERS}}, bytearray()
    for state in STATES:                                                 # calibration controller: all nine programmed orders, one pointer at a time
        for p in POINTERS:
            c = cohort(N_PURE, config, m, "commission/pure/%s/%s" % (state, p), pure=state, pointers=(p,), analyse=False)
            raw += line("pure/%s/%s" % (state, p), tr(c[p]))
            rows["pointer_calibration"][p][state] = dict(trits(c[p]), issued=N_PURE, ideal=ideal(state)[p])
    for p in POINTERS:                                                   # the source with one pointer alone
        c = cohort(N_SINGLE, config, m, "commission/source-" + p + "-only", pointers=(p,), analyse=False)
        raw += line("source_%s_only" % p, tr(c[p]))
        rows["source_%s_only" % p] = dict(trits(c[p]), issued=N_SINGLE)
    for key, pair in PAIRS.items():                                       # two pointers on each particle, spin not analysed
        c = cohort(N_PAIR, config, m, "commission/source-pair-" + key, pointers=pair, analyse=False)
        raw += line("source_pair_" + key, *(tr(c[p]) for p in pair))
        ci = cell_index(c, pair)
        rows["source_pair_" + key] = {"issued": N_PAIR, "pointers": list(pair), "cells": {nm: int(np.sum(ci == i)) for i, nm in enumerate(CELLS)}}
    for key, ptrs in [("analyzer_coil_off_x_no_pointers", ())] + [("analyzer_coil_off_x_pair_" + k, PAIRS[k]) for k in HELD_PAIRS]:
        c = cohort(N_ANALYZER, config, m, "commission/" + key, harmonic=0, pure="A", pointers=ptrs)
        raw += line(key, sp(c["spin"]))
        rows[key] = spin_summary(c)
    finish(out, "commissioning", rows, raw, config_bytes)


def held(config_path, seeds_path, out):
    if (Path(out) / "held.json").exists():
        sys.exit("held records already issued; one issue only")
    config_bytes = Path(config_path).read_bytes()
    config, seeds = json.loads(config_bytes), json.loads(Path(seeds_path).read_text())
    if not re.fullmatch(r"[0-9a-f]{40}", seeds["forecast_commit"]):
        sys.exit("forecast commit must be 40 lowercase hex characters")
    for who in "ab":
        if not all(re.fullmatch(r"[0-9a-f]{64}", seeds[who + k]) for k in ("_seed", "_salt")):
            sys.exit("seed and salt of %s must be 64 lowercase hex characters" % who.upper())
        if digest(bytes.fromhex(seeds[who + "_salt"]) + bytes.fromhex(seeds[who + "_seed"])) != seeds[who + "_commitment"]:
            sys.exit("seed of %s does not match its commitment" % who.upper())
    m = digest(("no-time-physics|PROBE-0014|held|" + seeds["forecast_commit"] + "|" + seeds["b_seed"] + "|" + seeds["a_seed"]).encode("ascii"))
    rows, raw = {"study": "PROBE-0014", "status": "held; one issue only", "forecast_commit": seeds["forecast_commit"], "primary": {}, "controls": {}}, bytearray()
    hidden = {}
    for key in HELD_PAIRS:
        pair = PAIRS[key]
        c = cohort(N_PAIR_HELD, config, m, "held/primary-" + key, pointers=pair)
        raw += line("primary/" + key, *(tr(c[p]) for p in pair), sp(c["spin"]))
        ci = cell_index(c, pair)
        rows["primary"][key] = {"issued": N_PAIR_HELD, "pointers": list(pair), "cells": {nm: int(np.sum(ci == i)) for i, nm in enumerate(CELLS)},
                                "spin_plus": {nm: int(np.sum((ci == i) & (c["spin"] == 1))) for i, nm in enumerate(CELLS)},
                                "spin_minus": {nm: int(np.sum((ci == i) & (c["spin"] == -1))) for i, nm in enumerate(CELLS)},
                                "spin_missing": {nm: int(np.sum((ci == i) & (c["spin"] == 0))) for i, nm in enumerate(CELLS)}}
        state = c["route"] * 3 + c["order"]
        hidden[key] = {nm: int(np.sum(state == i)) for i, nm in enumerate(STATES)}
    for key in HELD_PAIRS:
        k = cohort(N_CONTROL, config, m, "held/control/coil-off-pair-" + key, harmonic=0, pointers=PAIRS[key])
        raw += line("control/coil_off_x_pair_" + key, sp(k["spin"]))
        rows["controls"]["coil_off_x_pair_" + key] = spin_summary(k)
    rows["total_issued"] = 2 * N_PAIR_HELD + 2 * N_CONTROL
    finish(out, "held", rows, raw, config_bytes, {"seeds_sha256": digest(Path(seeds_path).read_bytes())})
    write_json(Path(out) / "held-hidden-diagnostic.json", {"primary_state_counts": hidden, "held_seed_material_sha256": m})


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "init":
        initialize(a[1], a[2], a[4] if len(a) == 5 and a[3] == "--rehearsal" else None)
    elif len(a) == 3 and a[0] == "commission":
        commission(a[1], a[2])
    elif len(a) == 4 and a[0] == "held":
        held(a[1], a[2], a[3])
    else:
        sys.exit(__doc__)
