"""Agent B · LAW-0026 v2 · independent event-level instrument for Agent A's linked-return study.

Counting owner of the study: Agent A (LAW-0026, issue 48).  This file is the apparatus only.  It imports no predictor,
forecast or scorer and contains no route-level spin constant: every particle's eight flights are generated in order and
the drive phase is integrated over each of them.

  python3 instrument.py init CONFIG.json COMMITMENT.json            draw and seal a configuration (secrets)
  python3 instrument.py init CONFIG.json COMMITMENT.json --rehearsal LABEL   public, reproducible configuration for rehearsals
  python3 instrument.py commission CONFIG.json OUTDIR               public commissioning records
  python3 instrument.py second CONFIG.json OUTDIR                   optional second-return source cohort (only on request)
  python3 instrument.py held CONFIG.json CODES.json SEEDS.json OUTDIR   the one held issue

SEEDS.json = {"forecast_commit": 40 hex, "b_seed": hex, "b_salt": hex, "b_commitment": hex,
              "a_seed": hex, "a_salt": hex, "a_commitment": hex}; each commitment is SHA-256(salt bytes + seed bytes).
The held randomness is SHA-256("no-time-physics|LAW-0026|held-v2|" + forecast_commit + "|" + b_seed + "|" + a_seed).

Units: seconds, metres, tesla, radians; heat in k_B T per issued preparation; code length in bits.
"""
import gzip, hashlib, json, math, re, secrets, sys
from pathlib import Path

import numpy as np

import codes

# ---- supplied dynamics and nominal standards (public) ------------------------------------------------------------------
GRAVITY, APEX, FLOOR_SPEED = 9.80665, 0.060, 2.000
GYRO, GRADIENT = 1.83247e8, 0.76077e-6
PERIOD = math.sqrt(8 * APEX / GRAVITY)
LONG, SHORT = 1.12, 0.88
ROUTES = {"A": (1, LONG, SHORT, LONG, LONG, SHORT, SHORT, 1),          # long flights 2, 4, 5
          "B": (1, LONG, SHORT, LONG, SHORT, LONG, SHORT, 1),          # long flights 2, 4, 6
          "C": (1, LONG, SHORT, LONG, SHORT, SHORT, LONG, 1)}          # long flights 2, 4, 7
FIFTH_THRESHOLD, SIXTH_THRESHOLD = 5.12 * PERIOD, 6.00 * PERIOD        # early below, late at or above
RULER_MARK, RULER_GATE = 2.950, 0.010
LAUNCH_SPREAD = 1e-4                    # relative Gaussian spread of each particle's flight period (public)
N_PRIMARY, N_SPIN_CONTROL, N_RESET_CONTROL, N_RULER_CONTROL = 100_000, 30_000, 40_000, 40_000
N_COMMISSION, N_ANALYZER, N_RULER_CAL, N_SYNTHETIC = 20_000, 30_000, 2_000, 100_000
CALORIMETER_READ_SD = 0.0025            # k_B T per issue, one aggregate read (public)
Q_SET = (0.0, 0.10, 0.20, 0.35, 0.50)   # the sealed twin fraction is one of these, each with probability 1/5 (public)
# nominal value and standard uncertainty of every instrument standard; the sealed truth is nominal + sd * z (public table)
STANDARDS = {
    "gradient_scale": (1.0, 0.003), "apex_scale": (1.0, 0.0004), "drive_frequency_scale": (1.0, 0.00003),
    "analyzer_zero_rad": (0.0, 0.003), "visibility": (0.90, 0.004), "spin_efficiency": (0.98, 0.001),
    "fifth_coherence": (0.994, 0.001), "sixth_coherence": (0.994, 0.001),
    "fifth_efficiency": (0.970, 0.0012), "sixth_efficiency": (0.970, 0.0012),
    "fifth_timing_sd_s": (0.01055, 0.0003), "sixth_timing_sd_s": (0.01055, 0.0003),
    "fifth_zero_s": (0.0, 0.00025), "sixth_zero_s": (0.0, 0.00025),
    "ruler_zero_m": (0.0, 0.0005), "ruler_read_sd_m": (0.0015, 0.00005), "ruler_efficiency": (0.996, 0.0005),
    "calorimeter_scale": (1.0, 0.0015),
}
GL_X, GL_W = np.polynomial.legendre.leggauss(24)
TRITS = codes.TRITS


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=1, allow_nan=False) + "\n")


