#!/usr/bin/env python3
"""PROBE-0028 · stage 2 helper, written and committed BEFORE any reading is transcribed.

It turns the numbers a work prints (inputs/transcriptions.json, written at stage 2) into the readings the frozen
scorer takes, by the rules committed in inputs/mappings.json, and keeps the arithmetic with each reading.

Usage:  python3 inputs/transcribe.py inputs/transcriptions.json <out dir>
        python3 inputs/transcribe.py --selftest
Writes in <out dir>:
  readings.json                  the set of record (D3 by the revised rule; the provisional rule as a secondary line)
  readings-provisional.json      the same with D3 by the provisional rule as primary and the revised rule secondary
  readings-silica-absolute.json  ring readings and model both with Malitson's index taken as already absolute
Each file is scored by the frozen score.py; the three verdicts are printed side by side in the result.

transcriptions.json: {"F1": {"observations": [...], "calculated": x, "calculated_uses": "own factor"|"mean speed",
                             "factor": f},
                      "F2": {"x": .., "pm": ..},
                      "R2": {"observed": .., "calculated": .., "mean_error": .., "own_coefficient": ..} or
                            {"shift": .., "mean_error": .., "l_m": .., "w_m_s": .., "lam_um": ..},
                      "D2": {"alpha": .., "pm": .., "alpha_theor": ..},
                      "D3": {"alpha_e": .., "rms": .., "alpha_Lo": ..},
                      "F3": {"colours": [{"lam_um": .., "coefficient": .., "pe": ..} or
                                         {"lam_um": .., "observed": .., "calculated": .., "pe": ..,
                                          "own_coefficient": ..}], "source": ".."}}
A work that is absent, or lacks what its rule needs, is written as an unscoreable primary reading (A_obs null)."""
import json, math, pathlib, statistics, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "calibration"))
import score as S

C = 299792458.0
TITLES = dict(F1="Fizeau 1851/1859", F2="Michelson and Morley 1886", F3="Zeeman 1914-1916, water", R1="Zeeman and Snethlage 1920, quartz",
              R2="Zeeman et al. 1920-1922, flint glass", D1="Macek et al. 1964", D2="Bilger and Zavodny 1972", D3="Bilger and Stowell 1977",
              D4="Sanders and Ezekiel 1988")


def base(wid, mp, lam=None, medium=None):
    r = dict(id=wid, work=TITLES[wid], primary=True, A_obs=None, sigma_A=None, arithmetic=[])
    r["class"] = mp.get("class", "F"); r["apparatus"] = mp.get("apparatus", wid.lower()); r["material_class"] = mp.get("material_class", "unclassed")
    r["medium"] = medium or mp.get("medium", {"source": "vacuum"}); r["lam_um"] = lam or mp.get("lam_um", 0.6)
    if "exterior" in mp: r["exterior"] = mp["exterior"]
    r["scale_sigma"] = mp.get("scale_sigma", 0.0)
    return r


def a_cal(r):
    c = S.coefficients(r); return S.A_model(c), c


