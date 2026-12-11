#!/usr/bin/env python3
"""PROBE-0035 · draw the scored held-out set once, after the freeze, from the joint seed (Agent B's committed seed text followed
by Agent A's).  Usage: python3 hidden/make_issue.py design.json <joint seed> issue.json
Every category that discriminates a rival is drawn a fixed number of times, with random parameters, so the scored set
was never rehearsed.  The fixed set in design.json is the rehearsal set only."""
import json, math, random, sys
d = json.load(open(sys.argv[1])); rng = random.Random("PROBE-0035 issue|" + sys.argv[2]); runs = []
clocks = [{"s": 0.5}, {"s": 1.0}, {"s": 1.5}]
def clock(gap_equal=True):
    c = dict(rng.choice(clocks)); c["g"] = (1.0 / (2 * c["s"])) * rng.choice([1.0, 2.0]) if gap_equal else rng.choice([0.5, 1.0, 2.0, 4.0]) / (2 * c["s"]); return c
def add(cat, loop, c=None, B=None):
    runs.append({"id": "%s%02d" % (cat, sum(r["id"].startswith(cat) for r in runs) + 1), "category": cat, "clock": c or clock(), "B": B or rng.choice([200.0, 400.0]), "loop": loop})
for _ in range(4): add("Q", {"kind": "circle", "omega": rng.uniform(0.2, 1.3), "reverse": rng.random() < 0.5})                      # charge ratio, equal gaps
for _ in range(3): add("G", {"kind": "circle", "omega": rng.uniform(0.2, 1.3)}, clock(False))                                          # unequal gaps
for _ in range(4): add("D", {"kind": "deformed", "omega": rng.uniform(0.3, 1.1), "amp": rng.uniform(0.1, 0.4), "reverse": rng.random() < 0.5})
for _ in range(2): add("E", {"kind": "eight", "theta": rng.uniform(0.4, 1.1)})
for _ in range(2): add("W", {"kind": "circle", "omega": rng.uniform(0.2, 0.7), "winding": 2})
for _ in range(5): add("R", {"kind": "circle", "omega": rng.uniform(0.3, 1.1), "tilt": rng.uniform(0.4, 1.3), "reverse": rng.random() < 0.5})
add("Z", {"kind": "static"})
for _ in range(2): add("N", {"kind": "circle", "omega": rng.uniform(0.8, 1.3)}); runs[-1]["T"] = 0.01; runs[-1]["steps"] = 400
rng.shuffle(runs)
json.dump({"joint_seed_sha256_prefix": None, "held_out": runs}, open(sys.argv[3], "w"), indent=1, sort_keys=True)
