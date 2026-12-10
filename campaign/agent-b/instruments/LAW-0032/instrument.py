"""Agent B · independent event-ordered apparatus for Agent A's LAW-0032 (two differently built counters on one stream).

No duration, period, rate, step counter or clock signal exists in this file.  The only order is serial order: the
source labels the quanta of a preparation 0, 1, 2, ...; relays pass them on; the scatterer and each counter change
state only when a quantum reaches them.  A counter's update reads its own state and its own capture, nothing else.
Imports no forecast and no scorer.

  python3 instrument.py init CONFIG.json COMMITMENT.json [--rehearsal LABEL]
  python3 instrument.py commission CONFIG.json OUTDIR
  python3 instrument.py held CONFIG.json SEEDS.json OUTDIR TRUTHDIR

One quantum, in order:
  source    issues it with a serial label; a blocked source issues none
  relays    `depth` absorb-and-re-emit exchanges.  Each loses the quantum with the sealed relay loss and, with the sealed
            mark probability, leaves it one mark lower in energy.  Return order `swapped` holds the first quantum of each
            consecutive pair in one more relay exchange and releases it after the second
  meter     non-absorbing; registers an incident quantum with its sealed efficiency; a miss changes nothing downstream
  scatter   two outputs.  P(branch A) = 1/2 + offset + slope x marks, then the sealed router: `memoryless`; `markov`
            (adds rho times +1 or -1 for the branch the previous quantum of this preparation took); or `block` (Agent A's
            stateful router: arrivals are taken in pairs, the number sent to A is drawn for the pair, and a mixed pair
            goes A then B or B then A by an orientation bit drawn at each reset)
  leak      with the sealed duplication probability the other branch receives a copy as well
  tap       on arms that carry it: registers (label, branch) of a delivery with its sealed efficiency, before capture
  counters  A is a three-state rotor: a capture advances it, the third returns it to the origin and ticks.  B is a
            two-stroke store: two captures fill the first pocket, which discharges; three fill the second, which
            discharges and ticks.  Each captures a delivery with its sealed efficiency; after a tick the next delivery
            is refused with its sealed dead probability.  A refused delivery is logged at that counter, never dropped.
            At a reset a counter keeps one stale quantum with its sealed reset-residue probability

SEEDS.json = {"forecast_commit": 40 hex, "b_seed", "b_salt", "b_commitment", "a_seed", "a_salt", "a_commitment"};
each commitment is SHA-256(salt bytes + seed bytes); seeds and salts are 64 lowercase hex characters.
Held randomness: SHA-256("no-time-physics|LAW-0032|held|" + forecast_commit + "|" + b_seed + "|" + a_seed).
Denominators: every issued quantum is in the truth ledger with exactly one transport fate (lost in a relay, or
incident) and, if incident, its meter flag, branch, copy, tap and capture flags.  Residues: a = 3 ticks_A + residue_A,
b = 5 ticks_B + residue_B, residue_B = fill + 2 in the second stroke.
"""
import gzip, hashlib, json, re, secrets, sys
from pathlib import Path

import numpy as np

LENGTHS = (4, 8, 16, 32, 64)                       # issued quanta per preparation, cycled in this order
LENGTHS_DOUBLE = (8, 16, 32, 64, 128)
PREPARATIONS, BLOCKED = 4000, 2000
CAL_PATH = {"depth": 2, "order": "fifo"}
PATHS = {"cal": CAL_PATH, "order": {"depth": 2, "order": "swapped"}, "depth": {"depth": 6, "order": "fifo"}}
HELD_ARMS = {"H0_blocked": {"path": "cal", "lengths": (0,), "preparations": BLOCKED},
             "H1_double_N": {"path": "cal", "lengths": LENGTHS_DOUBLE, "preparations": PREPARATIONS},
             "H2_changed_order": {"path": "order", "lengths": LENGTHS, "preparations": PREPARATIONS},
             "H3_changed_depth": {"path": "depth", "lengths": LENGTHS, "preparations": PREPARATIONS},
             "H4_calibration_path": {"path": "cal", "lengths": LENGTHS, "preparations": PREPARATIONS}}