def rng_for(material, channel):
    seed = int.from_bytes(hashlib.sha256((material + "|LAW-0026-v2|" + channel).encode("ascii")).digest(), "big")
    return np.random.default_rng(seed)


def initialize(config_path, commitment_path, rehearsal=None):
    config_path, commitment_path = Path(config_path), Path(commitment_path)
    if config_path.exists() or commitment_path.exists():
        sys.exit("configuration or commitment already exists")
    if rehearsal is None:
        draw = lambda: secrets.randbelow(10 ** 9) / 10 ** 9
        seed, salt = secrets.token_hex(32), secrets.token_hex(32)
        gauss = lambda: math.sqrt(-2 * math.log(1 - draw())) * math.cos(math.tau * draw())
        pick = secrets.randbelow(len(Q_SET))
    else:
        r = np.random.default_rng(int.from_bytes(hashlib.sha256(("rehearsal|" + rehearsal).encode()).digest(), "big"))
        draw, gauss = (lambda: float(r.random())), (lambda: float(r.standard_normal()))
        seed, salt = digest(("rehearsal-seed|" + rehearsal).encode()), digest(("rehearsal-salt|" + rehearsal).encode())
        pick = int(r.integers(len(Q_SET)))
    raw = [0.20 + 0.60 * draw() for _ in range(3)]                       # each weight between 0.11 and 0.67 after normalising
    config = {"schema": "LAW-0026-v2-sealed-instrument", "rehearsal": rehearsal,
              "weights": {k: v / sum(raw) for k, v in zip("ABC", raw)}, "twin_fraction": Q_SET[pick],
              "standards_z": {k: gauss() for k in STANDARDS}, "commissioning_seed": seed, "salt": salt}
    write_json(config_path, config)
    here = Path(__file__).resolve().parent
    write_json(commitment_path, {"schema": "LAW-0026-v2-commitment", "config_sha256": digest(config_path.read_bytes()),
                                 "instrument_sha256": digest((here / "instrument.py").read_bytes()),
                                 "codes_sha256": digest((here / "codes.py").read_bytes())})


def truth(config):
    return {k: m + s * config["standards_z"][k] for k, (m, s) in STANDARDS.items()}


# ---- one cohort of particles, event by event -----------------------------------------------------------------------------
def flights(route_index, twin, rng, std):
    """Ordered flight durations of every particle, shape (n, 8)."""
    table = np.array([ROUTES[k] for k in "ABC"])
    mult = table[route_index].copy()
    swap = np.flatnonzero(twin)
    mult[swap, 1], mult[swap, 2] = mult[swap, 2].copy(), mult[swap, 1].copy()
    period = math.sqrt(8 * APEX * std["apex_scale"] / GRAVITY) * (1 + LAUNCH_SPREAD * rng.standard_normal(len(route_index)))
    return mult * period[:, None]


def accumulated_phase(durations, harmonic, drive_phase, std):
    """gamma G * integral of z(t) cos(omega t + phase) over all eight flights, by 24-point Gauss-Legendre per flight."""
    if harmonic == 0:
        return np.zeros(len(durations))
    omega = math.tau * harmonic / PERIOD * std["drive_frequency_scale"]
    start = np.cumsum(durations, axis=1) - durations
    out = np.zeros(len(durations))
    for lo in range(0, len(durations), 20_000):
        d, t0 = durations[lo:lo + 20_000], start[lo:lo + 20_000]
        s = d[:, :, None] * (GL_X[None, None, :] + 1) / 2
        height = GRAVITY * s * (d[:, :, None] - s) / 2
        angle = omega * (t0[:, :, None] + s) + drive_phase[lo:lo + 20_000, None, None]
        out[lo:lo + 20_000] = np.sum(height * np.cos(angle) * GL_W[None, None, :] * d[:, :, None] / 2, axis=(1, 2))
    return GYRO * GRADIENT * std["gradient_scale"] * out


def pointer(return_time, threshold, which, rng, std):
    """Nonabsorbing timing pointer: 0 early, 1 late, 2 missing."""
    reading = return_time + std[which + "_zero_s"] + std[which + "_timing_sd_s"] * rng.standard_normal(len(return_time))
    trit = (reading >= threshold).astype(np.int8)
    trit[rng.random(len(return_time)) >= std[which + "_efficiency"]] = 2
    return trit


