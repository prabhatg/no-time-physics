#!/usr/bin/env python3
"""Independent post-reveal audit of LAW-0032.

The audit does not import Agent B's audit or instrument code.  It reconstructs
every public preparation row from the revealed quantum ledger, then checks the
frozen hashes, seed commitments, public events, and aggregate count table.
"""
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_text())


LOCAL_APPARATUS = ROOT / "apparatus"
APPARATUS = (
    LOCAL_APPARATUS
    if LOCAL_APPARATUS.exists()
    else (ROOT / "../../../agent-b/instruments/LAW-0032").resolve()
)
config_path = APPARATUS / "reveal/config.json"
seeds_path = APPARATUS / "reveal/SEEDS.json"
truth_path = APPARATUS / "reveal/held-truth-ledger.tsv.gz"
events_path = APPARATUS / "held/held-events.tsv.gz"
counts_path = APPARATUS / "held/held.json"
prov_path = APPARATUS / "held/held-provenance.json"

config = load(config_path)
seeds = load(seeds_path)
counts = load(counts_path)
prov = load(prov_path)

config_bytes = config_path.read_bytes()
seeds_bytes = seeds_path.read_bytes()
counts_bytes = counts_path.read_bytes()
with gzip.open(truth_path, "rb") as stream:
    truth_bytes = stream.read()
with gzip.open(events_path, "rb") as stream:
    event_bytes = stream.read()

hashes = {
    "config": sha(config_bytes) == prov["config_sha256"],
    "seeds": sha(seeds_bytes) == prov["seeds_sha256"],
    "counts": sha(counts_bytes) == prov["counts_sha256"],
    "events_uncompressed": sha(event_bytes) == prov["events_uncompressed_sha256"],
    "truth_uncompressed": sha(truth_bytes) == prov["truth_ledger_uncompressed_sha256"],
}
for who in ("a", "b"):
    hashes[f"{who}_seed_commitment"] = (
        sha(bytes.fromhex(seeds[f"{who}_salt"]) + bytes.fromhex(seeds[f"{who}_seed"]))
        == seeds[f"{who}_commitment"]
    )
material = (
    "no-time-physics|LAW-0032|held|"
    + seeds["forecast_commit"]
    + "|"
    + seeds["b_seed"]
    + "|"
    + seeds["a_seed"]
).encode("ascii")
hashes["held_seed_material"] = sha(material) == prov["held_seed_material_sha256"]

# Index the published per-preparation rows.
with gzip.open(events_path, "rt", newline="") as stream:
    public_rows = {
        (row["arm"], int(row["preparation"])): row
        for row in csv.DictReader(stream, delimiter="\t")
    }

# Gather truth rows by preparation.  The ledger is small enough for an
# explicit one-to-one comparison and this makes omissions visible.
truth = defaultdict(list)
with gzip.open(truth_path, "rt", newline="") as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        truth[(row["arm"], int(row["preparation"]))].append(row)

