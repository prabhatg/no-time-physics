"""LAW-0062. Discrete mass-shell exchanges, two material-clock kernels, and a matched bypass."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 620062
REF = 50
REPS = 32
TOL = 0.01
TRIALS = 4_000_000
REFS_PER_SIGN = 16
EMIT_PLUS, EMIT_MINUS, ABS_PLUS, ABS_MINUS, COMMIT = range(5)
CLOSED = 1 << COMMIT
COMPLETE_EXCHANGE = (1 << COMMIT) - 1


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n")


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@dataclass
class Oscillator:
    # One cell supplies 64 excitation units to a finite-resolution
    # square-shell gear. State updates use only the next local gap.
    steps: int = 0
    unused: int = 0
    gap: int = 1

    def receive(self):
        self.unused += 64
        while self.unused >= self.gap:
            self.unused -= self.gap
            self.gap += 2
            self.steps += 1

    def reading(self):
        return Fraction(self.steps, 8)


@dataclass
class DecayRatchet:
    # Equal hazard is distributed over each local occupancy stage.
    # A partially filled stage contributes its fractional hazard.
    full_stages: int = 0
    in_stage: int = 0
    width: int = 1

    def receive(self):
        self.in_stage += 1
        if self.in_stage == self.width:
            self.full_stages += 1
            self.in_stage = 0
            self.width += 2

    def reading(self):
        return Fraction(self.full_stages) + Fraction(self.in_stage, self.width)


def direction_state(mask, direction):
    """Actual source, carrier, receiver four-vectors in integer 1+1 units."""
    momentum = 8 if direction == 0 else -8
    emitting = bool(mask & (1 << direction))
    absorbed = bool(mask & (1 << (direction + 2)))
    assert not absorbed or emitting
    source = (17, -momentum) if emitting else (25, 0)
    carrier = (8, momentum) if emitting and not absorbed else (0, 0)
    receiver = (25, 0) if absorbed else (17, -momentum)
    return source, carrier, receiver


def total(vectors):
    return tuple(sum(x[k] for x in vectors) for k in (0, 1))


def local_step(mask, event):
    if mask & (1 << event):
        raise ValueError("repeated tagged event")
    if event in (ABS_PLUS, ABS_MINUS) and not mask & (1 << (event - 2)):
        raise ValueError("absorption before tagged emission")
    if event == COMMIT and mask != COMPLETE_EXCHANGE:
        raise ValueError("cell commit before both absorptions")
    return mask | (1 << event)


def schedule(u, v, mode):
    if mode == "row":
        for i in range(u):
            for j in range(v):
                for event in (EMIT_PLUS, ABS_PLUS, EMIT_MINUS, ABS_MINUS, COMMIT):
                    yield i, j, event
    elif mode == "diagonal":
        for diagonal in range(u + v - 1):
            first, last = max(0, diagonal - v + 1), min(u - 1, diagonal)
            frontier = [(i, diagonal - i) for i in range(last, first - 1, -1)]
            for event in (EMIT_MINUS, EMIT_PLUS, ABS_MINUS, ABS_PLUS, COMMIT):
                for i, j in frontier:
                    yield i, j, event
    else:
        raise ValueError("unknown schedule")


def execute(u, v, visible, mode):
    states = bytearray(u * v)
    oscillator, decay = Oscillator(), DecayRatchet()
    public = dict(emit=0, absorb=0, committed=0, recoil_magnitude=0,
                  absorbed_energy=0, net_exchange_momentum=0)
    audited = 0
    for i, j, event in schedule(u, v, mode):
        idx = i * v + j
        mask = states[idx]
        if event in (EMIT_PLUS, EMIT_MINUS):
            if i and not states[idx - v] & CLOSED or j and not states[idx - 1] & CLOSED:
                raise ValueError("emission before its causal predecessors close")
        updated = local_step(mask, event)
        states[idx] = updated
        if event != COMMIT:
            direction = event % 2
            expected = (42, -8 if direction == 0 else 8)
            before, after = direction_state(mask, direction), direction_state(updated, direction)
            if total(before) != expected or total(after) != expected:
                raise ValueError("event violates energy-momentum conservation")
            audited += 1
        else:
            oscillator.receive()
            decay.receive()
        if i < visible[0] and j < visible[1]:
            if event in (EMIT_PLUS, EMIT_MINUS):
                public["emit"] += 1
                public["recoil_magnitude"] += 8
            elif event in (ABS_PLUS, ABS_MINUS):
                public["absorb"] += 1
                public["absorbed_energy"] += 8
                public["net_exchange_momentum"] += 8 if event == ABS_PLUS else -8
            else:
                public["committed"] += 1

    if any(mask != COMPLETE_EXCHANGE | CLOSED for mask in states):
        raise ValueError("unresolved carrier at end of gate")
    # This canonical digest commits to all visible tags and their final states
    # under the fixed event/readout schema. The hidden border is absent.
    transcript = sha256()
    for i in range(visible[0]):
        for j in range(visible[1]):
            transcript.update(f"{i},{j}:{states[i*v+j]}\n".encode())
    public["visible_tagged_states_sha256"] = transcript.hexdigest()
    clock_state = (oscillator.steps, oscillator.unused, oscillator.gap,
                   decay.full_stages, decay.in_stage, decay.width)
    return (bytes(states), public, clock_state, oscillator.reading(), decay.reading(), audited)


@lru_cache(maxsize=None)
def checked_gate(u, v, visible):
    a = execute(u, v, visible, "row")
    b = execute(u, v, visible, "diagonal")
    if a != b:
        raise ValueError("valid schedules disagree on the tagged or clock state")
    return a[1], a[3], a[4], a[5]


def realize(path, visible_path=None):
    if visible_path is None:
        visible_path = path
    result = [checked_gate(u, v, visible)
              for (u, v), visible in zip(path, visible_path)]
    return [r[0] for r in result], [(r[1], r[2]) for r in result]


def benchmark(path):
    return [math.sqrt(u * v) / REF for u, v in path]


def means(clock_states, signs, gain=Fraction(1)):
    cycles = sum(a * Fraction(1000 * (100 + 5*s), 100 * REF)
                 for (a, _), s in zip(clock_states, signs)) * gain
    hazard = sum(b * Fraction(18 * (100 - 7*s), 10_000 * REF)
                 for (_, b), s in zip(clock_states, signs)) * gain
    return cycles, hazard


def observe(rng, clock_means):
    cycles, hazard_value = map(float, clock_means)
    return {"cycles": float(rng.normal(cycles, 0.19)), "issued": TRIALS,
            "survived": int(rng.binomial(TRIALS, math.exp(-hazard_value)))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    ref_path = [(REF, REF)]
    ref_gates, ref_states = realize(ref_path)
    calibration = [{"gates": ref_gates, "signs": [s], "clocks": observe(rng, means(ref_states, [s]))}
                   for s in (-1, 1) for _ in range(REFS_PER_SIGN)]
    routes, vault, reunion_pairs, bypass_pairs = {}, {}, [], []
    gate_audits = {}

    def save(kind, path, signs, visible=None, coupled=None):
        gates, states = realize(path, visible)
        public_clocks = coupled if coupled is not None else observe(rng, means(states, signs))
        key = rng.bytes(12).hex()
        if key in routes:
            raise ValueError("repeated opaque join ID")
        routes[key] = {"gates": gates, "signs": signs}
        active = path if visible is None else visible
        for (u, v), (a, b) in zip(path, active):
            audit_key = f"{u},{v}/{a},{b}"
            gate_audits[audit_key] = {"both_schedules_equal": True, "in_flight_final": 0,
                                    "conserved_transitions_per_schedule": checked_gate(u, v, (a, b))[3]}
        vault[key] = {"family": kind, "gates": benchmark(path), "clocks": public_clocks}
        return key

    home, traveler = [(50, 50)] * 2, [(90, 10), (10, 90)]
    short, long = [(50, 50)] * 2, [(52, 52)] * 2
    for _ in range(REPS):
        novel = [tuple(map(int, g)) for g in rng.integers(24, 78, size=(4, 2))]
        save("unseen", novel, [int(s) for s in rng.choice((-1, 1), 4)])
        signs = [int(s) for s in rng.choice((-1, 1), 2)]
        reunion_pairs.append([save("home", home, signs), save("traveler", traveler, signs)])
        _, short_states = realize(short)
        _, long_states = realize(long, short)
        nominal = means(long_states, signs)
        assert means(short_states, signs, Fraction(26, 25)) == nominal
        coupled = observe(rng, nominal)
        bypass_pairs.append([save("short_common_shift", short, signs, coupled=coupled),
                             save("long_invisible_border", long, signs, visible=short, coupled=coupled)])
    write(folder / "public.json", {"calibration": calibration, "routes": routes})
    write(folder / "vault.json", {"routes": vault, "reunion": reunion_pairs,
                                  "bypass": bypass_pairs, "gate_audits": gate_audits})


def hazard(clock):
    return -math.log(clock["survived"] / clock["issued"])


def record_is_closed(gate):
    n = gate["committed"]
    return (n > 0 and gate["emit"] == gate["absorb"] == 2*n
            and gate["recoil_magnitude"] == gate["absorbed_energy"] == 16*n
            and gate["net_exchange_momentum"] == 0)


def forecast(folder):
    public = read(folder / "public.json")
    references, rates = public["calibration"], {}
    ref = mean(math.sqrt(row["gates"][0]["committed"]) for row in references)
    for sign in (-1, 1):
        clocks = [r["clocks"] for r in references if r["signs"] == [sign]]
        rates[sign] = mean(c["cycles"] for c in clocks), mean(map(hazard, clocks))
    calls = {}
    for key, row in public["routes"].items():
        if not all(record_is_closed(gate) for gate in row["gates"]):
            calls[key] = {"refused": "incomplete balanced exchange ledger"}
            continue
        def call(scales):
            return {"gates": scales, "interval": math.fsum(scales),
                    "cycles": math.fsum(n * rates[s][0] for n, s in zip(scales, row["signs"])),
                    "hazard": math.fsum(n * rates[s][1] for n, s in zip(scales, row["signs"]))}
        scales = [math.sqrt(g["committed"]) / ref for g in row["gates"]]
        calls[key] = {"square_root": call(scales), "area": call([s*s for s in scales])}
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def rel(a, b):
    return abs(a / b - 1)


def score(folder):
    public, vault, issued = (read(folder / name) for name in
                             ("public.json", "vault.json", "forecasts.json"))
    assert issued["public_sha256"] == digest(folder / "public.json")
    observations, targets, calls = public["routes"], vault["routes"], issued["calls"]
    assert observations.keys() == targets.keys() == calls.keys()
    results = {}
    for key, target in targets.items():
        clocks, true_gates = target["clocks"], target["gates"]
        errors = {}
        for name in ("square_root", "area"):
            call = calls[key][name]
            errors[name] = {"gates": max(rel(a, b) for a, b in zip(call["gates"], true_gates)),
                            "interval": rel(call["interval"], math.fsum(true_gates)),
                            "cycles": rel(call["cycles"], clocks["cycles"]),
                            "hazard": rel(call["hazard"], hazard(clocks))}
        results[key] = errors
    unseen = [results[k] for k in targets if targets[k]["family"] == "unseen"]
    primary = {name: sum(max(row[name].values()) <= TOL for row in unseen)
               for name in ("square_root", "area")}
    worst = {k: max(row["square_root"][k] for row in unseen) for k in unseen[0]["square_root"]}

    reunion = []
    for home, traveler in vault["reunion"]:
        h, t = (calls[k]["square_root"] for k in (home, traveler))
        hc, tc = (targets[k]["clocks"] for k in (home, traveler))
        ratios = {"witness": t["interval"] / h["interval"],
                  "forecast_cycles": t["cycles"] / h["cycles"],
                  "forecast_hazard": t["hazard"] / h["hazard"],
                  "observed_cycles": tc["cycles"] / hc["cycles"],
                  "observed_hazard": hazard(tc) / hazard(hc)}
        reunion.append({"home": home, "traveler": traveler, "ratios": ratios,
                        "pass": all(rel(x, 0.60) <= TOL for x in ratios.values())})

    bypass = []
    for short, long in vault["bypass"]:
        lo, hi = (math.fsum(targets[key]["gates"]) for key in (short, long))
        bypass.append({"short": short, "long": long, "low": lo, "high": hi,
                       "pass": observations[short] == observations[long]
                       and targets[short]["clocks"] == targets[long]["clocks"]
                       and calls[short] == calls[long] and hi * (1-TOL) > lo * (1+TOL)})
    try:
        local_step(0, ABS_PLUS)
    except ValueError:
        rejected = True
    else:
        rejected = False

    reunited = sum(row["pass"] for row in reunion)
    matched = sum(row["pass"] for row in bypass)
    gate_audits = vault["gate_audits"]
    checked_transitions = 2 * sum(a["conserved_transitions_per_schedule"] for a in gate_audits.values())
    checks = {"unseen": primary["square_root"] >= 30, "reunion_0p60": reunited >= 30,
              "bypass_exact": matched == REPS, "illegal_absorption_refused": rejected,
              "order_energy_and_recoil": bool(gate_audits) and all(
                  a["both_schedules_equal"] and a["in_flight_final"] == 0
                  for a in gate_audits.values())}
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks,
        "issued_routes": len(targets), "primary_passes": primary, "unseen_max_errors": worst,
        "reunion_passes": reunited, "reunion_worst_deviation_from_0p60": {
            k: max(abs(row["ratios"][k] - 0.60) for row in reunion) for k in reunion[0]["ratios"]
        },
        "exact_bypasses": matched, "distinct_gate_scenarios_audited": len(gate_audits),
        "conserved_local_transitions_checked": checked_transitions,
        "public_sha256": digest(folder / "public.json"),
        "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "per_route_errors": results, "reunion": reunion, "bypass": bypass})
    print(json.dumps(summary, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("issue", "forecast", "score"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.stage == "issue":
        args.directory.mkdir()
    {"issue": issue, "forecast": forecast, "score": score}[args.stage](args.directory)


if __name__ == "__main__":
    main()