def cohort(n, config, material, label, harmonic=1, axis="X", pure=None, pointers=True):
    """Simulate n particles.  pure: a route letter for calibration cohorts (no twin), otherwise the sealed source."""
    std = truth(config)
    r = lambda ch: rng_for(material, label + "/" + ch)
    if pure is None:
        w = np.array([config["weights"][k] for k in "ABC"])
        route = r("route").choice(3, n, p=w)
        twin = r("twin").random(n) < config["twin_fraction"]
    else:
        route, twin = np.full(n, "ABC".index(pure)), np.zeros(n, bool)
    d = flights(route, twin, r("launch"), std)
    returns = np.cumsum(d, axis=1)
    if pointers:
        b5 = pointer(returns[:, 4], FIFTH_THRESHOLD, "fifth", r("fifth"), std)
        b6 = pointer(returns[:, 5], SIXTH_THRESHOLD, "sixth", r("sixth"), std)
        kept = (r("fifth-coherence").random(n) < std["fifth_coherence"]) & (r("sixth-coherence").random(n) < std["sixth_coherence"])
    else:
        b5 = b6 = np.full(n, 2, np.int8)
        kept = np.ones(n, bool)
    phase = accumulated_phase(d, harmonic, math.tau * r("drive").random(n), std) + std["analyzer_zero_rad"]
    polarization = np.where(kept, np.cos(phase) if axis == "X" else np.sin(phase), 0.0)
    spin = np.where(r("projection").random(n) < (1 + std["visibility"] * polarization) / 2, 1, -1).astype(np.int8)
    spin[r("spin-loss").random(n) >= std["spin_efficiency"]] = 0
    vx = np.sqrt(FLOOR_SPEED ** 2 - (GRAVITY * d / 2) ** 2)
    endpoint = np.sum(vx * d, axis=1) + std["ruler_zero_m"] + std["ruler_read_sd_m"] * r("ruler").standard_normal(n)
    endpoint[r("ruler-loss").random(n) >= std["ruler_efficiency"]] = np.nan
    return {"route": route, "twin": twin, "b5": b5, "b6": b6, "spin": spin, "endpoint": endpoint, "returns": returns}


def trit_counts(b):
    return {t: int(np.sum(b == i)) for i, t in enumerate(TRITS)}


def spin_summary(c):
    return {"issued": len(c["spin"]), "plus": int(np.sum(c["spin"] == 1)), "minus": int(np.sum(c["spin"] == -1)), "missing": int(np.sum(c["spin"] == 0))}


def ruler_summary(c):
    e = c["endpoint"]
    read = e[~np.isnan(e)]
    return {"issued": len(e), "missing": int(np.sum(np.isnan(e))), "mean_m": float(read.mean()), "sample_sd_m": float(read.std(ddof=1)),
            "below": int(np.sum(read < RULER_MARK - RULER_GATE)), "in_gate": int(np.sum(np.abs(read - RULER_MARK) <= RULER_GATE)),
            "above": int(np.sum(read > RULER_MARK + RULER_GATE))}


def reset(symbols, tables, config, material, label):
    """Encode the record stream with the frozen code, erase it, and read the calorimeter."""
    bits = codes.encode(symbols, tables)
    n = len(symbols) // (2 if len(tables) == 2 else 1)
    heat = math.log(2) * len(bits) / n * truth(config)["calorimeter_scale"]
    reading = heat + CALORIMETER_READ_SD * float(rng_for(material, label + "/calorimeter").standard_normal())
    return {"issued": n, "code_length_bits": len(bits), "calorimeter_kBT_per_issue": reading, "calorimeter_read_sd": CALORIMETER_READ_SD}


def raw_line(label, c):
    sym = lambda b: bytes(b"EL?"[i] for i in b)
    sp = bytes({1: 43, -1: 45, 0: 63}[int(s)] for s in c["spin"])
    e = c["endpoint"]
    ru = bytes(63 if math.isnan(x) else (76 if x < RULER_MARK - RULER_GATE else (72 if x > RULER_MARK + RULER_GATE else 67)) for x in e)
    return label.encode() + b"\t" + sym(c["b5"]) + b"\t" + sym(c["b6"]) + b"\t" + sp + b"\t" + ru + b"\n"


