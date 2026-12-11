#!/usr/bin/env python3
"""T615 (PROBE-0028) · addition after the score: the two further colours of Zeeman's water from his 1915 table.
Usage: python3 addition.py <study dir> <out json>      The archive and the score of record are not touched."""
import copy, json, pathlib, sys
ROOT = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "calibration"))
import score as S, index
design = json.load(open(ROOT / "design.json")); base = json.load(open(ROOT / "inputs" / "readings.json"))["readings"]
w = index.water(18.0)
TABLE = [  # lambda (um), shift without dispersion term, Lorentz, observed, probable error, experiments; KNAW Proc. 18, 398 (1915), table 1
    (0.4500, 0.786, 0.825, 0.826, 0.007, 6), (0.4580, 0.771, 0.808, 0.808, 0.005, 6), (0.5461, 0.637, 0.660, 0.656, 0.005, 9),
    (0.6440, 0.534, 0.551, 0.542, None, 1), (0.6870, 0.500, 0.513, 0.511, 0.007, 10)]
tmpl = next(r for r in base if r["id"] == "F3-1"); new = []
for k, (lam, dF, dL, dexp, pe, n) in enumerate(TABLE, 1):
    own = w(lam) ** 2 - 1.0
    r = dict(copy.deepcopy(tmpl), id="F3-%d" % k, lam_um=lam, A_obs=own * dexp / dF, sigma_A=None if pe is None else own * pe / dF, sigma_label="probable",
             arithmetic=["A_obs = (n^2 - 1 = %.6f) x %.3f / %.3f" % (own, dexp, dF)], experiments=n)
    new.append(r)
same = all(abs(a["A_obs"] - b["A_obs"]) < 1e-12 for a, b in zip(new[:3], [r for r in base if r["id"].startswith("F3")]))
rd = [r for r in base if not r["id"].startswith("F3")] + new
res = S.score(design, rd); rec = S.score(design, base)
out = dict(three_colours_of_record_reproduced_from_the_1915_table=same,
           of_record=dict(verdict=rec["verdict"], kappa=rec["fits"]["one_kappa"]["kappa"], sigma=rec["fits"]["one_kappa"]["sigma"]),
           with_five_colours=dict(verdict=res["verdict"], kappa=res["fits"]["one_kappa"]["kappa"], sigma=res["fits"]["one_kappa"]["sigma"], unscoreable=res["unscoreable"],
                                  z={k: round(v["z"], 3) for k, v in res["readings"].items() if k.startswith("F3") and v.get("scoreable")},
                                  rejects_no_dispersion=res["rejecting_no_dispersion"],
                                  free_speed_scale=res["fits"]["free_speed_scale_per_apparatus"]["by_apparatus"],
                                  liquid=res["fits"]["kappa_per_material_class"]["classes"]["liquid"]),
           zeeman_alone=None)
za = S.analyse(S.build([r for r in new]), design["limit"])
out["zeeman_alone"] = {k: za["fits"][k] for k in ("one_kappa", "one_g_at_kappa_1", "kappa_and_g") if k in za.get("fits", {})}
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True); open(sys.argv[2], "a").write("\n")
print(json.dumps(out, indent=1, sort_keys=True)[:2600])