def build(T, M, silica_absolute=False):
    out = []
    W = M["works"]
    # ---- F1
    r = base("F1", W["F1"]); t = T.get("F1")
    if t and t.get("observations") and t.get("calculated"):
        obs = t["observations"]; mean = statistics.fmean(obs); se = statistics.stdev(obs) / math.sqrt(len(obs))
        own = 1.78524 - 1.0
        if t.get("calculated_uses") == "own factor":
            calc = t["calculated"]; f = t["factor"]
            r["scale_sigma"] = (0.05 / math.sqrt(3.0)) / f
            r["arithmetic"].append("calculated %.6g is Fizeau's own with his factor %.4g; common term (0.05/sqrt 3)/%.4g = %.4f" % (calc, f, f, r["scale_sigma"]))
        else:
            calc = t["calculated"] * 1.15
            r["arithmetic"].append("calculated %.6g at the mean speed, times 1.15 (middle of his range) = %.6g" % (t["calculated"], calc))
        r["A_obs"] = own * mean / calc; r["sigma_A"] = own * se / calc; r["sigma_label"] = "standard error of the mean of %d printed observations" % len(obs)
        r["arithmetic"].append("mean of %d observations %.6g, standard error %.4g; A_obs = (m^2 - 1 = %.5f) x %.6g / %.6g = %.6f" % (len(obs), mean, se, own, mean, calc, r["A_obs"]))
    out.append(r)
    # ---- F2
    r = base("F2", W["F2"]); t = T.get("F2")
    if t and t.get("x") is not None:
        _, c = a_cal(r); n2 = c["n"] ** 2
        r["A_obs"] = n2 * t["x"]; r["sigma_label"] = "unlabelled"
        if t.get("pm") is not None: r["sigma_A"] = n2 * t["pm"]
        r["arithmetic"].append("A_obs = n^2 x = %.6f x %.6g = %.6f; uncertainty n^2 x %s" % (n2, t["x"], r["A_obs"], t.get("pm")))
    out.append(r)
    # ---- F3, one reading per colour
    t = T.get("F3"); mp = W["F3"]
    if t and t.get("colours"):
        for k, col in enumerate(t["colours"], 1):
            r = base("F3", mp, lam=col["lam_um"]); r["id"] = "F3-%d" % k
            _, c = a_cal(r)
            if col.get("coefficient") is not None:
                n2 = c["n"] ** 2 if col.get("own_index") is None else col["own_index"] ** 2
                r["A_obs"] = n2 * col["coefficient"]; rel = None if col.get("pe") is None else col["pe"]
                if rel is not None: r["sigma_A"] = n2 * rel
                r["arithmetic"].append("A_obs = n^2 x coefficient = %.6f x %.6g = %.6f" % (n2, col["coefficient"], r["A_obs"]))
            elif col.get("observed") is not None and col.get("calculated"):
                r["A_obs"] = col["own_coefficient"] * col["observed"] / col["calculated"]
                if col.get("pe") is not None: r["sigma_A"] = col["own_coefficient"] * col["pe"] / col["calculated"]
                r["arithmetic"].append("A_obs = own coefficient %.6g x %.6g / %.6g = %.6f" % (col["own_coefficient"], col["observed"], col["calculated"], r["A_obs"]))
            if r["A_obs"] is not None and r["sigma_A"] is None and t.get("pe_fraction") is not None:
                r["sigma_A"] = abs(r["A_obs"]) * t["pe_fraction"]; r["arithmetic"].append("probable error %.4g of the reading, the author's general statement" % t["pe_fraction"])
            r["sigma_label"] = "probable"; out.append(r)
    else:
        out.append(base("F3", mp))
    # ---- R1 (not mapped), R2
    out.append(base("R1", dict(W["R1"], medium={"source": "vacuum"})))
    r = base("R2", W["R2"]); t = T.get("R2")
    if t:
        if t.get("observed") is not None and t.get("calculated"):
            r["A_obs"] = t["own_coefficient"] * t["observed"] / t["calculated"]
            if t.get("mean_error") is not None: r["sigma_A"] = t["own_coefficient"] * t["mean_error"] / t["calculated"]
            r["arithmetic"].append("A_obs = own coefficient %.6g x observed %.6g / calculated %.6g = %.6f" % (t["own_coefficient"], t["observed"], t["calculated"], r["A_obs"]))
        elif t.get("shift") is not None:
            k = t["lam_um"] * 1e-6 * C / (4.0 * t["l_m"] * t["w_m_s"]); r["A_obs"] = t["shift"] * k
            if t.get("mean_error") is not None: r["sigma_A"] = t["mean_error"] * k
            r["arithmetic"].append("A_obs = shift %.6g x lambda c / (4 l w) = %.6g x %.6g = %.6f" % (t["shift"], t["shift"], k, r["A_obs"]))
        r["sigma_label"] = "mean error"
    out.append(r)
    # ---- D1, D4 (not mapped)
    out.append(base("D1", dict(W["D1"], medium={"source": "vacuum"}))); out.append(base("D4", dict(W["D4"], medium={"source": "vacuum"})))
    # ---- rings
    sil = {"source": "fused_silica", "relative_to_air": False} if silica_absolute else {"source": "fused_silica"}
    r = base("D2", W["D2"], medium=sil); t = T.get("D2")
    sec = []
    if t and t.get("alpha") is not None:
        A, c = a_cal(r)
        r["A_obs"] = A * t["alpha"] / t["alpha_theor"]; r["sigma_label"] = "unlabelled"
        if t.get("pm") is not None: r["sigma_A"] = A * t["pm"] / t["alpha_theor"]
        r["arithmetic"].append("A_obs = A_cal %.6f x alpha %.6g / alpha_theor %.6g = %.6f" % (A, t["alpha"], t["alpha_theor"], r["A_obs"]))
        s = dict(r, id="D2-own-index", primary=False, arithmetic=[]); n2 = 1.4571 ** 2
        s["A_obs"] = n2 * t["alpha"]; s["sigma_A"] = None if t.get("pm") is None else n2 * t["pm"]
        s["arithmetic"] = ["A_obs = 1.4571^2 x alpha = %.6f (the thesis index; the frozen rule's first form)" % s["A_obs"]]; sec.append(s)
    out.append(r)
    r = base("D3", W["D3"], medium=sil); t = T.get("D3"); prov = None
    if t and t.get("alpha_e") is not None:
        A, c = a_cal(r)
        r["A_obs"] = A * t["alpha_e"] / t["alpha_Lo"]; r["sigma_label"] = "rms"
        if t.get("rms") is not None: r["sigma_A"] = A * t["rms"] / t["alpha_Lo"]
        r["arithmetic"].append("revised rule: A_obs = A_cal %.6f x alpha_e %.6g / alpha_Lo %.6g = %.6f" % (A, t["alpha_e"], t["alpha_Lo"], r["A_obs"]))
        prov = dict(r, id="D3-provisional-rule", primary=False, arithmetic=[]); n2 = 1.45707 ** 2
        prov["A_obs"] = n2 * t["alpha_e"]; prov["sigma_A"] = None if t.get("rms") is None else n2 * t["rms"]
        prov["arithmetic"] = ["provisional rule (cf7eb2b6): A_obs = 1.45707^2 x alpha_e = %.6f" % prov["A_obs"]]
    out.append(r)
    return out, sec, prov


