#!/usr/bin/env python3
"""PROBE-0032 · rehearsal on synthetic objects.  No measured value is used; the nuclide names are labels only.
Usage: python3 rehearsal/make_synthetic.py <out dir> [draws]      Deterministic; standard library only."""
import json, math, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); import score as S
design = json.load(open(pathlib.Path(__file__).resolve().parent.parent / "design.json"))
NUC = {"Rb": ("beta/alpha", -2.30), "Lu": ("beta/alpha", -2.10), "Re": ("beta/alpha", -2.22), "K": ("capture/alpha", 1.27), "Sm": ("alpha/alpha", -3.40)}
OBJ = [("chondrites", "old", "meteoritic", ["Rb", "Lu", "Re", "Sm"]), ("angrite", "old", "meteoritic", ["Lu", "Sm", "Rb"]), ("eucrite", "old", "meteoritic", ["Lu", "Sm"]), ("iron group", "old", "meteoritic", ["Re"]),
       ("layered intrusion", "middle", "terrestrial", ["Rb", "Lu", "Sm", "K", "Re"]), ("pegmatite", "middle", "terrestrial", ["Rb", "Lu"]), ("porphyry", "young", "terrestrial", ["Re", "K"]), ("tuff", "young", "terrestrial", ["K", "Rb"])]
WORLDS = ["claim true", "one ratio drifted: old objects 4% off for one nuclide", "one rate depends on environment: meteoritic rows 4% off for one nuclide", "one object an open system (4%)",
          "a biased laboratory half-life (4%), every determination", "a universal offset of one decay mode (4%): the same data as the line above", "two laboratory determinations 4% apart",
          "all decay rates drifted together", "closure offsets known only to 3%", "three objects only", "no laboratory uncertainty for two nuclides", "one laboratory's spike 3% off on all its objects",
          "below reach: one ratio drifted by 1.5%", "below reach: a laboratory half-life biased by 1.5%",
          "between the limits: one ratio drifted by 2.2%", "one laboratory's spike 3% off, its correlation registered as 0.9 to 1 and its error common", "the same spike error with the contrasts inside that laboratory set apart"]


def world(w, rng):
    lab = {}; rows = []
    for n, (cls, lr) in NUC.items():
        k = rng.choice([1, 2, 2, 3]); lab[n] = [dict(label="%s lab %d" % (n, j), ln_rho=lr + rng.gauss(0, 0.004), s=0.004) for j in range(k)]
    if w in (4, 5):
        for v in lab["Lu"]: v["ln_rho"] += 0.04
    if w == 13:
        for v in lab["Lu"]: v["ln_rho"] += 0.015
    if w == 6: lab["Rb"] = [dict(label="Rb counting", ln_rho=NUC["Rb"][1] + 0.02, s=0.003), dict(label="Rb ingrowth", ln_rho=NUC["Rb"][1] - 0.02, s=0.003)]
    if w == 10:
        for n in ("Lu", "Re"):
            for v in lab[n]: v["s"] = None
    objs = OBJ[:3] if w == 9 else OBJ
    for o, ep, env, nucs in objs:
        for n in nucs:
            y = NUC[n][1]
            if w in (1, 12, 14) and n == "Lu" and ep == "old": y += {1: 0.04, 12: 0.015, 14: 0.022}[w]
            if w == 2 and n == "Lu" and env == "meteoritic": y += 0.04
            if w == 3 and o == "pegmatite" and n == "Rb": y -= 0.04
            if w in (11, 15, 16) and o in ("layered intrusion", "pegmatite"): y += 0.03
            m = [dict(label="isochron %d" % j, lnR=y + rng.gauss(0, 0.004), s=0.004) for j in range(rng.choice([1, 1, 2]))]
            clo = dict(cls="C0") if w != 8 else dict(cls="C1", lo=-0.03, hi=0.03)
            rows.append(dict(laboratory="laboratory P" if o in ("layered intrusion", "pegmatite") else "laboratory of %s" % o, id="%s/%s" % (o, n), nuclide=n, interaction=NUC[n][0], object=o, epoch=ep, environment=env, role="primary", closure=clo, measurements=m))
    data = dict(s_ln_U=0.001, lab=lab, rows=rows)
    same = [(a["id"], b["id"]) for a in rows for b in rows if a["id"] < b["id"] and a["nuclide"] == b["nuclide"] and {a["object"], b["object"]} == {"layered intrusion", "pegmatite"}]
    if w == 15: data["pair_correlation"] = {"%s|%s" % p: dict(lo=0.9, hi=1.0) for p in same}
    if w == 16: data["pairs_apart"] = [list(p) for p in same]
    return data


out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300; summary = {}
for w, name in enumerate(WORLDS):
    tally = {}
    for d in range(n):
        data = world(w, random.Random(1000 * (5 if w == 5 else w) + d)) if w != 5 else world(4, random.Random(4000 + d))
        r = S.score(design, data); v = r["verdict"].split(":")[0]; tally[v] = tally.get(v, 0) + 1
        if d == 0: json.dump(dict(world=name, readings=data, score=r), open(out / ("first-draw-%d.json" % w), "w"), indent=1, sort_keys=True)
    summary[name] = dict(sorted(tally.items()))
json.dump(summary, open(out / "summary.json", "w"), indent=1)
for k, v in summary.items(): print("%-78s %s" % (k, v))