BENCH_PREPARATIONS, BENCH_LENGTH, MARK_LEVELS, MARK_BENCH_QUANTA = 2000, 32, (0, 1, 2, 3, 4, 5, 6), 30000
# Public ranges of the sealed parameters; `off` is the public probability that a possible violation is exactly absent.
RANGES = {"relay_loss": (0.005, 0.02), "mark_probability": (0.3, 0.7), "meter_efficiency": (0.95, 0.99), "tap_efficiency": (0.97, 0.995),
          "trim": (-0.0015, 0.0015), "capture": (0.992, 1.0),
          "depth_contrast": {"off": 0.6, "magnitude": (0.01, 0.03)},          # change of P(A) from the calibration path to the deeper path
          "router": {"memoryless": 0.6, "markov": 0.2, "block": 0.2, "rho": (0.03, 0.08)},
          "duplication": {"off": 0.8, "magnitude": (0.005, 0.02)},
          "reset_residue": {"off": 0.85, "magnitude": (0.002, 0.01)},
          "dead_after_tick": {"off": 0.5, "magnitude": (0.02, 0.10)}}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=1, allow_nan=False) + "\n")


def rng_for(material, channel):
    return np.random.default_rng(int.from_bytes(hashlib.sha256((material + "|LAW-0032|" + channel).encode("ascii")).digest(), "big"))


def initialize(config_path, commitment_path, rehearsal=None):
    config_path, commitment_path = Path(config_path), Path(commitment_path)
    if config_path.exists() or commitment_path.exists():
        sys.exit("configuration or commitment already exists")
    if rehearsal is None:
        draw = lambda: secrets.randbelow(10 ** 9) / 10 ** 9
        seed, salt = secrets.token_hex(32), secrets.token_hex(32)
    else:
        r = np.random.default_rng(int.from_bytes(hashlib.sha256(("rehearsal|" + rehearsal).encode()).digest(), "big"))
        draw = lambda: float(r.random())
        seed, salt = digest(("rehearsal-seed|" + rehearsal).encode()), digest(("rehearsal-salt|" + rehearsal).encode())
    uni = lambda lo_hi: lo_hi[0] + (lo_hi[1] - lo_hi[0]) * draw()
    sign = lambda: 1.0 if draw() < 0.5 else -1.0
    maybe = lambda spec: 0.0 if draw() < spec["off"] else uni(spec["magnitude"])
    mu = uni(RANGES["mark_probability"])
    contrast = maybe(RANGES["depth_contrast"]) * sign()
    slope = contrast / ((PATHS["depth"]["depth"] - CAL_PATH["depth"]) * mu)                  # per mark
    u = draw()
    kind = "memoryless" if u < RANGES["router"]["memoryless"] else "markov" if u < RANGES["router"]["memoryless"] + RANGES["router"]["markov"] else "block"
    config = {"schema": "LAW-0032-sealed-apparatus", "rehearsal": rehearsal,
              "relay_loss": uni(RANGES["relay_loss"]), "mark_probability": mu, "meter_efficiency": uni(RANGES["meter_efficiency"]),
              "tap_efficiency": uni(RANGES["tap_efficiency"]),
              "scatter_offset": uni(RANGES["trim"]) - slope * CAL_PATH["depth"] * mu,       # trimmed to balance on the calibration path, within the trim range
              "scatter_slope_per_mark": slope,
              "router": {"kind": kind, "rho": uni(RANGES["router"]["rho"]) * sign() if kind == "markov" else 0.0},
              "duplication": maybe(RANGES["duplication"]),
              "capture": {"A": uni(RANGES["capture"]), "B": uni(RANGES["capture"])},
              "dead_after_tick": {"A": maybe(RANGES["dead_after_tick"]), "B": maybe(RANGES["dead_after_tick"])},
              "reset_residue": {"A": maybe(RANGES["reset_residue"]), "B": maybe(RANGES["reset_residue"])},
              "commissioning_seed": seed, "salt": salt}
    write_json(config_path, config)
    write_json(commitment_path, {"schema": "LAW-0032-apparatus-commitment", "config_sha256": digest(config_path.read_bytes()),
                                 "instrument_sha256": digest(Path(__file__).resolve().read_bytes())})


