"""PROBE-0027 · the apparatus: sealed family, ladder units, trips on a supplied benchmark.  Standard library only.

Two levels.  The benchmark below uses a coordinate time, speeds and a surveyed reach to place every reception and the
reunion.  None of that is given to the forecasting procedures, which see energy records (ladder) or counts (survey).
The reunion is the benchmark's contact; it is never computed from the reception maps."""
import json, math, pathlib

DESIGN = json.load(open(pathlib.Path(__file__).resolve().parents[1] / "design.json"))
GAP, GEAR, SUB, WINDOW = DESIGN["gap"], DESIGN["gear"], DESIGN["sub"], DESIGN["window"]
INF = float("inf")


def draw_hidden(rng):
    """One sealed world.  rng needs random(), choice() and choices() (random.Random or random.SystemRandom)."""
    F = DESIGN["family"]
    pick = lambda key: rng.choices(F[key]["values"], F[key]["weights"])[0]
    h = dict(law=pick("law"), m0=rng.choice(F["m0"]["values"]))
    h["carrier"], h["lam"] = pick("carrier")
    h["store"] = pick("store")
    h["eta"] = dict(X=1.0, Y=1.0)
    if rng.random() < F["reduced_inertia"]["probability"]: h["eta"][rng.choice("XY")] = rng.choice(F["reduced_inertia"]["values"])
    h["g"] = dict(X=1.0, Y=1.0)
    if rng.random() < F["species_stretch"]["probability"]: h["g"][rng.choice("XY")] = rng.choice(F["species_stretch"]["values"])
    h["g_split"] = pick("split_stretch")
    h["late"], h["late_frac"] = pick("late")
    h["pause"], h["pause_frac"] = pick("pause")
    h["miss"] = pick("miss")
    h["loss"] = pick("loss")
    return h


def base_bridge(h):
    return (h["law"] == "hyp" and h["carrier"] == "direct" and h["lam"] == 1.0) or (h["law"] == "quad" and h["carrier"] == "none")


def truth(h):
    """The calls a correct instrument makes on world h."""
    t = dict(law={"hyp": "HYPERBOLIC", "quad": "QUADRATIC-LIMIT", "lin": "LINEAR-LIMIT"}[h["law"]], work_closure="CLOSED" if h["store"] == 0 else "NOT-CLOSED")
    if h["law"] == "hyp": t["inertia"] = "/".join("FULL" if h["eta"][s] == 1 else "NOT-FULL" for s in "XY")
    elif h["law"] == "quad": t["inertia"] = "EQUAL" if h["eta"]["X"] == h["eta"]["Y"] else "UNEQUAL"
    else: t["inertia"] = "NOT-FULL/NOT-FULL"
    recip = h["carrier"] in ("direct", "none")
    ok = "UNRESOLVED" if h["law"] == "quad" else "HOLDS"      # in the quadratic limit the ladder bounds the slope from one side only
    for s in "XY":
        t["reciprocity_grouped_" + s] = "RECIPROCAL" if recip and h["g"][s] == 1 else "NOT-RECIPROCAL"
        t["reciprocity_split_" + s] = "RECIPROCAL" if recip and h["g"][s] * h["g_split"] == 1 else "NOT-RECIPROCAL"
        t["bridge_grouped_" + s] = ok if base_bridge(h) and h["g"][s] == 1 else "FAILS"
        t["bridge_split_" + s] = ok if base_bridge(h) and h["g"][s] * h["g_split"] == 1 else "FAILS"
    t["mutual_predicted"] = "AGREE" if h["g"]["X"] == h["g"]["Y"] else "DISAGREE"
    t["turn"] = "CONTINUOUS" if h["pause"] == 0 else "JUMP"
    return t


def energy(h, m, n):
    """Total energy of a carrier of rest energy m at n quanta.  The first rung of the reference carrier is 1/4."""
    n = abs(n)
    if h["law"] == "hyp": return math.sqrt(m * m + (0.0625 + 0.5 * h["m0"]) * n * n)
    if h["law"] == "quad": return m + 0.25 * n * n * h["m0"] / m
    return m + 0.25 * n


def cells(h):
    """True work left in every ladder cell: (state, n, route) -> work."""
    out = {}
    for n in DESIGN["rungs"]:
        out[("g", n, "grouped")] = DESIGN["release"]["ladder"] - (energy(h, h["m0"], n) - h["m0"])
        for s in "XY":
            d, eta = GAP[s], h["eta"][s]
            out[(s, n, "grouped")] = DESIGN["release"]["ladder"] - (energy(h, h["m0"] + eta * d, n) + (1 - eta) * d - h["m0"] - d)
    k2 = energy(h, h["m0"], 2) - h["m0"]
    out[("g", 2, "control-grouped")] = DESIGN["release"]["control"] - k2
    out[("g", 2, "control-reuse")] = DESIGN["release"]["control"] - k2 - h["store"]
    return out


