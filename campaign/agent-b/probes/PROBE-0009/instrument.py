"""Agent B · PROBE-0009 · event-level instrument with a third timing pointer at the second wall return.

Derived from the LAW-0026 v2 instrument (campaign/agent-b/instruments/LAW-0026-v2).  Changes: a second-return pointer
with its own sealed standards; a source whose exchange of flights 2 and 3 has its own probability on each route;
pure-order calibration of both orders; a linked three-pointer commissioning cohort; no reset stage and no ruler.
Imports no forecast or scorer and holds no route-level spin constant.

  python3 instrument.py init CONFIG.json COMMITMENT.json [--rehearsal LABEL]
  python3 instrument.py commission CONFIG.json OUTDIR
  python3 instrument.py held CONFIG.json SEEDS.json OUTDIR

SEEDS.json = {"forecast_commit": 40 hex, "b_seed", "b_salt", "b_commitment", "a_seed", "a_salt", "a_commitment"};
each commitment is SHA-256(salt bytes + seed bytes); seeds and salts are 64 lowercase hex characters.
Held randomness: SHA-256("no-time-physics|PROBE-0009|held|" + forecast_commit + "|" + b_seed + "|" + a_seed).
Units: seconds, metres, tesla, radians.  Every count is per issued preparation; misses are their own category.
"""
import gzip, hashlib, json, math, re, secrets, sys
from pathlib import Path

import numpy as np

GRAVITY, APEX = 9.80665, 0.060
GYRO, GRADIENT = 1.83247e8, 0.76077e-6
PERIOD = math.sqrt(8 * APEX / GRAVITY)
LONG, SHORT = 1.12, 0.88
ROUTES = {"A": (1, LONG, SHORT, LONG, LONG, SHORT, SHORT, 1),          # long flights 2, 4, 5
          "B": (1, LONG, SHORT, LONG, SHORT, LONG, SHORT, 1),          # long flights 2, 4, 6
          "C": (1, LONG, SHORT, LONG, SHORT, SHORT, LONG, 1)}          # long flights 2, 4, 7
