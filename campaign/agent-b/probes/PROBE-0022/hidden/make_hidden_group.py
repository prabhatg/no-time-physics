"""Agent B · PROBE-0022 · sealed generator of the hidden contact law, the unit sizes and the apparatus truth.

Usage: python3 make_hidden_group.py DESIGN.json OUT.json [--rehearsal LAW | --seed N [--law LAW] [--scale X]]

Each hold is a stream of segments.  The public design fixes every stream's composition in units; this file draws
one unit size per pair (0.27 to 0.32 rad of Ramsey phase), so the two members of a pair have the same Ramsey total
by construction, and it draws the law by which the echo clock responds to a stream.

The Ramsey clock reads the total: ramsey_phase = sum of the segments.  It is additive by construction; the test is
of the echo clock against it.  The echo phase is rho * echo_drive, with

  additive   echo_drive = sum of segments
  winding    additive, plus one full turn of echo phase (2 pi / rho of drive) per junction between segments
  offset     additive, plus a fixed echo phase c per junction                  (depends on the number of segments)
  size       sum of g(segment), g(x) = x + a * max(0, x - 0.65 rad)            (depends on the sizes; every
             reference hold, at most about 0.6 rad, calibrates exactly as under the additive law)
  memory1    additive, plus b * k(previous segment, segment) for every segment after the first
  memory2    additive, plus b * k(segment two back, segment) for every segment after the second
  prefix     additive, plus a fixed echo phase kappa for every two-unit segment that begins after exactly two
             accumulated units (the kick of Agent A's LAW-0036, with a sealed size and sign): a memory of what has
             accumulated since the reset, which no reversal of a registered stream reveals
  memory3    additive, plus b * k(segment three back, segment)                 (coverage study only: no registered
             stream has four segments, so this law is outside the registered depth)
  k(p, s) = p * s * (p - s) / (0.3 rad)^2: antisymmetric, zero for equal segments, and not a telescoping sum.

A sealed draw (no flags) picks one of the seven laws above memory3 with equal probability.
--scale X (coverage study only) multiplies the drawn c, a, b and kappa by X, to find the size below which the instrument is silent.
"""
import json
import math
import os
import secrets
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CEILING, KREF = 0.65, 0.3
SEALED_LAWS = ("additive", "winding", "offset", "size", "memory1", "memory2", "prefix")
ALL_LAWS = SEALED_LAWS + ("memory3",)
REHEARSAL_ORDER = ("additive", "winding", "offset", "size", "memory1", "memory2", "memory3", "prefix")


def kernel(p, s):
    return p * s * (p - s) / KREF ** 2


def echo_drive(law, par, seg, rho, comp):
    base, m = sum(seg), len(seg)
    if law == "additive":
        return base
    if law == "winding":
        return base + (m - 1) * par["turns"] * 2 * math.pi / rho
    if law == "offset":
        return base + (m - 1) * par["c"] / rho
    if law == "size":
        return base + par["a"] * sum(max(0.0, x - CEILING) for x in seg)
    if law == "prefix":
        return base + par["kappa"] / rho * sum(1 for i in range(m) if comp[i] == 2 and sum(comp[:i]) == 2)
    depth = int(law[-1])
    return base + par["b"] * sum(kernel(seg[i - depth], seg[i]) for i in range(depth, m))


def build(design, seed, salt, rehearsal, law=None, scale=1.0):
    import make_hidden
    base = make_hidden.build(seed, salt, bool(rehearsal))
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(entropy=seed, spawn_key=(22,))))
    truth = base["truth"]
    drawn = SEALED_LAWS[int(rng.integers(len(SEALED_LAWS)))]
    law = law or drawn
    assert law in ALL_LAWS
    sign = lambda: 1.0 if rng.random() < 0.5 else -1.0
    par = {"turns": sign(), "c": sign() * float(rng.uniform(0.35, 0.8)), "a": sign() * float(rng.uniform(0.7, 1.3)), "b": sign() * float(rng.uniform(0.06, 0.14))}
    rho = float(rng.uniform(2.2, 2.6))
    par.update({k: par[k] * scale for k in ("c", "a", "b")})
    truth["hold"] = {"rho": rho, "field_noise": 0.005, "law": law, "law_parameters": par, "scale": scale, "reference_ceiling_rad": CEILING, "kernel_reference_rad": KREF,
                     "ramsey": {"contrast": float(rng.uniform(0.975, 0.992)), "phase_offset": float(0.01 * rng.standard_normal()), "missing": float(rng.uniform(0.025, 0.035))}}
    reference = {"R0": {"ramsey_phase": 0.0}}
    for i, x in enumerate((0.12, 0.24, 0.36, 0.48, 0.60)):
        reference["R%d" % (i + 1)] = {"ramsey_phase": float(x * (1 + 0.03 * rng.standard_normal()))}
    settings, pairs = {}, {}
    units = {name: float(rng.uniform(0.27, 0.32)) for name in sorted(design["pairs"]["registered"])}
    par["kappa"] = scale * sign() * float(rng.uniform(0.35, 0.8))
    for name, spec in sorted(design["pairs"]["registered"].items()):
        unit = units[name]
        total = float(unit * sum(spec["compositions"][0]))
        assert sum(spec["compositions"][0]) == sum(spec["compositions"][1])
        pairs[name] = list(spec["members"])
        for label, comp in zip(spec["members"], spec["compositions"]):
            seg = [unit * n for n in comp]
            settings[label] = {"ramsey_phase": total, "pair": name, "pair_kind": spec["contrast"], "composition": list(comp), "unit_rad": unit,
                               "segments_rad": seg, "echo_drive": float(echo_drive(law, par, seg, rho, comp))}
    return {"lane": "PROBE-0022", "agent": "B", "rehearsal": bool(rehearsal), "salt": salt, "seed": str(seed), "J": 1,
            "truth": truth, "reference_holds": reference, "settings": settings, "pairs": pairs}


if __name__ == "__main__":
    design = json.load(open(sys.argv[1]))
    args = sys.argv[3:]
    law = args[args.index("--law") + 1] if "--law" in args else None
    scale = float(args[args.index("--scale") + 1]) if "--scale" in args else 1.0
    if "--rehearsal" in args:
        law = args[args.index("--rehearsal") + 1]
        seed, salt, rehearsal = 20261230 + REHEARSAL_ORDER.index(law), "public-rehearsal", True
    elif "--seed" in args:
        seed, salt, rehearsal = int(args[args.index("--seed") + 1]), "coverage-study", False
    else:
        seed, salt, rehearsal = secrets.randbits(120), secrets.token_hex(32), False
    json.dump(build(design, seed, salt, rehearsal, law, scale), open(sys.argv[2], "w"), indent=1)
    print("wrote", sys.argv[2])
