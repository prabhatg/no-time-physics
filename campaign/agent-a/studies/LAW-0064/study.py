"""LAW-0064. A fresh typed sink cell leaves a local close record on commit."""
import argparse
from dataclasses import dataclass, field
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 640064
REPS = 32
CAL_REPS = 16
REF_CONTACTS = 64
CAPACITY_PER_KIND = 96
SHOT_COUNT = 4_000_000
RAMSEY_SHOTS = 2_000_000
EXTRA = 16
MIX_EXTRA = 12
TOL = 0.01
KINDS = ("A", "B")
ROTATION = {"A": (1599, 80, 1601), "B": (224, 30, 226)}


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@dataclass
class Target:
    alive: Fraction = Fraction(1)


@dataclass
class SinkBank:
    used: set = field(default_factory=set)
    closes: list = field(default_factory=list)
    audited: bool = True

    def contact(self, kind, slot, target):
        tag = (kind, slot)
        if kind not in ROTATION or not 0 <= slot < CAPACITY_PER_KIND or tag in self.used:
            return False
        a, b, den = ROTATION[kind]
        assert a*a + b*b == den*den
        # Close records are local cell transactions, independent of whether
        # the excitation is actually transferred in a given shot.
        next_amplitude = target.alive * Fraction(a, den)
        self.used.add(tag)
        target.alive = next_amplitude
        if self.audited:
            self.closes.append([kind, slot])
        return True


def contacts(a, b):
    return {"A": a, "B": b}


def run_banks(audited_counts, auxiliary_counts):
    target, monitored, auxiliary = Target(), SinkBank(), SinkBank(audited=False)
    for bank, counts in ((monitored, audited_counts), (auxiliary, auxiliary_counts)):
        for kind in KINDS:
            for slot in range(counts[kind]):
                if not bank.contact(kind, slot, target):
                    raise ValueError("a fresh cell was unavailable")
    return monitored.closes, target.alive * target.alive


def decay(rng, survival):
    return {"issued": SHOT_COUNT, "survived": int(rng.binomial(SHOT_COUNT, float(survival)))}


