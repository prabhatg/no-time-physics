"""LAW-0061. Issue, forecast and score are separate stages."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 610061
REF = 100
ROUTES = 32
CAL_PER_SIGN = 16
CAPACITY = 1024
TRIALS = 4_000_000
TOL = 0.01


@dataclass
class Carrier:
    tag: str
    holder: int = 0
    counter: int = 0
    latch: int = 0

    def cut(self):
        return {"tag": self.tag, "holder": self.holder,
                "counter": self.counter, "latch": self.latch}

    def handoff(self, receiver, *, metered, emit):
        # Receiver-side transaction. Reject before changing any field.
        if receiver != 1 - self.holder:
            return False
        if metered and self.counter == CAPACITY or emit and self.latch == CAPACITY:
            return False
        self.holder = receiver
        self.counter += int(metered)
        self.latch += int(emit)
        return True


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def masks(rng, route):
    # Two downstream detectors independently see source emissions.
    return [[rng.random((n, 2)) < (0.87, 0.92) for n in gate] for gate in route]


def route_record(carriers, base_masks, extras=(), mode="none"):
    gates = []
    for gate_index, paired_masks in enumerate(base_masks):
        pair = []
        for arm, received in enumerate(paired_masks):
            carrier = carriers[arm]
            start = carrier.cut()
            ordinary_log = len(received)
            seen_a = seen_b = seen_both = 0
            for a, b in received:
                assert carrier.handoff(1 - carrier.holder, metered=True, emit=True)
                seen_a += int(a)
                seen_b += int(b)
                seen_both += int(a and b)
            extra = extras[gate_index][arm] if extras else 0
            for _ in range(extra):
                # These physical moves do not reach the ordinary logs or
                # downstream receivers. The local source and meter may differ.
                assert carrier.handoff(1 - carrier.holder, metered=mode != "bypass",
                                       emit=mode == "blackout")
            pair.append({"start": start, "end": carrier.cut(), "ordinary_log": ordinary_log,
                         "receipts": {"a": seen_a, "b": seen_b, "ab": seen_both}})
        gates.append(pair)
    return gates


def new_carriers():
    return [Carrier("u-carrier"), Carrier("v-carrier")]


def benchmark_scales(path):
    # Supplied 1+1 equal-link null embedding, evaluator side.
    return [math.sqrt(u * v) / REF for u, v in path]


def clock_truth(rng, path, signs, gain=1.0):
    scales = benchmark_scales(path)
    cycles = gain * math.fsum(scale * 1000 * (1 + 0.06 * sign)
                              for scale, sign in zip(scales, signs))
    hazard = gain * math.fsum(scale * 0.17 * (1 - 0.09 * sign)
                              for scale, sign in zip(scales, signs))
    return {"cycles": float(rng.normal(cycles, 0.2)),
            "issued": TRIALS, "survived": int(rng.binomial(TRIALS, math.exp(-hazard)))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    calibration = []
    for sign in (-1, 1):
        for _ in range(CAL_PER_SIGN):
            path = [(REF, REF)]
            calibration.append({"gates": route_record(new_carriers(), masks(rng, path)),
                                "signs": [sign], "clocks": clock_truth(rng, path, [sign])})
    routes, vault, pairs = {}, {}, []

    def save(family, truth, signs, gates, clocks):
        key = rng.bytes(12).hex()
        if key in routes:
            raise ValueError("Repeated opaque join ID")
        routes[key] = {"gates": gates, "signs": signs}
        vault[key] = {"family": family, "scales": benchmark_scales(truth), "clocks": clocks}
        return key

    for _ in range(ROUTES):
        # Independent even counts in each direction and gate, beyond calibration.
        novel = [tuple(int(v) for v in gate) for gate in 2 * rng.integers(25, 91, (4, 2))]
        signs = [int(x) for x in rng.choice((-1, 1), 4)]
        save("unseen", novel, signs, route_record(new_carriers(), masks(rng, novel)),
             clock_truth(rng, novel, signs))

        base = [tuple(int(v) for v in gate) for gate in rng.choice((50, 100, 150), (4, 2))]
        extras = [(u // 25, v // 25) for u, v in base]
        longer = [(u + du, v + dv) for (u, v), (du, dv) in zip(base, extras)]
        assert all(25 * hi == 26 * lo
                   for lows, highs in zip(base, longer) for lo, hi in zip(lows, highs))
        assert all(n % 2 == 0 for gate in extras for n in gate)
        received = masks(rng, base)
        signs = [int(x) for x in rng.choice((-1, 1), 4)]
        # A 4% gain on both short-route clocks gives the same model likelihood
        # as the longer route at unit gain. Reuse the native observations.
        clocks = clock_truth(rng, longer, signs)
        short = save("short_common_shift", base, signs,
                     route_record(new_carriers(), received), clocks)
        metered = save("metered_suppression", longer, signs,
                       route_record(new_carriers(), received, extras, "suppression"), clocks)
        blackout = save("metered_blackout", longer, signs,
                        route_record(new_carriers(), received, extras, "blackout"), clocks)
        bypass = save("matched_bypass", longer, signs,
                      route_record(new_carriers(), received, extras, "bypass"), clocks)
        pairs.append({"short": short, "metered": metered, "blackout": blackout, "bypass": bypass,
                      "extras": extras})
    write(folder / "public.json", {"calibration": calibration, "routes": routes})
    write(folder / "vault.json", {"routes": vault, "pairs": pairs})


def decode_gates(gates):
    previous = None
    scale, source_gaps, receiver_gaps = [], [], []
    for gate in gates:
        starts, ends = [row["start"] for row in gate], [row["end"] for row in gate]
        if previous is not None and previous != starts:
            return {"refused": "discontinuous carrier witness cuts"}
        counts, source, unseen = [], [], []
        for row, start, end in zip(gate, starts, ends):
            n = end["counter"] - start["counter"]
            emitted = end["latch"] - start["latch"]
            a, b, ab = (row["receipts"][field] for field in ("a", "b", "ab"))
            seen = a + b - ab
            if (start["tag"] != end["tag"] or not 0 < n <= CAPACITY
                    or not 0 <= ab <= min(a, b) or not 0 <= seen <= emitted <= n
                    or not 0 <= row["ordinary_log"] <= n
                    or not all(0 <= cut[k] <= CAPACITY for cut in (start, end) for k in ("counter", "latch"))
                    or (end["holder"] - start["holder"]) % 2 != n % 2):
                return {"refused": "inconsistent witness cuts or receipt data"}
            counts.append(n)
            source.append(n - emitted)
            unseen.append(emitted - seen)
        scale.append(math.sqrt(counts[0] * counts[1]))
        source_gaps.append(source)
        receiver_gaps.append(unseen)
        previous = ends
    return {"counts_scale": scale, "unemitted": source_gaps, "emitted_unseen": receiver_gaps}


def hazard(record):
    return -math.log(record["survived"] / record["issued"])


def forecast(folder):
    packet = read(folder / "public.json")
    refs = packet["calibration"]
    reference_calls = [decode_gates(row["gates"]) for row in refs]
    ref = mean(call["counts_scale"][0] for call in reference_calls)
    rates = {}
    for sign in (-1, 1):
        clocks = [row["clocks"] for row in refs if row["signs"] == [sign]]
        rates[sign] = (mean(c["cycles"] for c in clocks), mean(map(hazard, clocks)))
    calls = {}
    for key, row in packet["routes"].items():
        result = decode_gates(row["gates"])
        if "refused" in result:
            calls[key] = result
            continue
        scales = [n / ref for n in result["counts_scale"]]
        signs = row["signs"]
        assert len(scales) == len(signs) == 4
        calls[key] = {
            "gate_scales": scales, "interval": math.fsum(scales),
            "cycles": math.fsum(a * rates[s][0] for a, s in zip(scales, signs)),
            "hazard": math.fsum(a * rates[s][1] for a, s in zip(scales, signs)),
            "unemitted": result["unemitted"], "emitted_unseen": result["emitted_unseen"],
        }
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def near(a, b):
    return abs(a / b - 1) <= TOL


def without_latch(record):
    # The competing reader has every other field, including true counter cuts.
    return {"signs": record["signs"], "gates": [
        [{**arm,
          "start": {k: v for k, v in arm["start"].items() if k != "latch"},
          "end": {k: v for k, v in arm["end"].items() if k != "latch"}} for arm in gate]
        for gate in record["gates"]
    ]}


def local_guard_cases():
    saturated = Carrier("unit", counter=CAPACITY)
    snapshot = saturated.cut()
    counter_refusal = (not saturated.handoff(1, metered=True, emit=False)
                       and saturated.cut() == snapshot)
    full_latch = Carrier("unit", latch=CAPACITY)
    snapshot = full_latch.cut()
    latch_refusal = (not full_latch.handoff(1, metered=True, emit=True)
                     and full_latch.cut() == snapshot)
    almost = Carrier("unit", counter=CAPACITY - 1)
    last_step = almost.handoff(1, metered=True, emit=True) and (
        almost.cut() == {"tag": "unit", "holder": 1, "counter": CAPACITY, "latch": 1}
    )
    return {"counter_refusal": counter_refusal, "latch_refusal": latch_refusal, "last_step": last_step}


def score(folder):
    packet, vault, fx = (read(folder / filename) for filename in
                         ("public.json", "vault.json", "forecasts.json"))
    assert fx["public_sha256"] == digest(folder / "public.json")
    observations, truth, calls = packet["routes"], vault["routes"], fx["calls"]
    assert observations.keys() == truth.keys() == calls.keys()
    pairs, unseen = [], []
    for key, target in truth.items():
        if target["family"] != "unseen":
            continue
        call = calls[key]
        if "refused" in call:
            unseen.append({"id": key, "passed": False, "refusal": call["refused"]})
            continue
        clocks, scales = target["clocks"], target["scales"]
        errors = {
            "gates": max(abs(a / b - 1) for a, b in zip(call["gate_scales"], scales)),
            "interval": abs(call["interval"] / math.fsum(scales) - 1),
            "cycles": abs(call["cycles"] / clocks["cycles"] - 1),
            "hazard": abs(call["hazard"] / hazard(clocks) - 1),
        }
        unseen.append({"id": key, "errors": errors, "passed": max(errors.values()) <= TOL})

    for pair in vault["pairs"]:
        short, metered, blackout, bypass = (pair[tag] for tag in ("short", "metered", "blackout", "bypass"))
        a, b, c, d = (calls[key] for key in (short, metered, blackout, bypass))
        low, high = [math.fsum(truth[key]["scales"]) for key in (short, metered)]
        disjoint = high * (1 - TOL) > low * (1 + TOL)
        extras = [list(counts) for counts in pair["extras"]]
        # With no extra detected mark, the received and ordinary-log data
        # must be exactly coupled across all four members of the family.
        def old_record(key):
            row = observations[key]
            return row["signs"], [
                [(arm["ordinary_log"], arm["receipts"], arm["start"]["holder"], arm["end"]["holder"])
                 for arm in gate] for gate in row["gates"]
            ], truth[key]["clocks"]

        def cut_latches(key):
            return [[(arm["start"]["latch"], arm["end"]["latch"]) for arm in gate]
                    for gate in observations[key]["gates"]]

        no_flags = all("refused" not in call for call in (a, b, c, d))
        pairs.append({
            "join_ids": {k: pair[k] for k in ("short", "metered", "blackout", "bypass")},
            "legacy_record_exact": all(old_record(short) == old_record(key)
                                       for key in (metered, blackout, bypass)),
            "counter_separates": (no_flags and disjoint and near(a["interval"], low)
                                  and near(b["interval"], high)
                                  and cut_latches(short) == cut_latches(metered)),
            "latch_attributes": (no_flags and without_latch(observations[metered]) ==
                                 without_latch(observations[blackout])
                                 and truth[metered]["clocks"] == truth[blackout]["clocks"]
                                 and b["unemitted"] == extras
                                 and c["unemitted"] == [[0, 0]] * len(extras)
                                 and [[y - x for x, y in zip(m, n)]
                                      for m, n in zip(b["emitted_unseen"], c["emitted_unseen"])] == extras),
            "bypass_exact": (no_flags and disjoint and observations[short] == observations[bypass]
                             and truth[short]["clocks"] == truth[bypass]["clocks"] and a == d),
        })
    count = {key: sum(row[key] for row in pairs) for key in pairs[0] if key != "join_ids"}
    good = sum(row["passed"] for row in unseen)
    guards = local_guard_cases()
    checks = {key: val == ROUTES for key, val in count.items()}
    checks.update(guards)
    checks["unseen_gate_interval_and_both_clocks"] = good >= 30
    scored = [row["errors"] for row in unseen if "errors" in row]
    summary = {"verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks,
               "pair_counts": count, "unseen_passed": good, "replicates_per_family": ROUTES,
               "unseen_max_errors": {k: max(row[k] for row in scored) for k in scored[0]} if scored else {},
               "issued_routes": len(truth), "public_sha256": digest(folder / "public.json"),
               "vault_sha256": digest(folder / "vault.json"), "forecasts_sha256": digest(folder / "forecasts.json")}
    write(folder / "score.json", {**summary, "scored_unseen": unseen, "matched_pairs": pairs})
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