def rotor(state, captured):
    """Three-state rotor.  Reads its own position and its own capture.  Returns the new position and whether it ticked."""
    position = state + captured
    ticked = position == 3
    return np.where(ticked, 0, position), ticked


def two_stroke(stroke, fill, captured):
    """Two-stroke store (2 then 3).  Reads its own stroke, fill and capture.  Returns the new stroke and fill and whether it ticked."""
    fill = fill + captured
    discharge = (stroke == 0) & (fill == 2)
    ticked = (stroke == 1) & (fill == 3)
    return np.where(discharge, 1, np.where(ticked, 0, stroke)), np.where(discharge | ticked, 0, fill), ticked


def transport(lengths, path, config, r):
    """Source and relays.  Returns per issued quantum: issued mask, alive mask, marks, and the arrival order of labels."""
    n, width = len(lengths), int(max(lengths.max(), 1))
    label = np.broadcast_to(np.arange(width), (n, width))
    issued = label < lengths[:, None]
    exchanges = np.full((n, width), path["depth"])
    order = label.copy()
    if path["order"] == "swapped":                                         # (1, 0, 3, 2, ...): the first of each pair waits in one more relay
        exchanges = exchanges + (label % 2 == 0)
        order = label + 1 - 2 * (label % 2)
    alive = issued & (r("relay").random((n, width)) < (1 - config["relay_loss"]) ** exchanges)
    marks = r("marks").binomial(exchanges, config["mark_probability"])
    return issued, alive, marks, order


def scatter(alive, marks, order, config, r, programmed_marks=None):
    """The scatterer, in arrival order.  Returns branch (0 = A, 1 = B, -1 = did not arrive) per label."""
    n, width = alive.shape
    kind, rho = config["router"]["kind"], config["router"]["rho"]
    u = r("route").random((n, width))
    orientation = r("orientation").random(n) < 0.5                         # block router only: drawn at each reset
    branch = np.full((n, width), -1, np.int8)
    previous, pending, rows = np.zeros(n), np.full(n, -1, np.int8), np.arange(n)
    for j in range(width):
        lab = order[:, j]
        here = alive[rows, lab]
        m = marks[rows, lab] if programmed_marks is None else programmed_marks
        p = np.clip(0.5 + config["scatter_offset"] + config["scatter_slope_per_mark"] * m, 0.001, 0.999)
        if kind == "block":
            first = here & (pending < 0)
            k = (u[rows, lab] < p * p).astype(int) * 2 + ((u[rows, lab] >= p * p) & (u[rows, lab] < p * p + 2 * p * (1 - p)))   # number of the pair sent to A
            mixed_first_a = orientation
            mine = np.where(k == 2, 0, np.where(k == 0, 1, np.where(mixed_first_a, 0, 1)))
            other = np.where(k == 2, 0, np.where(k == 0, 1, np.where(mixed_first_a, 1, 0)))
            second = here & (pending >= 0)
            b = np.where(first, mine, np.where(second, pending, -1))
            pending = np.where(first, other, np.where(second, -1, pending)).astype(np.int8)
        else:
            b = np.where(here, (u[rows, lab] >= np.clip(p + rho * previous, 0.001, 0.999)).astype(int), -1)
            previous = np.where(here, 1 - 2 * b, previous) if kind == "markov" else previous
        branch[rows, lab] = b
    return branch


