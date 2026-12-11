#!/usr/bin/env python3
"""PROBE-0035 · draw the scored held-out set once, after the freeze, from the joint seed (Agent B's committed seed text followed
by Agent A's), and write the COMPLETE scored design the evaluator reads (one authoritative threshold, Agent A's last look).
Usage: python3 hidden/make_issue.py design.json <joint seed> scored-design.json
Matched pairs (Agent A's last look): a charge pair shares loop, field, gap and profile and differs in dm; a gap pair shares
loop, field, dm and profile and differs in gap.  The evaluator requires at least one delivered pair of each class.
The fixed list in design.json is the rehearsal set only and is replaced here."""
import copy, json, math, random, sys
d = json.load(open(sys.argv[1])); rng = random.Random("PROBE-0035 issue|" + sys.argv[2]); runs = []; pairs = []
def add(cat, clock, B, loop, extra=None):
    rid = "%s%02d" % (cat, sum(r["id"].startswith(cat) for r in runs) + 1); r = {"id": rid, "category": cat, "clock": clock, "B": B, "loop": loop}
    if extra: r.update(extra)
    runs.append(r); return rid
for _ in range(3):   # charge pairs: dm 1 against dm 2 (or 3), equal gap dm * g * B
    loop = {"kind": "circle", "omega": rng.uniform(0.2, 1.2), "reverse": rng.random() < 0.5}; B = 400.0; s2 = rng.choice([1.0, 1.0, 1.5])
    a = add("Q", {"s": 0.5, "g": 2.0}, B, dict(loop)); b = add("Q", {"s": s2, "g": 2.0 / (2 * s2)}, B, dict(loop)); pairs.append([a, b, "charge"])
for _ in range(3):   # gap pairs: same dm, gap differs by a factor 2 to 4
    loop = {"kind": "circle", "omega": rng.uniform(0.2, 1.2), "reverse": rng.random() < 0.5}; s = rng.choice([0.5, 1.0]); g = rng.choice([1.0, 2.0]) / (2 * s) * 2
    a = add("G", {"s": s, "g": g}, 400.0, dict(loop)); b = add("G", {"s": s, "g": g * rng.choice([2.0, 4.0])}, 400.0, dict(loop)); pairs.append([a, b, "gap"])
clock = lambda: (lambda s: {"s": s, "g": 2.0 / (2 * s)})(rng.choice([0.5, 1.0]))
for _ in range(3): add("D", clock(), 400.0, {"kind": "deformed", "omega": rng.uniform(0.3, 1.1), "amp": rng.uniform(0.1, 0.4), "reverse": rng.random() < 0.5})
for _ in range(2): add("E", clock(), 400.0, {"kind": "eight", "theta": rng.uniform(0.4, 1.1)})
for _ in range(2): add("W", clock(), 400.0, {"kind": "circle", "omega": rng.uniform(0.2, 0.7), "winding": 2})
for _ in range(4): add("R", clock(), rng.choice([200.0, 400.0]), {"kind": "circle", "omega": rng.uniform(0.3, 1.1), "tilt": rng.uniform(0.4, 1.3), "reverse": rng.random() < 0.5})
add("Z", clock(), 400.0, {"kind": "static"})
for _ in range(2): add("N", clock(), 400.0, {"kind": "circle", "omega": rng.uniform(0.8, 1.2)}, {"T": 0.01, "steps": 400})
rng.shuffle(runs)
sd = copy.deepcopy(d); sd["held_out"] = runs; sd["pairs"] = pairs; sd["minimum_graded_runs"] = d["scored_set"]["minimum_graded_runs"]
sd["status"] = "SCORED DESIGN drawn from the joint seed by hidden/make_issue.py"; sd["joint_seed_sha256"] = __import__("hashlib").sha256(sys.argv[2].encode()).hexdigest()
json.dump(sd, open(sys.argv[3], "w"), indent=1, sort_keys=True)