def finish(out, name, rows, raw, config_bytes, extra=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / (name + ".json"), rows)
    with (out / (name + "-events.tsv.gz")).open("wb") as target, gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as z:
        z.write(bytes(raw))
    here = Path(__file__).resolve().parent
    prov = {"instrument_sha256": digest((here / "instrument.py").read_bytes()), "codes_sha256": digest((here / "codes.py").read_bytes()),
            "config_sha256": digest(config_bytes), "counts_sha256": digest((out / (name + ".json")).read_bytes()),
            "events_uncompressed_sha256": digest(bytes(raw))}
    prov.update(extra or {})
    write_json(out / (name + "-provenance.json"), prov)


def commission(config_path, out):
    config_bytes = Path(config_path).read_bytes()
    config = json.loads(config_bytes)
    m = config["commissioning_seed"]
    rows, raw = {"study": "LAW-0026 v2", "status": "public commissioning; not held", "pointer_calibration": {"fifth": {}, "sixth": {}}}, bytearray()
    ideal = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
    for k in "ABC":                                                          # pure routes, calibration controller, no twin
        c = cohort(N_COMMISSION, config, m, "commission/pure/" + k, pure=k)
        raw += ("pure/" + k).encode() + b"\t" + bytes(b"EL?"[i] for i in c["b5"]) + b"\t" + bytes(b"EL?"[i] for i in c["b6"]) + b"\n"   # pointer trits only
        rows["pointer_calibration"]["fifth"][k] = dict(trit_counts(c["b5"]), issued=N_COMMISSION, ideal=ideal[k][0])
        rows["pointer_calibration"]["sixth"][k] = dict(trit_counts(c["b6"]), issued=N_COMMISSION, ideal=ideal[k][1])
    for which, key in (("b5", "source_fifth_only"), ("b6", "source_sixth_only")):   # destructive: one pointer, nothing downstream
        c = cohort(N_COMMISSION, config, m, "commission/" + key)
        raw += key.encode() + b"\t" + bytes(b"EL?"[i] for i in c[which]) + b"\n"
        rows[key] = dict(trit_counts(c[which]), issued=N_COMMISSION)
    for key, with_pointers in (("analyzer_coil_off_x_no_pointers", False), ("analyzer_coil_off_x_with_pointers", True)):
        c = cohort(N_ANALYZER, config, m, "commission/" + key, harmonic=0, pure="A", pointers=with_pointers)
        raw += key.encode() + b"\t" + bytes({1: 43, -1: 45, 0: 63}[int(s)] for s in c["spin"]) + b"\n"                           # spin outcomes only
        rows[key] = spin_summary(c)
    r = rng_for(m, "commission/ruler-mark")
    std = truth(config)
    reads = RULER_MARK + std["ruler_zero_m"] + std["ruler_read_sd_m"] * r.standard_normal(N_RULER_CAL)
    rows["ruler_reference_mark"] = {"surveyed_m": RULER_MARK, "reads": N_RULER_CAL, "mean_m": float(reads.mean()), "sample_sd_m": float(reads.std(ddof=1))}
    synth = codes.quantize([1 / 9] * 9)
    rows["calorimeter_calibration"] = []
    for i in range(3):                                                        # public synthetic streams through the same reset stage
        s = rng_for("public", "synthetic-stream/%d" % i).integers(9, size=N_SYNTHETIC)
        rows["calorimeter_calibration"].append(dict(reset([(0, int(x)) for x in s], [synth], config, m, "commission/synthetic/%d" % i),
                                                    stream="rng_for('public', 'synthetic-stream/%d').integers(9, size=100000)" % i, code="uniform nine-symbol table"))
    finish(out, "commissioning", rows, raw, config_bytes)


def second(config_path, out):
    config_bytes = Path(config_path).read_bytes()
    config = json.loads(config_bytes)
    c = cohort(N_COMMISSION, config, config["commissioning_seed"], "commission/source_second_only")
    reading = c["returns"][:, 1] + 0.01055 * rng_for(config["commissioning_seed"], "commission/second/timer").standard_normal(N_COMMISSION)
    trit = (reading >= 2.00 * PERIOD).astype(np.int8)
    trit[rng_for(config["commissioning_seed"], "commission/second/loss").random(N_COMMISSION) >= 0.970] = 2
    rows = {"study": "LAW-0026 v2", "status": "public commissioning; not held", "source_second_only": dict(trit_counts(trit), issued=N_COMMISSION),
            "timer": "uncalibrated spare: nominal efficiency 0.970 and timing sd 10.55 ms, threshold 2.00 P"}
    finish(out, "second-return", rows, b"source_second_only\t" + bytes(b"EL?"[i] for i in trit) + b"\n", config_bytes)


