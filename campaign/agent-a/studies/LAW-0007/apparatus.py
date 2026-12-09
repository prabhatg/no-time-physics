"""Four local transport gates and a two-path density matrix with raw issued readout."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parent
d = json.loads((root / "design.json").read_text())
roots = np.array([1,1j,-1,-1j])
all_codes = list(product(range(4), repeat=4))
det = float(d["efficiency"])
flip = float(d["flip_given_detected"])
rng = np.random.Generator(np.random.PCG64(d["seed"]))
gauge = d["local_gauge_quarters"]


def field_ensemble(row):
    if row.get("identity"):
        return [(0,0,0,0)]
    return [e for e in all_codes if sum(e) % 4 in row["sectors"]]


def profile(edges, orientation, phi):
    # The path basis is |bypass>, |test>. Visibility is set by the
    # independently commissioned input density matrix.
    state = np.array([[1,d["visibility"]],[d["visibility"],1]],dtype=complex)/2
    edge_actions = [roots[e] for e in edges]
    if orientation == "cw":
        edge_actions = [z.conjugate() for z in reversed(edge_actions)]
    for z in edge_actions:
        local = np.diag([1,z])
        state = local @ state @ local.conj().T
    bright = np.array([1, np.exp(1j*phi)])/np.sqrt(2)
    p = float(np.vdot(bright, state @ bright).real)
    return np.array([det*((1-flip)*p + flip*(1-p)),
                     det*((1-flip)*(1-p) + flip*p), 1-det])


def gauge_change(edges):
    return [(u+gauge[(i+1)%4]-gauge[i])%4 for i,u in enumerate(edges)]


result = {}
for row in d["cases"]:
    ensemble = field_ensemble(row)
    phi = row["reference_quarters"]*np.pi/2
    proper = {}
    for arity in (1,2,3):
        for subset in combinations(range(4),arity):
            histogram = Counter(tuple(e[i] for i in subset) for e in ensemble)
            proper[",".join(map(str,subset))] = {
                "distinct":len(histogram),"min":min(histogram.values()),"max":max(histogram.values())}
    records = {}
    for direction in d["orientation_labels"]:
        original = [profile(e,direction,phi) for e in ensemble]
        changed = [profile(gauge_change(e),direction,phi) for e in ensemble]
        mismatch = np.max(np.abs(np.array(original)-np.array(changed)))
        probs = np.mean(original,axis=0)
        counts = rng.multinomial(d["issues_per_orientation"],probs/probs.sum())
        records[direction] = {"issued":d["issues_per_orientation"],"counts":counts.tolist(),
                             "probability":probs.tolist(),"gauge_residual":float(mismatch)}
    result[row["id"]] = {"number_of_fields":len(ensemble),"subset_histograms":proper,"records":records}
print(json.dumps(result,indent=2))