def run(lengths, path, config, material, label, tap=False, programmed_marks=None, direct=None):
    """One arm.  direct = "A" or "B" feeds every issued quantum straight to that counter (reader bench)."""
    r = lambda ch: rng_for(material, label + "/" + ch)
    lengths = np.asarray(lengths)
    n = len(lengths)
    issued, alive, marks, order = transport(lengths, path, config, r)
    width = alive.shape[1]
    hit = alive & (r("meter").random((n, width)) < config["meter_efficiency"])
    if direct is None:
        branch = scatter(alive, marks, order, config, r, programmed_marks)
    else:
        branch = np.where(alive, "AB".index(direct), -1).astype(np.int8)
    copy = (branch >= 0) & (r("leak").random((n, width)) < config["duplication"]) & (direct is None)
    tapped = {"A": np.zeros((n, width), bool), "B": np.zeros((n, width), bool)}
    captured = {"A": np.zeros((n, width), bool), "B": np.zeros((n, width), bool)}
    delivered = {"A": (branch == 0) | (copy & (branch == 1)), "B": (branch == 1) | (copy & (branch == 0))}
    state = {"A": (r("reset-A").random(n) < config["reset_residue"]["A"]).astype(int),
             "B": [np.zeros(n, int), (r("reset-B").random(n) < config["reset_residue"]["B"]).astype(int)]}
    ticks, refused, dead, rows = {"A": np.zeros(n, int), "B": np.zeros(n, int)}, {"A": np.zeros(n, int), "B": np.zeros(n, int)}, {"A": np.zeros(n, bool), "B": np.zeros(n, bool)}, np.arange(n)
    uc, ud, ut = {c: r("capture-" + c).random((n, width)) for c in "AB"}, {c: r("dead-" + c).random((n, width)) for c in "AB"}, {c: r("tap-" + c).random((n, width)) for c in "AB"}
    for j in range(width):
        lab = order[:, j]
        for c in "AB":
            here = delivered[c][rows, lab]
            tapped[c][rows, lab] = here & tap & (ut[c][rows, lab] < config["tap_efficiency"])
            got = here & (uc[c][rows, lab] < config["capture"][c]) & ~(dead[c] & (ud[c][rows, lab] < config["dead_after_tick"][c]))
            captured[c][rows, lab] = got
            refused[c] += here & ~got
            if c == "A":
                state["A"], ticked = rotor(state["A"], got.astype(int))
            else:
                state["B"][0], state["B"][1], ticked = two_stroke(state["B"][0], state["B"][1], got.astype(int))
            ticks[c] += ticked
            dead[c] = np.where(here, ticked, dead[c])
    return {"lengths": lengths, "issued": issued, "alive": alive, "marks": marks, "order": order, "hit": hit, "branch": branch, "copy": copy,
            "tapped": tapped, "captured": captured, "meter_hits": hit.sum(axis=1), "ticks": ticks, "refused": refused,
            "residue": {"A": state["A"], "B": state["B"][1] + 2 * state["B"][0]}}


def schedule(lengths, preparations):
    return np.array([lengths[i % len(lengths)] for i in range(preparations)])


def tap_tokens(c, i):
    """Tap record of preparation i in arrival order: label and branch of every registered delivery, e.g. 3A 2B 5B."""
    out = []
    for lab in c["order"][i]:
        out += ["%d%s" % (lab, ch) for ch in "AB" if c["tapped"][ch][i, lab]]
    return " ".join(out)


def public_rows(arm, c, tap):
    """Per preparation: what the experimenter reads.  No truth."""
    head = "arm\tpreparation\tissued\tmeter_hits\tticks_A\tresidue_A\trefused_A\tticks_B\tresidue_B\trefused_B\ttap\n"
    rows = ["%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\n" % (arm, i, c["lengths"][i], c["meter_hits"][i], c["ticks"]["A"][i], c["residue"]["A"][i], c["refused"]["A"][i],
                                                            c["ticks"]["B"][i], c["residue"]["B"][i], c["refused"]["B"][i], tap_tokens(c, i) if tap else "-") for i in range(len(c["lengths"]))]
    return head, rows


