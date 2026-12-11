#!/usr/bin/env python3
"""PROBE-0033 · issue the held-out worlds once.   Usage: python3 hidden/make_issue.py design.json <joint seed> <public dir> <vault dir>
Public: public-NN.json (training counts of all clocks; held-out counts of the probes).  Vault: hidden-NN.json, sealed-NN.json,
truth-NN.json.  Prints one SHA-256 per vault file; no lengths."""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); from apparatus import world as W
design = json.load(open(sys.argv[1])); joint = sys.argv[2]; pub = pathlib.Path(sys.argv[3]); vault = pathlib.Path(sys.argv[4]); pub.mkdir(parents=True, exist_ok=True); vault.mkdir(parents=True, exist_ok=True); com = {}
for k in range(design["issue"]["worlds"]):
    h = W.draw_hidden("%s|%02d" % (joint, k)); p, s, t = W.issue(h)
    json.dump(p, open(pub / ("public-%02d.json" % k), "w"), sort_keys=True)
    for name, obj in (("hidden", h), ("sealed", s), ("truth", t)):
        f = vault / ("%s-%02d.json" % (name, k)); json.dump(obj, open(f, "w"), sort_keys=True); com["%s-%02d.json" % (name, k)] = hashlib.sha256(f.read_bytes()).hexdigest()
json.dump(com, sys.stdout, indent=1, sort_keys=True)