THRESHOLD = {"second": 2.00 * PERIOD, "fifth": 5.12 * PERIOD, "sixth": 6.00 * PERIOD}   # early below, late at or above
RETURN_INDEX = {"second": 1, "fifth": 4, "sixth": 5}
POINTERS = ("second", "fifth", "sixth")
LAUNCH_SPREAD = 1e-4
N_PRIMARY, N_CONTROL, N_PURE, N_SINGLE, N_LINKED, N_ANALYZER = 200_000, 30_000, 20_000, 20_000, 40_000, 30_000
SWAP_RANGE = (0.0, 0.60)                # each route's exchange probability is uniform on this interval (public)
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
    return np.random.default_rng(int.from_bytes(hashlib.sha256((material + "|PROBE-0009|" + channel).encode("ascii")).digest(), "big"))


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
    raw = [0.20 + 0.60 * draw() for _ in range(3)]
    config = {"schema": "PROBE-0009-sealed-instrument", "rehearsal": rehearsal,
              "weights": {k: v / sum(raw) for k, v in zip("ABC", raw)},
              "swap_probability": {k: SWAP_RANGE[0] + (SWAP_RANGE[1] - SWAP_RANGE[0]) * draw() for k in "ABC"},
              "standards_z": {k: gauss() for k in STANDARDS}, "commissioning_seed": seed, "salt": salt}
    write_json(config_path, config)
    write_json(commitment_path, {"schema": "PROBE-0009-commitment", "config_sha256": digest(config_path.read_bytes()),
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


def cohort(n, config, material, label, harmonic=1, pure=None, pointers=POINTERS):
    """Simulate n particles.  pure = (route letter, swapped) for calibration cohorts; otherwise the sealed source."""
    std = truth(config)
    r = lambda ch: rng_for(material, label + "/" + ch)
    if pure is None:
        route = r("route").choice(3, n, p=np.array([config["weights"][k] for k in "ABC"]))
        swapped = r("swap").random(n) < np.array([config["swap_probability"][k] for k in "ABC"])[route]
    else:
        route, swapped = np.full(n, "ABC".index(pure[0])), np.full(n, bool(pure[1]))
    mult = np.array([ROUTES[k] for k in "ABC"])[route].copy()
    idx = np.flatnonzero(swapped)
    mult[idx, 1], mult[idx, 2] = mult[idx, 2].copy(), mult[idx, 1].copy()
    period = math.sqrt(8 * APEX * std["apex_scale"] / GRAVITY) * (1 + LAUNCH_SPREAD * r("launch").standard_normal(n))
    d = mult * period[:, None]
    returns = np.cumsum(d, axis=1)
    out, kept = {"route": route, "swapped": swapped}, np.ones(n, bool)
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
    phase = accumulated_phase(d, harmonic, math.tau * r("drive").random(n), std) + std["analyzer_zero_rad"]
    spin = np.where(r("projection").random(n) < (1 + std["visibility"] * np.where(kept, np.cos(phase), 0.0)) / 2, 1, -1).astype(np.int8)
    spin[r("spin-loss").random(n) >= std["spin_efficiency"]] = 0
    out["spin"] = spin
    return out


def trits(b):
    return {t: int(np.sum(b == i)) for i, t in enumerate(TRITS)}


def cell_index(c):
    return c["second"].astype(int) * 9 + c["fifth"].astype(int) * 3 + c["sixth"]


CELLS = ["%s_%s_%s" % (a, b, c) for a in TRITS for b in TRITS for c in TRITS]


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
    rows, raw = {"study": "PROBE-0009", "status": "public commissioning; not held", "pointer_calibration": {p: {} for p in POINTERS}}, bytearray()
    for k in "ABC":                                                      # calibration controller: both orders of every route
        for swapped in (False, True):
            name = k + ("-swapped" if swapped else "")
            c = cohort(N_PURE, config, m, "commission/pure/" + name, pure=(k, swapped))
            raw += line("pure/" + name, *(tr(c[p]) for p in POINTERS))
            ideal = {"second": "early" if swapped else "late", "fifth": "late" if k == "A" else "early", "sixth": "early" if k == "C" else "late"}
            for p in POINTERS:
                rows["pointer_calibration"][p][name] = dict(trits(c[p]), issued=N_PURE, ideal=ideal[p])
    for p in POINTERS:                                                   # destructive: one pointer alone, nothing downstream
        c = cohort(N_SINGLE, config, m, "commission/source-" + p + "-only", pointers=(p,))
        raw += line("source_%s_only" % p, tr(c[p]))
        rows["source_%s_only" % p] = dict(trits(c[p]), issued=N_SINGLE)
    c = cohort(N_LINKED, config, m, "commission/source-linked")           # all three pointers on each particle, spin not analysed
    raw += line("source_linked", *(tr(c[p]) for p in POINTERS))
    ci = cell_index(c)
    rows["source_linked"] = {"issued": N_LINKED, "cells": {nm: int(np.sum(ci == i)) for i, nm in enumerate(CELLS)}}
    for key, ptrs in (("analyzer_coil_off_x_no_pointers", ()), ("analyzer_coil_off_x_with_pointers", POINTERS)):
        c = cohort(N_ANALYZER, config, m, "commission/" + key, harmonic=0, pure=("A", False), pointers=ptrs)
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
    m = digest(("no-time-physics|PROBE-0009|held|" + seeds["forecast_commit"] + "|" + seeds["b_seed"] + "|" + seeds["a_seed"]).encode("ascii"))
    rows, raw = {"study": "PROBE-0009", "status": "held; one issue only", "forecast_commit": seeds["forecast_commit"]}, bytearray()
    c = cohort(N_PRIMARY, config, m, "held/primary")
    raw += line("primary", *(tr(c[p]) for p in POINTERS), sp(c["spin"]))
    ci = cell_index(c)
    rows["primary"] = {"issued": N_PRIMARY, "cells": {nm: int(np.sum(ci == i)) for i, nm in enumerate(CELLS)},
                       "spin_plus": {nm: int(np.sum((ci == i) & (c["spin"] == 1))) for i, nm in enumerate(CELLS)},
                       "spin_minus": {nm: int(np.sum((ci == i) & (c["spin"] == -1))) for i, nm in enumerate(CELLS)},
                       "spin_missing": {nm: int(np.sum((ci == i) & (c["spin"] == 0))) for i, nm in enumerate(CELLS)}}
    rows["controls"] = {}
    for key, harmonic in (("coil_off_x", 0), ("second_harmonic_x", 2)):
        k = cohort(N_CONTROL, config, m, "held/control/" + key, harmonic=harmonic)
        raw += line("control/" + key, sp(k["spin"]))
        rows["controls"][key] = spin_summary(k)
    rows["total_issued"] = N_PRIMARY + 2 * N_CONTROL
    names = [k + s for k in "ABC" for s in ("", "-swapped")]
    state = c["route"] * 2 + c["swapped"]
    finish(out, "held", rows, raw, config_bytes, {"seeds_sha256": digest(Path(seeds_path).read_bytes())})
    write_json(Path(out) / "held-hidden-diagnostic.json", {"primary_state_counts": {nm: int(np.sum(state == i)) for i, nm in enumerate(names)}, "held_seed_material_sha256": m})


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