def truth_rows(arm, c):
    """ID-linked incident truth ledger: one line per issued quantum.  Escrowed; never read by a counter."""
    rows = []
    for i in range(len(c["lengths"])):
        for lab in range(int(c["lengths"][i])):
            if not c["alive"][i, lab]:
                rows.append("%s\t%d\t%d\tlost_in_relay\t%d\t-\t-\t-\t-\t-\n" % (arm, i, lab, c["marks"][i, lab]))
            else:
                b = "AB"[c["branch"][i, lab]]
                rows.append("%s\t%d\t%d\tincident\t%d\t%d\t%s\t%d\t%s\t%s\n" % (arm, i, lab, c["marks"][i, lab], c["hit"][i, lab], b, c["copy"][i, lab],
                            "".join(ch for ch in "AB" if c["captured"][ch][i, lab]) or "none", "".join(ch for ch in "AB" if c["tapped"][ch][i, lab]) or "none"))
    return rows


def summary(c):
    a = 3 * c["ticks"]["A"] + c["residue"]["A"]
    b = 5 * c["ticks"]["B"] + c["residue"]["B"]
    by = {}
    for L in sorted(set(c["lengths"].tolist())):
        k = c["lengths"] == L
        by[str(L)] = {"preparations": int(k.sum()), "a": int(a[k].sum()), "b": int(b[k].sum()), "refused_A": int(c["refused"]["A"][k].sum()), "refused_B": int(c["refused"]["B"][k].sum()),
                      "ticks_A": int(c["ticks"]["A"][k].sum()), "ticks_B": int(c["ticks"]["B"][k].sum()), "meter_hits": int(c["meter_hits"][k].sum()),
                      "sum_squared_a_minus_b": int(((a[k] + c["refused"]["A"][k] - b[k] - c["refused"]["B"][k]) ** 2).sum())}
    return {"preparations": int(len(c["lengths"])), "issued": int(c["lengths"].sum()), "meter_hits": int(c["meter_hits"].sum()),
            "a": int(a.sum()), "b": int(b.sum()), "ticks_A": int(c["ticks"]["A"].sum()), "ticks_B": int(c["ticks"]["B"].sum()),
            "refused_A": int(c["refused"]["A"].sum()), "refused_B": int(c["refused"]["B"].sum()), "by_length": by}


def finish(out, name, rows, raw, config_bytes, extra=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / (name + ".json"), rows)
    data = "".join(raw).encode()
    with (out / (name + "-events.tsv.gz")).open("wb") as target, gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as z:
        z.write(data)
    prov = {"instrument_sha256": digest(Path(__file__).resolve().read_bytes()), "config_sha256": digest(config_bytes),
            "counts_sha256": digest((out / (name + ".json")).read_bytes()), "events_uncompressed_sha256": digest(data)}
    prov.update(extra or {})
    write_json(out / (name + "-provenance.json"), prov)


