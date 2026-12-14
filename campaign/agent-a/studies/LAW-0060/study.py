"""LAW-0060: local custody, paired endpoint logs, and adversarial omission.

Use issue, forecast, score in order. Forecast opens the public packet only.
"""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 600039
BASE = 100
LONG = 104
REPEATS = 32
CALIBRATIONS = 12
TRIALS = 4_000_000
TOL = 0.01
CARRIER = "carrier-0"
SIDES = ("left", "right")
GAIN = LONG / BASE


def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def physically_transfer(rng, rounds):
    inventory = [[CARRIER], []]
    start = deepcopy(inventory)
    logs = [[], []]
    moves, nonces = [], set()
    for _ in range(rounds):
        for sender in (0, 1):
            receiver = 1 - sender
            nonce = rng.bytes(8).hex()
            if nonce in nonces:
                raise ValueError("Repeated nonce")
            nonces.add(nonce)
            # Removing from sender creates one in-flight token, credited once.
            assert sum(map(len, inventory)) == 1
            tag = inventory[sender].pop()
            assert sum(map(len, inventory)) + 1 == 1 and tag == CARRIER
            logs[sender].append(["send", tag, nonce])
            logs[receiver].append(["accept", tag, nonce])
            inventory[receiver].append(tag)
            assert sum(map(len, inventory)) == 1
            moves.append((sender, nonce))
    return {"start": start, "finish": deepcopy(inventory), "endpoints": logs}, moves


def mark_receipts(rng, moves):
    receipts = [{"a": [], "b": []}, {"a": [], "b": []}]
    for direction, nonce in moves:
        for detector in ("a", "b"):
            if rng.random() < 0.96:
                receipts[direction][detector].append(nonce)
    return receipts


def join_marks(before, after):
    return [{key: a[key] + b[key] for key in ("a", "b")} for a, b in zip(before, after)]


def clock_truth(rng, rounds, gain):
    factor = (rounds / BASE) * gain
    return {"cycles": float(rng.normal(1000 * factor, 0.2)),
            "survived": int(rng.binomial(TRIALS, math.exp(-0.18 * factor))),
            "issued": TRIALS}


def prefix_ledger(ledger, rounds):
    # Each endpoint has one send and one accept per round.
    return {**ledger, "endpoints": [side[:2 * rounds] for side in ledger["endpoints"]]}


def issue(folder):
    assert BASE * GAIN == LONG
    rng = np.random.default_rng(SEED)
    calibration = []
    public, vault, pairs = {}, {}, []
    for _ in range(CALIBRATIONS):
        ledger, moves = physically_transfer(rng, BASE)
        calibration.append({"ledger": ledger, "marks": mark_receipts(rng, moves),
                            "clocks": clock_truth(rng, BASE, 1.0)})

    def add(family, rounds, ledger, marks, clocks, missing_emissions):
        key = rng.bytes(10).hex()
        if key in public:
            raise ValueError("Repeated route join ID")
        public[key] = {"ledger": deepcopy(ledger), "marks": deepcopy(marks)}
        vault[key] = {"family": family, "ratio": rounds / BASE, "clocks": deepcopy(clocks),
                      "missing_emissions": missing_emissions}
        return key

    for _ in range(REPEATS):
        complete, moves = physically_transfer(rng, LONG)
        short = prefix_ledger(complete, BASE)
        prefix_marks = mark_receipts(rng, moves[:2 * BASE])
        suffix_moves = moves[2 * BASE:]
        extended_marks = join_marks(prefix_marks, mark_receipts(rng, suffix_moves))
        # Native clock likelihoods agree, so one draw is valid for both.
        clocks = clock_truth(rng, LONG, 1.0)
        short_id = add("short_shared_gain", BASE, short, prefix_marks, clocks, 0)
        sup_id = add("suppressed_mark", LONG, complete, prefix_marks, clocks, len(suffix_moves))
        hidden_id = add("hidden_rounds", LONG, short, prefix_marks, clocks, len(suffix_moves))
        blind_id = add("common_receiver_blackout", LONG, complete, prefix_marks, clocks, 0)
        add("nominal_long", LONG, complete, extended_marks, clocks, 0)
        broken = deepcopy(complete)
        recipient_log = broken["endpoints"][1]
        assert recipient_log[2 * BASE][0] == "accept"
        del recipient_log[2 * BASE]
        add("unilateral_log_loss", LONG, broken, prefix_marks, clocks, len(suffix_moves))
        pairs.append({"short": short_id, "suppressed": sup_id,
                      "hidden": hidden_id, "blackout": blind_id})

    write(folder / "public.json", {"calibration": calibration, "routes": public})
    write(folder / "vault.json", {"routes": vault, "pairs": pairs})


def count_handoffs(ledger):
    start, finish, sides = (ledger[name] for name in ("start", "finish", "endpoints"))
    if start != [[CARRIER], []] or sum(map(len, finish)) != 1:
        return None
    cursor, counts, all_tags = [0, 0], [set(), set()], set()
    owner = 0
    while any(cursor[i] < len(sides[i]) for i in (0, 1)):
        dest = 1 - owner
        if cursor[owner] >= len(sides[owner]) or cursor[dest] >= len(sides[dest]):
            return None
        sent, got = sides[owner][cursor[owner]], sides[dest][cursor[dest]]
        if len(sent) != 3 or sent[0] != "send" or sent[1] != CARRIER:
            return None
        nonce = sent[2]
        if got != ["accept", CARRIER, nonce] or nonce in all_tags:
            return None
        all_tags.add(nonce)
        counts[owner].add(nonce)
        cursor[owner] += 1
        cursor[dest] += 1
        owner = dest
    if finish[owner] != [CARRIER] or finish[1 - owner] != [] or not all(counts):
        return None
    return counts