def ramsey(rng, source):
    phase = math.pi * sum(source.values()) / 64
    return {"issued_per_quadrature": RAMSEY_SHOTS,
            "x_plus": int(rng.binomial(RAMSEY_SHOTS, (1 + math.cos(phase))/2)),
            "y_plus": int(rng.binomial(RAMSEY_SHOTS, (1 + math.sin(phase))/2))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    zero = contacts(0, 0)
    calibration = []
    for kind in KINDS:
        audited = {k: REF_CONTACTS if k == kind else 0 for k in KINDS}
        for _ in range(CAL_REPS):
            closed, survival = run_banks(audited, zero)
            calibration.append({"sink_closes": closed, "decay": decay(rng, survival)})
    public, private, pairs = {}, {}, []

    def add(family, source, audited, auxiliary, observed_ramsey):
        key = rng.bytes(12).hex()
        if key in public:
            raise ValueError("duplicate opaque route id")
        closed, survival = run_banks(audited, auxiliary)
        public[key] = {"source": source, "sink_closes": closed, "ramsey": observed_ramsey}
        private[key] = {"family": family, "decay": decay(rng, survival), "auxiliary_counts": auxiliary}
        return key

    for _ in range(REPS):
        source = contacts(int(rng.integers(20, 49)), int(rng.integers(10, 33)))
        local = contacts(source["A"] + int(rng.integers(0, 13)), source["B"] + int(rng.integers(0, 13)))
        add("unseen", source, local, zero, ramsey(rng, source))
        shared = ramsey(rng, source)
        short = add("short", source, source, zero, shared)
        long_audited = contacts(source["A"], source["B"] + EXTRA)
        long = add("hidden_from_source", source, long_audited, zero, shared)
        bypass = add("auxiliary_bypass", source, source, contacts(0, EXTRA), shared)
        mix_a = add("equal_total_type_A", source, contacts(source["A"] + MIX_EXTRA, source["B"]), zero, shared)
        mix_b = add("equal_total_type_B", source, contacts(source["A"], source["B"] + MIX_EXTRA), zero, shared)
        pairs.append({"metered": [short, long], "bypass": [short, bypass], "typed": [mix_a, mix_b]})
    write(folder / "public.json", {"calibration": calibration, "routes": public})
    write(folder / "vault.json", {"routes": private, "pairs": pairs})


def audit_counts(records):
    counts = contacts(0, 0)
    tags = set()
    for kind, slot in records:
        tag = (kind, slot)
        if kind not in counts or not 0 <= slot < CAPACITY_PER_KIND or tag in tags:
            return None
        tags.add(tag)
        counts[kind] += 1
    return counts


def hazard(result):
    return -math.log(result["survived"] / result["issued"])


def forecast(folder):
    packet = read(folder / "public.json")
    refs = [(audit_counts(row["sink_closes"]), row["decay"]) for row in packet["calibration"]]
    if any(counts is None for counts, _ in refs):
        raise ValueError("invalid calibration sink witness")
    rates = {kind: mean(hazard(decay_record) / counts[kind]
                       for counts, decay_record in refs
                       if counts[kind] == sum(counts.values()) > 0) for kind in KINDS}
    pooled = mean(rates.values())
    calls = {}
    for key, record in packet["routes"].items():
        counted = audit_counts(record["sink_closes"])
        if counted is None:
            calls[key] = {"refused": "invalid or reused sink close tag"}
            continue
        inputs = {"sink_typed": counted, "source_only": record["source"]}
        hh = {name: math.fsum(counts[k] * rates[k] for k in KINDS)
              for name, counts in inputs.items()}
        hh["sink_pooled"] = sum(counted.values()) * pooled
        calls[key] = {"counts": counted,
                      **{name: {"hazard": h, "survival": math.exp(-h)} for name, h in hh.items()}}
    write(folder / "forecasts.json", {"rates": rates, "calls": calls,
                                    "public_sha256": digest(folder / "public.json")})


def score(folder):
    packet, vault, fx = (read(folder / filename) for filename in
                         ("public.json", "vault.json", "forecasts.json"))
    assert fx["public_sha256"] == digest(folder / "public.json")
    public, truth, calls = packet["routes"], vault["routes"], fx["calls"]
    assert public.keys() == truth.keys() == calls.keys()

    def observed(key):
        rec = truth[key]["decay"]
        return {"hazard": hazard(rec), "survival": rec["survived"] / rec["issued"]}

    def errors(key, model):
        return {k: abs(calls[key][model][k] / v - 1) for k, v in observed(key).items()}

    def passed(pair, model):
        return all("refused" not in calls[k] and max(errors(k, model).values()) <= TOL for k in pair)

    def disjoint(a, b):
        low, high = sorted((a, b))
        return high * (1-TOL) > low * (1+TOL)

    def separated(a, b):
        return all(disjoint(observed(a)[k], observed(b)[k]) for k in ("hazard", "survival"))

    def source_equal(a, b):
        return all(public[a][k] == public[b][k] for k in ("source", "ramsey"))

    detail = []
    for case in vault["pairs"]:
        low, long = case["metered"]
        short, bypass = case["bypass"]
        ma, mb = case["typed"]
        detail.append({
            "ids": case,
            "metered_isolated": source_equal(low, long) and separated(low, long),
            "sink_counts_all_extras": (calls[long]["counts"]["B"] - calls[low]["counts"]["B"] == EXTRA
                                        and calls[long]["counts"]["A"] == calls[low]["counts"]["A"]),
            "metered_typed_pass": passed(case["metered"], "sink_typed"),
            "metered_source_pass": passed(case["metered"], "source_only"),
            "typed_isolated": (source_equal(ma, mb) and separated(ma, mb)
                              and sum(calls[ma]["counts"].values()) == sum(calls[mb]["counts"].values())),
            "equal_total_typed_pass": passed(case["typed"], "sink_typed"),
            "equal_total_pooled_pass": passed(case["typed"], "sink_pooled"),
            "bypass_exact": (public[short] == public[bypass] and calls[short] == calls[bypass]
                             and separated(short, bypass)),
        })
    tally = {name: sum(row[name] for row in detail) for name, value in detail[0].items()
             if isinstance(value, bool)}
    unseen = [k for k in truth if truth[k]["family"] == "unseen"]
    unseen_pass = sum(passed([k], "sink_typed") for k in unseen)

    bank, target = SinkBank(), Target()
    assert bank.contact("A", 0, target)
    saved = (target.alive, bank.used.copy(), bank.closes.copy())
    reuse_refusal = not bank.contact("A", 0, target) and (target.alive, bank.used, bank.closes) == saved
    out_of_bank_refusal = (not bank.contact("B", CAPACITY_PER_KIND, target)
                           and (target.alive, bank.used, bank.closes) == saved)
    checks = {
        "unseen": unseen_pass >= 30,
        "metered_isolated": tally["metered_isolated"] == REPS,
        "sink_counts_all_extras": tally["sink_counts_all_extras"] == REPS,
        "metered_typed_pass": tally["metered_typed_pass"] >= 30,
        "source_only_fails": tally["metered_source_pass"] == 0,
        "typed_isolated": tally["typed_isolated"] == REPS,
        "equal_total_typed_pass": tally["equal_total_typed_pass"] >= 30,
        "pooled_total_fails": tally["equal_total_pooled_pass"] == 0,
        "bypass_exact": tally["bypass_exact"] == REPS,
        "reused_cell_refused_atomically": reuse_refusal,
        "unavailable_cell_refused_atomically": out_of_bank_refusal,
    }
    visible = [key for key in truth if truth[key]["family"] != "auxiliary_bypass"]
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks, "pair_counts": tally,
        "unseen_passed": unseen_pass, "replicates_per_family": REPS, "issued_routes": len(truth),
        "max_metered_error": {k: max(errors(i, "sink_typed")[k] for i in visible)
                              for k in ("hazard", "survival")},
        "max_bypass_observed_survival_gap": max(
            abs(observed(a)["survival"] - observed(b)["survival"])
            for a, b in (row["bypass"] for row in vault["pairs"])),
        "public_sha256": digest(folder / "public.json"),
        "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "pairs": detail,
          "per_route_errors": {i: {m: errors(i, m) for m in ("sink_typed", "source_only", "sink_pooled")}
                               for i in truth}})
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
