"""Agent B · LAW-0032 apparatus · audit of the public held record against the revealed truth ledger.  Standard library only.

Usage: python3 audit.py OUT.json        (run from this directory, after the reveal)

Checks the committed hashes of the configuration, the seeds, the public record and the truth ledger; recounts every
arm from the ledger (one line per issued quantum) and compares with the public arm totals; reports the true routed
share, the true losses and the mean mark delivered on each arm, and what the sealed configuration held.
"""
import collections, gzip, hashlib, json, sys

sha = lambda b: hashlib.sha256(b).hexdigest()
config_bytes = open("reveal/config.json", "rb").read()
c, prov, com, held, seeds = json.loads(config_bytes), json.load(open("held/held-provenance.json")), json.load(open("commitment.json")), json.load(open("held/held.json")), json.load(open("reveal/SEEDS.json"))
ledger = gzip.open("reveal/held-truth-ledger.tsv.gz").read()
out = {"study": "LAW-0032", "agent": "B", "kind": "post-reveal audit; no registered number depends on it",
       "hashes": {"configuration_as_committed_at_the_freeze": sha(config_bytes) == com["config_sha256"] == prov["config_sha256"],
                  "truth_ledger_as_posted_before_scoring": sha(ledger) == prov["truth_ledger_uncompressed_sha256"],
                  "public_counts": sha(open("held/held.json", "rb").read()) == prov["counts_sha256"],
                  "public_events": sha(gzip.open("held/held-events.tsv.gz").read()) == prov["events_uncompressed_sha256"],
                  "seeds": sha(open("reveal/SEEDS.json", "rb").read()) == prov["seeds_sha256"],
                  "both_seed_commitments": all(sha(bytes.fromhex(seeds[w + "_salt"]) + bytes.fromhex(seeds[w + "_seed"])) == seeds[w + "_commitment"] for w in "ab"),
                  "held_seed_material": sha(("no-time-physics|LAW-0032|held|" + seeds["forecast_commit"] + "|" + seeds["b_seed"] + "|" + seeds["a_seed"]).encode("ascii")) == prov["held_seed_material_sha256"]},
       "arms": {}}
t = collections.defaultdict(collections.Counter)
for line in ledger.decode().splitlines()[1:]:
    arm, _prep, _label, transport, marks, hit, branch, copy, captured, _tap = line.split("\t")
    k = t[arm]
    k["issued"] += 1
    if transport != "incident":
        k["lost_in_relay"] += 1
        continue
    k["incident"] += 1
    k["meter_hits"] += int(hit)
    k["to_" + branch] += 1
    k["copies"] += int(copy)
    k["marks"] += int(marks)
    for ch in "AB":
        k["captured_" + ch] += captured != "none" and ch in captured
for arm, k in sorted(t.items()):
    h = held["arms"][arm]
    out["arms"][arm] = {"issued": k["issued"], "lost_in_relay": k["lost_in_relay"], "incident": k["incident"], "copies": k["copies"],
                        "true_routed_share_to_A": k["to_A"] / k["incident"], "mean_mark_delivered": k["marks"] / k["incident"],
                        "public_record_agrees": {"issued": k["issued"] == h["issued"], "meter_hits": k["meter_hits"] == h["meter_hits"], "a_equals_captures_of_A": k["captured_A"] == h["a"],
                                                 "b_equals_captures_of_B": k["captured_B"] == h["b"], "routed_to_A": k["to_A"] == h["a"] + h["refused_A"], "routed_to_B": k["to_B"] == h["b"] + h["refused_B"]}}
mu = c["mark_probability"]
out["sealed_configuration"] = {"router": c["router"]["kind"], "trim_on_the_calibration_path": c["scatter_offset"] + c["scatter_slope_per_mark"] * 2 * mu,
                               "change_of_split_from_depth_2_to_depth_6": c["scatter_slope_per_mark"] * 4 * mu, "duplication": c["duplication"], "stale_quantum_at_reset": c["reset_residue"],
                               "capture_efficiency": c["capture"], "dead_after_tick": c["dead_after_tick"], "relay_loss_per_exchange": c["relay_loss"], "mark_probability_per_exchange": mu,
                               "meter_efficiency": c["meter_efficiency"], "tap_efficiency": c["tap_efficiency"]}
out["violations_present"] = {"split_changes_with_depth": c["scatter_slope_per_mark"] != 0, "router_has_memory": c["router"]["kind"] != "memoryless", "duplication": c["duplication"] > 0,
                             "stale_start": max(c["reset_residue"].values()) > 0}
out["all_checks_pass"] = all(out["hashes"].values()) and all(all(a["public_record_agrees"].values()) for a in out["arms"].values())
json.dump(out, open(sys.argv[1], "w"), indent=1)
open(sys.argv[1], "a").write("\n")
print(out["all_checks_pass"], out["violations_present"])