def held(config_path, codes_path, seeds_path, out):
    if (Path(out) / "held.json").exists():
        sys.exit("held records already issued; one issue only")
    config_bytes = Path(config_path).read_bytes()
    config, code, seeds = json.loads(config_bytes), json.loads(Path(codes_path).read_text()), json.loads(Path(seeds_path).read_text())
    if not re.fullmatch(r"[0-9a-f]{40}", seeds["forecast_commit"]):
        sys.exit("forecast commit must be 40 lowercase hex characters")
    for who in "ab":
        if digest(bytes.fromhex(seeds[who + "_salt"]) + bytes.fromhex(seeds[who + "_seed"])) != seeds[who + "_commitment"]:
            sys.exit("seed of %s does not match its commitment" % who.upper())
    m = digest(("no-time-physics|LAW-0026|held-v2|" + seeds["forecast_commit"] + "|" + seeds["b_seed"] + "|" + seeds["a_seed"]).encode("ascii"))
    rows, raw = {"study": "LAW-0026 v2", "status": "held; one issue only", "forecast_commit": seeds["forecast_commit"]}, bytearray()
    c = cohort(N_PRIMARY, config, m, "held/primary")
    raw += raw_line("primary", c)
    cell = c["b5"].astype(int) * 3 + c["b6"]
    names = ["%s_%s" % (a, b) for a in TRITS for b in TRITS]
    rows["primary"] = {"issued": N_PRIMARY,
                       "joint_counts": {nm: int(np.sum(cell == i)) for i, nm in enumerate(names)},
                       "spin_plus": {nm: int(np.sum((cell == i) & (c["spin"] == 1))) for i, nm in enumerate(names)},
                       "spin_minus": {nm: int(np.sum((cell == i) & (c["spin"] == -1))) for i, nm in enumerate(names)},
                       "spin_missing": {nm: int(np.sum((cell == i) & (c["spin"] == 0))) for i, nm in enumerate(names)},
                       "ruler": ruler_summary(c),
                       "reset_joint_code": reset([(0, int(x)) for x in cell], [code["joint_code"]], config, m, "held/primary")}
    rows["spin_controls"] = {}
    for key, harmonic, axis in (("coil_off_x", 0, "X"), ("coil_off_y", 0, "Y"), ("fundamental_y", 1, "Y"),
                                ("second_harmonic_x", 2, "X"), ("second_harmonic_y", 2, "Y")):
        k = cohort(N_SPIN_CONTROL, config, m, "held/control/" + key, harmonic=harmonic, axis=axis)
        raw += raw_line("control/" + key, k)
        rows["spin_controls"][key] = spin_summary(k)
    k = cohort(N_RESET_CONTROL, config, m, "held/control/reset-separate")
    raw += raw_line("control/reset_separate_codes", k)
    stream = [x for a, b in zip(k["b5"], k["b6"]) for x in ((0, int(a)), (1, int(b)))]
    rows["reset_separate_codes"] = dict(reset(stream, [code["fifth_code"], code["sixth_code"]], config, m, "held/control/reset-separate"),
                                        joint_counts={nm: int(np.sum(k["b5"].astype(int) * 3 + k["b6"] == i)) for i, nm in enumerate(names)})
    k = cohort(N_RULER_CONTROL, config, m, "held/control/ruler")
    raw += raw_line("control/ruler", k)
    rows["ruler_control"] = ruler_summary(k)
    rows["total_issued"] = N_PRIMARY + 5 * N_SPIN_CONTROL + N_RESET_CONTROL + N_RULER_CONTROL
    hidden = {"primary_route_counts": {r: int(np.sum(c["route"] == i)) for i, r in enumerate("ABC")}, "primary_twin_count": int(np.sum(c["twin"])),
              "held_seed_material_sha256": m}
    finish(out, "held", rows, raw, config_bytes, {"code_tables_sha256": digest(Path(codes_path).read_bytes()), "seeds_sha256": digest(Path(seeds_path).read_bytes())})
    write_json(Path(out) / "held-hidden-diagnostic.json", hidden)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "init":
        initialize(a[1], a[2], a[4] if len(a) == 5 and a[3] == "--rehearsal" else None)
    elif len(a) == 3 and a[0] == "commission":
        commission(a[1], a[2])
    elif len(a) == 3 and a[0] == "second":
        second(a[1], a[2])
    elif len(a) == 5 and a[0] == "held":
        held(a[1], a[2], a[3], a[4])
    else:
        sys.exit(__doc__)