def ladder_units(h, rng):
    """Unit rows: state, n, route, unit, ratchet steps, remainder reading, signed counts on carrier, partner and mount,
    status.  A unit whose counts do not close, or whose null reading is missing, is flagged by the reader."""
    step, sig = DESIGN["ratchet_step"], DESIGN["sigma_remainder"]
    for (state, n, route), w in sorted(cells(h).items()):
        for u in range(DESIGN["units_per_cell"]):
            steps = math.floor(w / step + 1e-9); rem = w - step * steps + rng.gauss(0, sig)
            carrier, partner, mount, status = n, -n, 0, "ok"
            r = rng.random()
            if r < DESIGN["missing_unit"]: status = "missing"
            elif r < DESIGN["missing_unit"] + DESIGN["miscount"]: carrier += rng.choice((-1, 1))
            yield (state, n, route, u, steps, "%.5f" % rem, carrier, partner, mount, status)


def ladder_means(h, rng):
    """Fast path for coverage: cell means with the standard error the unit rows would give."""
    se = DESIGN["sigma_remainder"] / math.sqrt(DESIGN["units_per_cell"])
    return {k: dict(mean=w + rng.gauss(0, se), se=se, n=DESIGN["units_per_cell"]) for k, w in cells(h).items()}


def kinematics(h, n):
    """Benchmark speed of the body, its clock rate per benchmark time, and the ray speed, on a leg at n quanta."""
    q = math.sqrt(0.0625 + 0.5 * h["m0"]); eta = math.asinh(q * n / h["m0"]); vmax = math.tanh(math.asinh(q * 3 / h["m0"]))
    if h["carrier"] == "direct":
        v = math.tanh(h["lam"] * eta); return v, math.sqrt(1 - v * v), 1.0
    if h["carrier"] == "medium": return math.tanh(eta), 1.0, 1.0
    if h["carrier"] == "slow":
        v = math.tanh(eta); return v, math.sqrt(1 - v * v), 0.5 * (1 + vmax)
    return 0.05 * n, 1.0, INF


def trips(h, rng, plan=None):
    """Returns (public, sealed).  public: per trip the descriptors, turn marks and five survey logs per species;
    sealed: reunion counts on both dials, the returned flag, and the fault labels of the trip."""
    public, sealed = [], []
    for tid in range(DESIGN["trips"]):
        n_out, n_back = plan[tid] if plan else (rng.choice((1, 2, 3)), rng.choice((1, 2, 3)))
        split = n_out > 1 and rng.random() < 0.5
        L = rng.uniform(*DESIGN["reach"]); (v1, r1, cs), (v2, r2, _) = kinematics(h, n_out), kinematics(h, n_back)
        t1, t2 = L / v1, L / v2
        tau = h["pause"] if rng.random() < h["pause_frac"] else 0.0
        late = h["late"] if rng.random() < h["late_frac"] else 0.0
        rec, hid = dict(trip=tid, n_out=n_out, n_back=n_back, split=split), dict(trip=tid, late=late, pause=tau)
        for s in "XY":
            ge = GEAR[s]; g1 = h["g"][s] * (h["g_split"] if split else 1.0); g2 = h["g"][s]
            w1, w2 = ge * g1 * r1, ge * g2 * r2
            T1c = w1 * t1

            def home_stamp(j):
                if j <= T1c: te = j / w1; x = v1 * te
                else: te = t1 + tau + (j - T1c) / w2; x = L - v2 * (te - t1 - tau)
                return ge * (te + (x / cs if cs != INF else 0.0))

            def carried_stamp(i):
                te = i / ge
                if cs == INF: t = te
                else:
                    t = cs * te / (cs - v1)
                    if t > t1:
                        t = te + L / cs
                        if t > t1 + tau: t = (L + v2 * (t1 + tau) + cs * te) / (cs + v2)
                if t <= t1: return w1 * t
                if t <= t1 + tau: return T1c
                return T1c + w2 * (t - t1 - tau)
            first, guard = DESIGN["first_id"], DESIGN["turn_guard"]
            j_ret = math.ceil(T1c) + guard
            i_ret = math.ceil(ge * (t1 + tau - (L / cs if cs != INF else 0.0))) + guard
            j_pre = max(first, math.floor(T1c) - guard - WINDOW)
            keep = lambda: rng.random() >= h["loss"]
            oH, oX = rng.random(), rng.random()
            q = lambda val, off: math.floor(SUB * (val + off)) / SUB
            oc_ids = [i for i in range(first, first + WINDOW) if carried_stamp(i) < DESIGN["outbound_fraction"] * T1c]
            rec[s] = dict(turn_mark=math.floor(T1c),
                          oh=[(j, q(home_stamp(j), oH)) for j in range(first, first + WINDOW) if keep()],
                          oc=[(i, q(carried_stamp(i), oX)) for i in oc_ids if keep()],
                          ph=[(j, q(home_stamp(j), oH)) for j in range(j_pre, j_pre + WINDOW) if keep()],
                          bh=[(j, q(home_stamp(j), oH)) for j in range(j_ret, j_ret + WINDOW) if keep()],
                          bc=[(i, q(carried_stamp(i), oX)) for i in range(i_ret, i_ret + WINDOW) if keep()])
            w2l = w2 * (1 - late) if s == "Y" else w2
            t_win = (WINDOW + 2 * guard) / w2
            carried = T1c + (w2 * t2 if t2 <= t_win else w2 * t_win + w2l * (t2 - t_win))
            pm = h["miss"] if h["miss"] < 0.2 else (0.6 if late else 0.03)
            hid[s] = dict(carried=q(carried, oX), home=q(ge * (t1 + tau + t2), oH), returned=rng.random() >= pm)
        public.append(rec); sealed.append(hid)
    return public, sealed