def mark_summary(records):
    counts, observed = [], []
    for row in records:
        a, b = set(row["a"]), set(row["b"])
        overlap = len(a & b)
        if overlap == 0:
            return None
        counts.append((len(a) + 1) * (len(b) + 1) / (overlap + 1) - 1)
        observed.append(a | b)
    return math.sqrt(counts[0] * counts[1]), observed


def native_hazard(record):
    return -math.log(record["survived"] / record["issued"])


def forecast(folder):
    public = read(folder / "public.json")
    # No vault read and no held-out native clock input.
    reference = public["calibration"]
    reference_ledgers = [count_handoffs(row["ledger"]) for row in reference]
    reference_marks = [mark_summary(row["marks"]) for row in reference]
    assert all(reference_ledgers) and all(reference_marks)
    hop_ref = mean(math.sqrt(len(a) * len(b)) for a, b in reference_ledgers)
    mark_ref = mean(entry[0] for entry in reference_marks)
    cycles_ref = mean(row["clocks"]["cycles"] for row in reference)
    hazard_ref = mean(native_hazard(row["clocks"]) for row in reference)
    calls = {}
    for key, row in public["routes"].items():
        ledger = count_handoffs(row["ledger"])
        marks = mark_summary(row["marks"])
        call = {"mark_ratio": marks[0] / mark_ref if marks is not None else None}
        if ledger is None or marks is None:
            call["refused"] = "unmatched endpoint ledger or zero receiver overlap"
        elif any(not observed <= carried for carried, observed in zip(ledger, marks[1])):
            call["refused"] = "observed relay nonce absent from the ledger"
        else:
            ratio = math.sqrt(len(ledger[0]) * len(ledger[1])) / hop_ref
            call.update({
                "ledger_ratio": ratio,
                "cycles": ratio * cycles_ref,
                "hazard": ratio * hazard_ref,
                "ledger_direction_counts": [len(s) for s in ledger],
                "unseen_by_either_receiver": [len(carried - observed)
                                             for carried, observed in zip(ledger, marks[1])],
            })
        calls[key] = call
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def near(prediction, target):
    return abs(prediction / target - 1) <= TOL


def score(folder):
    packet, vault, forecasts = (read(folder / name) for name in
                                ("public.json", "vault.json", "forecasts.json"))
    if forecasts["public_sha256"] != digest(folder / "public.json"):
        raise ValueError("The public packet changed after forecasting")
    calls = forecasts["calls"]
    assert calls.keys() == vault["routes"].keys() == packet["routes"].keys()

    def full_equal(a, b):
        return packet["routes"][a] == packet["routes"][b] and (
            vault["routes"][a]["clocks"] == vault["routes"][b]["clocks"]
        )

    scored = []
    for pair in vault["pairs"]:
        short, sup, hid, black = map(pair.get, ("short", "suppressed", "hidden", "blackout"))
        a, b, h, c = (calls[k] for k in (short, sup, hid, black))
        low, high = (vault["routes"][key]["ratio"] for key in (short, sup))
        scored.append({
            "join_ids": pair,
            "exact_clock_and_marks_crossed": (
                vault["routes"][short]["clocks"] == vault["routes"][sup]["clocks"]
                and packet["routes"][short]["marks"] == packet["routes"][sup]["marks"]
                and a["mark_ratio"] == b["mark_ratio"]
            ),
            "ledger_separates": ("ledger_ratio" in a and "ledger_ratio" in b
                                 and near(a["ledger_ratio"], low) and near(b["ledger_ratio"], high)),
            "four_unseen_per_direction": all(n >= LONG - BASE for n in b.get("unseen_by_either_receiver", []))
                                         and len(b.get("unseen_by_either_receiver", [])) == 2,
            "accurate_snapshots_still_equal": (
                all(packet["routes"][short]["ledger"][k] == packet["routes"][hid]["ledger"][k]
                    for k in ("start", "finish"))
            ),
            "hidden_rounds_exact": full_equal(short, hid) and a == h and high * (1 - TOL) > low * (1 + TOL),
            "emission_vs_blackout_exact": (
                full_equal(sup, black) and b == c and
                vault["routes"][sup]["missing_emissions"] != vault["routes"][black]["missing_emissions"]
            ),
        })

    refusals, dual_clock_passes, absolute_clock_errors = [], [], []
    for key, truth in vault["routes"].items():
        call = calls[key]
        if truth["family"] == "unilateral_log_loss":
            refusals.append("refused" in call)
        if truth["family"] == "nominal_long":
            clock = truth["clocks"]
            passed = "refused" not in call and near(call["cycles"], clock["cycles"]) and near(
                call["hazard"], native_hazard(clock)
            )
            dual_clock_passes.append(passed)
            if "refused" not in call:
                absolute_clock_errors.extend((abs(call["cycles"] / clock["cycles"] - 1),
                                              abs(call["hazard"] / native_hazard(clock) - 1)))

    counts = {key: sum(row[key] for row in scored) for key in scored[0] if key != "join_ids"}
    counts.update({"one_sided_refusals": sum(refusals), "both_nominal_clocks": sum(dual_clock_passes)})
    checks = {name: value == REPEATS for name, value in counts.items() if name != "both_nominal_clocks"}
    checks["both_nominal_clocks"] = counts["both_nominal_clocks"] >= 30
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL",
        "counts": counts, "registered_cases_per_family": REPEATS,
        "issued_routes": len(calls),
        "max_nominal_clock_relative_error": max(absolute_clock_errors, default=None),
        "checks": checks, "public_sha256": digest(folder / "public.json"),
        "vault_sha256": digest(folder / "vault.json"), "calls_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "pair_details": scored})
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