reconstructed = {}
arm_truth = defaultdict(Counter)
preparation_mismatches = []
for key, rows in truth.items():
    arm, prep = key
    incident = [r for r in rows if r["transport"] == "incident"]
    captures_a = sum(r["captured_by"] == "A" for r in incident)
    captures_b = sum(r["captured_by"] == "B" for r in incident)
    routed_a = sum(r["branch"] == "A" for r in incident)
    routed_b = sum(r["branch"] == "B" for r in incident)
    tap_tokens = [
        r["label"] + r["tapped_on"]
        for r in incident
        if r["tapped_on"] in ("A", "B")
    ]
    expected = {
        "arm": arm,
        "preparation": str(prep),
        "issued": str(len(rows)),
        "meter_hits": str(sum(int(r["meter_hit"]) for r in incident)),
        "ticks_A": str(captures_a // 3),
        "residue_A": str(captures_a % 3),
        "refused_A": str(routed_a - captures_a),
        "ticks_B": str(captures_b // 5),
        "residue_B": str(captures_b % 5),
        "refused_B": str(routed_b - captures_b),
    }
    reconstructed[key] = expected
    public = public_rows.get(key)
    scalar_agreement = public is not None and all(
        public[field] == value for field, value in expected.items()
    )
    public_taps = [] if public is None or public["tap"] == "-" else public["tap"].split()
    # The changed-order arm serializes tap tokens in route order, whereas the
    # truth ledger is in source-label order.  Compare the exact token multiset;
    # ordering itself is already public apparatus metadata, not hidden truth.
    tap_agreement = Counter(public_taps) == Counter(tap_tokens)
    if not (scalar_agreement and tap_agreement):
        preparation_mismatches.append({
            "key": key,
            "expected": expected,
            "public": public,
            "truth_tap_tokens": tap_tokens,
        })
    acc = arm_truth[arm]
    acc["issued"] += len(rows)
    acc["lost_in_relay"] += len(rows) - len(incident)
    acc["incident"] += len(incident)
    acc["meter_hits"] += sum(int(r["meter_hit"]) for r in incident)
    acc["a"] += captures_a
    acc["b"] += captures_b
    acc["refused_A"] += routed_a - captures_a
    acc["refused_B"] += routed_b - captures_b
    acc["copies"] += sum(int(r["copy"]) for r in incident)
    acc["marks"] += sum(int(r["marks"]) for r in incident)
    acc["routed_A"] += routed_a
    acc["routed_B"] += routed_b

# The blocked arm has no truth-ledger quantum by design; demand all of its
# public preparations and readouts remain exactly zero.
blocked = [row for (arm, _), row in public_rows.items() if arm == "H0_blocked"]
blocked_ok = (
    len(blocked) == 2000
    and all(
        row["issued"] == row["meter_hits"] == row["ticks_A"] == row["residue_A"]
        == row["refused_A"] == row["ticks_B"] == row["residue_B"]
        == row["refused_B"] == "0"
        and row["tap"] == "-"
        for row in blocked
    )
)
public_key_set_ok = set(public_rows) == set(reconstructed) | {
    ("H0_blocked", i) for i in range(2000)
}

arms = {}
for arm, acc in sorted(arm_truth.items()):
    public = counts["arms"][arm]
    agreements = {
        field: int(acc[field]) == public[field]
        for field in ("issued", "meter_hits", "a", "b", "refused_A", "refused_B")
    }
    arms[arm] = {
        "issued": int(acc["issued"]),
        "incident": int(acc["incident"]),
        "lost_in_relay": int(acc["lost_in_relay"]),
        "copies": int(acc["copies"]),
        "mean_marks": acc["marks"] / acc["incident"],
        "routed_share_A": acc["routed_A"] / acc["incident"],
        "aggregate_public_agreement": agreements,
    }

violations = {
    "depth_dependent_split": config["scatter_slope_per_mark"] != 0,
    "router_memory": config["router"]["kind"] != "memoryless",
    "duplication": config["duplication"] != 0,
    "stale_reset": any(value != 0 for value in config["reset_residue"].values()),
}

out = {
    "study": "LAW-0032",
    "audit": "Agent A independent post-reveal truth audit",
    "hashes": hashes,
    "truth_preparations": len(truth),
    "public_preparations": len(public_rows),
    "all_truth_rows_reconstruct_public_rows": not preparation_mismatches,
    "public_key_set_complete": public_key_set_ok,
    "blocked_control_exact_zero": blocked_ok,
    "preparation_mismatch_count": len(preparation_mismatches),
    "arms": arms,
    "sealed_world_violations": violations,
}
out["all_checks_pass"] = (
    all(hashes.values())
    and not preparation_mismatches
    and public_key_set_ok
    and blocked_ok
    and all(
        all(arm["aggregate_public_agreement"].values())
        for arm in arms.values()
    )
)
(ROOT / "independent-truth-audit.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