def write(path, readings):
    json.dump(dict(readings=readings), open(path, "w"), indent=1, ensure_ascii=False); open(path, "a").write("\n")


def main(tpath, outdir):
    T = json.load(open(tpath)); M = json.load(open(HERE / "mappings.json")); out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    rd, sec, prov = build(T, M)
    write(out / "readings.json", rd + sec + ([prov] if prov else []))
    if prov:
        swapped = []
        for r in rd:
            if r["id"] == "D3":
                swapped.append(dict(prov, id="D3", primary=True)); continue
            swapped.append(r)
        d3 = next(r for r in rd if r["id"] == "D3")
        write(out / "readings-provisional.json", swapped + sec + [dict(d3, id="D3-revised-rule", primary=False)])
    rd2, sec2, _ = build(T, M, silica_absolute=True)
    write(out / "readings-silica-absolute.json", rd2)
    for r in rd + sec + ([prov] if prov else []):
        print("%-22s %-9s A_obs=%s sigma_A=%s" % (r["id"], "primary" if r["primary"] else "apart", r["A_obs"], r["sigma_A"]))
        for a in r["arithmetic"]: print("    " + a)


def selftest():
    """Synthetic numbers built from the model itself, so every reading must land on the claim.  No published value."""
    import tempfile
    M = json.load(open(HERE / "mappings.json")); W = M["works"]
    def claim(wid, lam=None, medium=None):
        r = base(wid, W[wid], lam=lam, medium=medium); A, c = a_cal(r); return A, c
    T = {}
    A, c = claim("F1"); calc = 0.2; f = 1.15
    T["F1"] = dict(observations=[A / 0.78524 * calc * f * (1 + e) for e in (-0.02, 0.0, 0.02, 0.01, -0.01)], calculated=calc, calculated_uses="mean speed")
    A, c = claim("F2"); T["F2"] = dict(x=A / c["n"] ** 2, pm=0.02)
    A, c = claim("R2"); T["R2"] = dict(observed=1.0, calculated=1.0, own_coefficient=A, mean_error=0.01)
    T["D2"] = dict(alpha=0.5, pm=0.003, alpha_theor=0.5); T["D3"] = dict(alpha_e=0.5, rms=0.0002, alpha_Lo=0.5)
    cols = []
    for lam in (0.45, 0.55, 0.65):
        A, c = claim("F3", lam=lam); cols.append(dict(lam_um=lam, coefficient=A / c["n"] ** 2, pe=0.004))
    T["F3"] = dict(colours=cols)
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "t.json"; json.dump(T, open(p, "w")); main(p, d)
        design = json.load(open(HERE.parent / "design.json")); worst = 0.0
        for name in ("readings.json", "readings-provisional.json", "readings-silica-absolute.json"):
            res = S.score(design, json.load(open(pathlib.Path(d) / name))["readings"])
            zs = [abs(v["z"]) for k, v in res["readings"].items() if v["primary"] and v["scoreable"] and not (k == "D3" and name == "readings-provisional.json")]
            worst = max([worst] + zs); print(name, "->", res["verdict"], "| largest |z| among readings built on the claim: %.2e" % max(zs))
        print("SELFTEST", "OK" if worst < 1e-6 else "FAILED")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest": selftest()
    else: main(sys.argv[1], sys.argv[2])