def commission(config_path, out):
    config_bytes = Path(config_path).read_bytes()
    config = json.loads(config_bytes)
    m = config["commissioning_seed"]
    rows, raw = {"study": "LAW-0032", "status": "public commissioning; not held", "path_bench": {}, "scatter_bench": {}, "reader_bench": {}}, []
    bench = np.full(BENCH_PREPARATIONS, BENCH_LENGTH)
    for name, path in PATHS.items():                                      # every path into a calorimeter that counts deliveries and reads their marks
        c = run(bench, path, config, m, "commission/path/" + name, direct="A")
        hist = np.bincount(c["marks"][c["alive"]], minlength=9)
        rows["path_bench"][name] = {"path": path, "issued": int(c["lengths"].sum()), "delivered": int(c["alive"].sum()), "meter_hits": int(c["meter_hits"].sum()),
                                    "marks_of_delivered": {str(k): int(v) for k, v in enumerate(hist)}}
    for mark in MARK_LEVELS:                                               # quanta of a programmed mark straight into the scatterer; branch calorimeters, totals only
        c = run(np.full(MARK_BENCH_QUANTA // 4, 4), {"depth": 0, "order": "fifo"}, config, m, "commission/scatter/%d" % mark, programmed_marks=mark)
        rows["scatter_bench"][str(mark)] = {"issued": int(c["lengths"].sum()), "to_A": int((c["branch"] == 0).sum() + (c["copy"] & (c["branch"] == 1)).sum()),
                                            "to_B": int((c["branch"] == 1).sum() + (c["copy"] & (c["branch"] == 0)).sum())}
    for counter in "AB":                                                   # each counter fed directly with a known issue
        c = run(schedule(LENGTHS, BENCH_PREPARATIONS), {"depth": 0, "order": "fifo"}, config, m, "commission/reader/" + counter, direct=counter)
        head, lines = public_rows("reader_bench_" + counter, c, False)
        raw += [head] + lines
        rows["reader_bench"][counter] = summary(c)
    c = run(schedule(LENGTHS, PREPARATIONS), CAL_PATH, config, m, "commission/calibration")     # the balanced calibration arm: full apparatus, no tap
    head, lines = public_rows("C_calibration", c, False)
    raw += [head] + lines
    rows["calibration_arm"] = dict(summary(c), path=CAL_PATH, lengths=list(LENGTHS))
    rows["arms"] = {k: {"path": PATHS[v["path"]], "lengths": list(v["lengths"]), "preparations": v["preparations"], "tap": k != "H0_blocked"} for k, v in HELD_ARMS.items()}
    finish(out, "commissioning", rows, raw, config_bytes)


def held(config_path, seeds_path, out, truth_dir):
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
    m = digest(("no-time-physics|LAW-0032|held|" + seeds["forecast_commit"] + "|" + seeds["b_seed"] + "|" + seeds["a_seed"]).encode("ascii"))
    rows, raw, truth = {"study": "LAW-0032", "status": "held; one issue only", "forecast_commit": seeds["forecast_commit"], "arms": {}}, [], ["arm\tpreparation\tlabel\ttransport\tmarks\tmeter_hit\tbranch\tcopy\tcaptured_by\ttapped_on\n"]
    for arm, spec in HELD_ARMS.items():
        tap = arm != "H0_blocked"
        c = run(schedule(spec["lengths"], spec["preparations"]), PATHS[spec["path"]], config, m, "held/" + arm, tap=tap)
        head, lines = public_rows(arm, c, tap)
        raw += ([head] if not raw else []) + lines
        truth += truth_rows(arm, c)
        rows["arms"][arm] = dict(summary(c), path=PATHS[spec["path"]], lengths=list(spec["lengths"]), tap=tap)
    truth_bytes = "".join(truth).encode()
    Path(truth_dir).mkdir(parents=True, exist_ok=True)
    with (Path(truth_dir) / "held-truth-ledger.tsv.gz").open("wb") as target, gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as z:
        z.write(truth_bytes)
    finish(out, "held", rows, raw, config_bytes, {"seeds_sha256": digest(Path(seeds_path).read_bytes()), "truth_ledger_uncompressed_sha256": digest(truth_bytes),
                                                  "held_seed_material_sha256": m})


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "init":
        initialize(a[1], a[2], a[4] if len(a) == 5 and a[3] == "--rehearsal" else None)
    elif len(a) == 3 and a[0] == "commission":
        commission(a[1], a[2])
    elif len(a) == 5 and a[0] == "held":
        held(a[1], a[2], a[3], a[4])
    else:
        sys.exit(__doc__)
