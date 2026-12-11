"""PROBE-0028 · synthetic rehearsal.  Shows that the frozen scorer can fail, and what it cannot see.  No published drag
reading is used: precisions are round numbers of the size Agent B expects from memory, and the flint and quartz
indices are invented.
Usage: python3 make_synthetic.py <out dir> [draws per world]"""
import json, pathlib, random, sys
root = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(root))
import score as S

AIR = {"source": "air", "t_c": 20.0}
FLINT = {"source": "stated", "points": [[0.4861, 1.6321], [0.5893, 1.6200], [0.6563, 1.6150]], "sigma_n": 1e-4}
QUARTZ = {"source": "stated", "points": [[0.4861, 1.5497], [0.5893, 1.5442], [0.6563, 1.5419]], "sigma_n": 1e-4}
SILICA = {"source": "fused_silica"}


def register():
    R = []
    for lam in (0.4500, 0.4580, 0.5461, 0.6440, 0.6870):
        R.append(dict(id="F-water-%d" % round(lam * 1e4), work="F3", **{"class": "F"}, apparatus="tube-1915", medium={"source": "water", "t_c": 18.0}, material_class="liquid", lam_um=lam, rel=0.012, scale_sigma=0.01, primary=True, sigma_label="standard"))
    R.append(dict(id="F-water-white", work="F2", **{"class": "F"}, apparatus="tube-1886", medium={"source": "water", "t_c": 18.0}, material_class="liquid", lam_um=0.57, rel=0.05, scale_sigma=0.0, primary=True, sigma_label="unlabelled"))
    R.append(dict(id="F-water-1851", work="F1", **{"class": "F"}, apparatus="tube-1851", medium={"source": "water", "t_c": 18.0}, material_class="liquid", lam_um=0.55, rel=None, scale_sigma=0.0, primary=True))
    for lam in (0.4750, 0.5380, 0.6510): R.append(dict(id="R-flint-%d" % round(lam * 1e4), work="R2", **{"class": "R"}, apparatus="rods-1920", medium=FLINT, exterior=AIR, material_class="glass", lam_um=lam, rel=0.03, scale_sigma=0.005, primary=True, sigma_label="standard"))
    R.append(dict(id="R-quartz", work="R1", **{"class": "R"}, apparatus="rods-1919", medium=QUARTZ, exterior=AIR, material_class="crystal", lam_um=0.5461, rel=0.07, scale_sigma=0.005, primary=True, sigma_label="standard"))
    R.append(dict(id="D-silica-1972", work="D2", **{"class": "F"}, apparatus="ring-1972", medium=SILICA, material_class="glass", lam_um=0.6328, abs_alpha=0.003, primary=True, sigma_label="standard"))
    R.append(dict(id="D-silica-1977", work="D3", **{"class": "F"}, apparatus="ring-1977", medium=SILICA, material_class="glass", lam_um=0.6328, abs_alpha=0.0002, primary=True, sigma_label="standard"))
    R.append(dict(id="T-glass", work="T1", **{"class": "T"}, apparatus="disc-1975", medium=FLINT, material_class="glass", lam_um=0.5461, rel=0.02, primary=False, sigma_label="standard"))
    return R


WORLDS = {
 "W0-claim-true": dict(),
 "W1-kappa-1.002": dict(kappa=1.002),
 "W2-kappa-1.01": dict(kappa=1.01),
 "W3-kappa-1.05": dict(kappa=1.05),
 "W4-no-dispersion": dict(g=0.0),
 "W5-frequency-swapped": dict(swap=True),
 "W6-tube-speeds-3-percent-high": dict(scale={"tube-1915": 1.03, "tube-1886": 1.03}),
 "W7-every-speed-scale-hides-kappa-1.01": dict(kappa=1.01, absorb=True),
 "W8-glass-has-its-own-cone": dict(kappa_by={"glass": 1.01}),
 "W9-uncertainties-missing": dict(strip=True),
 "W10-only-water": dict(only="F"),
 "W11-kappa-1.01-without-the-rings": dict(kappa=1.01, drop_rings=True),
 "W12-kappa-1.05-without-the-rings": dict(kappa=1.05, drop_rings=True),
}


def issue(world, rng):
    out = []
    for r in register():
        rd = {k: v for k, v in r.items() if k not in ("rel", "abs_alpha")}
        c = S.coefficients(rd); kappa = world.get("kappa_by", {}).get(r["material_class"], world.get("kappa", 1.0))
        g = world.get("g", 1.0) if not world.get("swap") else (c["swap_g"] if c["swap_g"] is not None else 1.0)
        truth = S.A_model(c, kappa, g) * world.get("scale", {}).get(r["apparatus"], 1.0)
        if world.get("absorb"):                       # each apparatus's own speed scale hides kappa as well as one number can
            mates = [S.coefficients({k: v for k, v in x.items() if k not in ("rel", "abs_alpha")}) for x in register() if x["apparatus"] == r["apparatus"]]
            truth *= sum(S.A_model(m) / S.A_model(m, kappa, 1.0) for m in mates) / len(mates)
        sig = None if r.get("rel") is None and r.get("abs_alpha") is None else (r["rel"] * abs(S.A_model(c)) if r.get("rel") else r["abs_alpha"] * c["n"] ** 2)
        if world.get("strip") and r["apparatus"] not in ("tube-1915",): sig = None
        if world.get("only") and r["class"] != world["only"] and r["primary"]: continue
        if (world.get("only") or world.get("drop_rings")) and r["apparatus"].startswith("ring"): continue
        rd["A_obs"] = truth + (rng.gauss(0.0, sig) if sig else 0.0); rd["sigma_A"] = sig
        out.append(rd)
    return out


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); draws = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    design = json.load(open(root / "design.json")); summary = {}
    for name, world in WORLDS.items():
        rng = random.Random("PROBE-0028 rehearsal " + name); tally = {}; kap = []; first = None
        for k in range(draws):
            res = S.score(design, issue(world, rng)); v = res["verdict"].split(":")[0]; tally[v] = tally.get(v, 0) + 1
            if "fits" in res: kap.append(res["fits"]["one_kappa"]["kappa"])
            if first is None: first = res
        json.dump(first, open(out / (name + "-first-draw.json"), "w"), indent=1, sort_keys=True)
        f = first.get("fits", {})
        summary[name] = dict(world={k: v for k, v in world.items()}, draws=draws, verdicts=dict(sorted(tally.items())), mean_pooled_kappa=sum(kap) / len(kap) if kap else None,
                             first_draw=dict(verdict=first["verdict"], one_kappa=f.get("one_kappa"), one_g=f.get("one_g_at_kappa_1"), free_speed_scale=dict(kappa=f.get("free_speed_scale_per_apparatus", {}).get("kappa"), sigma=f.get("free_speed_scale_per_apparatus", {}).get("sigma"), without_leverage=f.get("free_speed_scale_per_apparatus", {}).get("apparatus_without_leverage")),
                                             rejecting_no_dispersion=first.get("rejecting_no_dispersion"), insensitive=first.get("insensitive"), family_limit=first.get("family_limit"),
                                             model_scores={k: dict(joint=round(v["joint_log_density"], 2), marginal=round(v["marginal_sum"], 2), beyond=v["beyond"]) for k, v in first.get("model_scores", {}).items()}))
        print("%-40s %s  mean kappa %s" % (name, dict(sorted(tally.items())), None if not kap else round(sum(kap) / len(kap), 5)))
    json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
