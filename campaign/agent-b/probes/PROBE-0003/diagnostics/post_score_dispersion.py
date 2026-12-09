"""POST-SCORE: distribution of sum z^2 (observed - apparatus mean, true reader table) over groups of 12 hold blocks."""
import json, sys
import numpy as np
import pathlib
P3 = str(pathlib.Path(__file__).resolve().parents[1])
sys.path.insert(0, P3 + "/reveal/sealed-source/apparatus"); sys.path.insert(0, P3 + "/evaluator")
import acquire_hold as ah
import instrument as ins
hidden, design = json.load(open(P3 + "/reveal/hidden-settings.json")), json.load(open(P3 + "/design.json"))
phases = [hidden["settings"]["H%02d" % k]["ramsey_phase"] for k in range(1, 13)]
groups = int(sys.argv[1]); sums = {"holdout": [], "quadrature": []}; allz = {"holdout": [], "quadrature": []}
for g in range(groups):
    h = dict(hidden); h["seed"] = int(hidden["seed"]) + 1000003 * (g + 1)
    app = ah.HoldApparatus(h, design); T = app.table
    acc = {"holdout": 0.0, "quadrature": 0.0}
    for k, phase in enumerate(phases):
        block = app.echo("H%02d" % (k + 1), phase)
        for kind in acc:
            c = np.asarray(block[kind]["counts"]).sum(axis=0); n = c.sum(); lm = block[kind]["latent_mean"]; t = lm[1] + lm[3]
            pi = ins.unfold(c, T); z = (pi[1] + pi[3] - t) / np.sqrt(t * (1 - t) / n); acc[kind] += z * z; allz[kind].append(z)
    for kind in acc: sums[kind].append(acc[kind])
for kind in sums:
    s = np.array(sums[kind]); z = np.array(allz[kind])
    print("%s: groups %d  mean sum z^2 %.2f (expect ~12)  max %.1f  fraction >= 24.5: %.3f   rms z %.3f  max|z| %.2f" % (kind, groups, s.mean(), s.max(), (s >= 24.5).mean(), np.sqrt((z ** 2).mean()), np.abs(z).max()))
