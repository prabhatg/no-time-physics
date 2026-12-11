#!/usr/bin/env python3
"""PROBE-0033 · apparatus: the sealed family of worlds and the generator of count records.
Durations, rates and the environment exist only inside this file.  Nothing here is read by the predictor.
A world is drawn from a seed by draw_hidden(); issue() turns it into: a public record (training counts for every clock,
held-out counts for the probe clocks), a sealed record (held-out counts of the other clocks) and the noiseless truth."""
import hashlib, math, random

DIRS = ("density", "temperature", "field", "length")
MENU = {  # exponents of the rate on (density, temperature, field, length)
    "atomic line A": (0, 0, 0, 0), "atomic line B": (0, 0, 0, 0), "plasma oscillation": (0.5, 0, 0, 0), "electron cyclotron": (0, 0, 1, 0), "ion cyclotron": (0, 0, 1, 0),
    "Alfven transit": (-0.5, 0, 1, -1), "acoustic cavity": (0, 0.5, 0, -1), "ion-acoustic transit": (0, 0.5, 0, -1), "collisional relaxation": (1, -1.5, 0, 0),
    "viscous decay": (-1, 2.5, 0, -2), "light transit": (0, 0, 0, -1), "upper hybrid": None}


def draw_hidden(seed):
    """All sealed choices of one world, as a plain dict."""
    rng = random.Random("PROBE-0033 world|%s" % seed); C = rng.randint(8, 11); names = rng.sample(sorted(k for k in MENU if MENU[k] is not None), C)
    if rng.random() < 0.3: names[rng.randrange(C)] = "upper hybrid"
    rng.shuffle(names)
    moved = sorted(rng.sample(range(4), rng.choice([1, 2, 2, 3, 3, 4]))); tie = rng.random() < 0.5 and 0 in moved and 1 not in moved      # temperature follows density along an adiabat
    kind = rng.choice(["in span", "off the tie", "off the tie", "new direction", "wider range"] if tie else ["in span", "in span", "new direction", "new direction", "wider range"])
    unmoved = [d for d in range(4) if d not in moved and not (tie and d == 1)]
    if kind == "new direction" and not unmoved: kind = "in span"
    h = dict(seed=str(seed), clocks=names, S=rng.randint(10, 16), H=8, K=6, moved=moved, tie=bool(tie), tie_exponent=2.0 / 3.0, held_out=kind,
             new_direction=rng.choice(unmoved) if kind == "new direction" else None, sigma=[math.exp(rng.uniform(math.log(1e-4), math.log(6e-4))) for _ in names],
             amplitude=[math.exp(rng.uniform(11, 14)) for _ in names], upper_hybrid_weight=rng.uniform(0.2, 0.8),
             ageing=(rng.randrange(C), rng.choice([-1, 1]) * rng.uniform(0.004, 0.02)) if rng.random() < 0.15 else None,
             reader_step=(rng.randrange(C), rng.choice([-1, 1]) * rng.uniform(0.01, 0.05)) if rng.random() < 0.2 else None)       # a detector efficiency that changes for the held-out states only
    h["probes"] = sorted(rng.sample(range(C), rng.randint(2, C - 2))); h["noise_seed"] = rng.getrandbits(64); return h


BASIS = ((1.0, 1.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 0.0, 1.0))          # an invertible recombination of the hidden quantities
BASIS_INV = ((1.0, -1.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, -1.0), (0.0, 0.0, 0.0, 1.0))


def common_response(x): return 0.37 * math.log(x[0]) - 0.5 * math.log(x[2]) + 0.11 * math.log(x[3])


def log_rate(h, c, x, order, held, twin=None):
    """Noiseless logarithm of what the reader of clock c counts per unit of the hidden duration."""
    name = h["clocks"][c]; lx = [math.log(v) for v in x]
    if MENU[name] is None:
        w = h["upper_hybrid_weight"]; g = 0.5 * math.log(w * x[0] + (1 - w) * x[2] ** 2)
    elif twin == "basis":                                             # the same rate written with recombined quantities and transformed exponents
        e2 = [sum(MENU[name][j] * BASIS_INV[j][k] for j in range(4)) for k in range(4)]; l2 = [sum(BASIS[k][j] * lx[j] for j in range(4)) for k in range(4)]; g = sum(a * b for a, b in zip(e2, l2))
    else: g = sum(e * l for e, l in zip(MENU[name], lx))
    if twin == "common": g += common_response(x)
    if twin == "reader" and c == 0: g = (g - 0.25 * lx[0]) + 0.25 * lx[0]   # a factor moved from clock 0 into its reader: clock part plus reader part
    if h["ageing"] and h["ageing"][0] == c: g += h["ageing"][1] * order
    if held and h["reader_step"] and h["reader_step"][0] == c: g += h["reader_step"][1]
    return math.log(h["amplitude"][c]) + g


def states(h):
    rng = random.Random("PROBE-0033 states|%s" % h["seed"]); span = 0.6
    def draw(moved, scale=1.0, free_temperature=False):
        x = [math.exp(rng.uniform(-span * scale, span * scale)) if d in moved else 1.0 for d in range(4)]
        if h["tie"] and not free_temperature: x[1] = x[0] ** h["tie_exponent"]
        return x
    train = [draw(h["moved"]) for _ in range(h["S"])]; k = h["held_out"]
    if k == "in span": held = [draw(h["moved"]) for _ in range(h["H"])]
    elif k == "new direction": held = [draw(h["moved"] + [h["new_direction"]]) for _ in range(h["H"])]
    elif k == "off the tie": held = [draw(h["moved"] + [1], free_temperature=True) for _ in range(h["H"])]
    else: held = [draw(h["moved"], scale=2.5) for _ in range(h["H"])]
    return train, held


def issue(h, twin=None):
    rng = random.Random(h["noise_seed"]); C = len(h["clocks"]); train, held = states(h); ids = ["clock-%02d" % i for i in range(C)]
    def count(states_, held_flag, offset):
        out = []; g0 = []
        for s, x in enumerate(states_):
            g = [log_rate(h, c, x, offset + s, held_flag, twin) for c in range(C)]; g0.append(g); wins = []
            for k in range(h["K"]):
                ld = rng.uniform(-1.0, 1.0) - (common_response(x) if twin == "common" else 0.0)                 # logarithm of the hidden duration
                wins.append([max(1, round(math.exp(g[c] + rng.gauss(0, h["sigma"][c]) + ld))) for c in range(C)])
            out.append(wins)
        return out, g0
    ntr, gtr = count(train, False, 0); nhe, ghe = count(held, True, h["S"]); P = h["probes"]
    public = dict(what="counts between common events; no duration, rate or environment label", clocks=ids, probes=[ids[c] for c in P],
                  training=[[dict(zip(ids, w)) for w in st] for st in ntr], held_out=[[{ids[c]: w[c] for c in P} for w in st] for st in nhe])
    sealed = dict(held_out=[[{ids[c]: w[c] for c in range(C) if c not in P} for w in st] for st in nhe])
    truth = dict(names=dict(zip(ids, h["clocks"])), log_rate_training=gtr, log_rate_held_out=ghe, sigma=h["sigma"], K=h["K"], probes=P, held_out_kind=h["held_out"])
    return public, sealed, truth


def commitment(obj):
    import json
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
