#!/usr/bin/env python3
"""PROBE-0030 · checks made after the score.  None changes the verdict of record.  Standard library only.
Usage: python3 post-score/extras.py <study dir> <out.json>"""
import copy, json, pathlib, sys
root = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(root)); import score as S
design = json.load(open(root / "design.json")); data = json.load(open(root / "inputs/readings.json")); t = json.load(open(root / "inputs/transcriptions.json")); base = S.score(design, data); o = {}
prim = {k: v for k, v in base["studies"].items() if v["role"] == "primary" and v["scoreable"]}
o["states"] = {k: v["state"] for k, v in prim.items()}
o["f_percent_by_variant"] = {k: [[x["label"], round(100 * x["f"], 2), round(x["z"], 2)] for x in v["variants"]] for k, v in prim.items()}
allf = [x["f"] for v in prim.values() for x in v["variants"]]; o["all_primary_variants_f_percent"] = dict(n=len(allf), lowest=100 * min(allf), highest=100 * max(allf), inside_the_limit=sum(abs(x["z"]) <= design["limit"] for v in prim.values() for x in v["variants"]))
o["half_range_H_percent"] = {k: 100 * v["summary"]["H"] for k, v in prim.items()}
o["summary_z_of_the_mean"] = {k: dict(formal_only=v["summary"]["z_formal_only"], with_H_over_root3=v["summary"]["z_with_H_over_root3"], with_H=v["summary"]["z_with_H"]) for k, v in prim.items()}
def rerun(change):
    d = copy.deepcopy(data); change(d); return S.score(design, d)["verdict"]
def drop(sid, label):
    def f(d):
        for s in d["studies"]:
            if s["id"] == sid: s["variants"] = [v for v in s["variants"] if label not in v["label"]]
    return f
def only(sid):
    def f(d): d["studies"] = [s for s in d["studies"] if s["id"] != sid]
    return f
def met(d): d["meteoritic"]["t_gyr"] = t["meteoritic"]["alternative_M2"]["t_gyr"]; d["meteoritic"]["sigma_measurement_gyr"] = t["meteoritic"]["alternative_M2"]["sigma_gyr"]
o["verdicts_under_changes"] = {
 "as registered": base["verdict"],
 "S3 read as its main calibration only": json.load(open(root / "score-s3-main-only.json"))["verdict"],
 "S2 without the variant its authors favour": rerun(drop("S2", "S 4.00")),
 "second meteoritic age (one inclusion)": rerun(met),
 "without S4": rerun(only("S4")), "without S3": rerun(only("S3")),
 "without S3 and S4": rerun(lambda d: d.update(studies=[s for s in d["studies"] if s["id"] not in ("S3", "S4")])),
 "S4 without the low-metal composition": rerun(drop("S4", "Asplund")),
 "S4 with one equation of state only (Irwin)": rerun(lambda d: [s.update(variants=[v for v in s["variants"] if v["label"].startswith("Irwin") and "Asplund" not in v["label"]]) for s in d["studies"] if s["id"] == "S4"]),
}
d0 = copy.deepcopy(design); d0["delta_myr"] = {k: [0.0, v[1]] for k, v in design["delta_myr"].items()}; o["verdicts_under_changes"]["no offset between the zeros (Delta = 0)"] = S.score(d0, data)["verdict"]
o["apart"] = {k: dict(state=v.get("state"), z_range=v.get("z_range")) for k, v in base["studies"].items() if v["role"] != "primary"}
tm = data["meteoritic"]["t_gyr"]
o["controls_unscoreable_description"] = {
 "C1 a solar age without oscillations": "one study states that fitting non-seismic quantities alone leaves the age uncertain by a factor of two; no number with an uncertainty; second search not used",
 "C2 a weak-interaction chronometer in meteorites": dict(source="Minster, Birck and Allegre, Nature 300, 414 (1982): joint rubidium-strontium isochron of chondrites", age_gyr=4.498, sigma_gyr=0.015, constant_used="1.42e-11 per year (the 1977 convention, not a counting value alone)",
     f_percent=100 * (4.498 - tm) / tm, constant_needed_for_agreement="1.402 +/- 0.008 e-11 per year, 1.3% +/- 0.6% lower", note="later work puts counting and age-comparison values near 1.39 to 1.40; no laboratory-only value with its uncertainty was read, so the row is unscoreable under the frozen rule; second search not used")}
o["forecasts"] = {"agent_b": {"verdict": "UNRESOLVED-MODEL had been given 0.30 (PASS 0.35)", "no study robustly outside": True, "a variant beyond the limit on its formal uncertainty": True, "a value apart because selected for agreement": True,
                              "every study's mean f within 3% of zero": all(abs(v["summary"]["f_mean"]) < 0.03 for v in prim.values()), "seismic older more often than younger": sum(v["summary"]["f_mean"] > 0 for v in prim.values()) > len(prim) / 2, "both controls unscoreable": True},
                  "agent_a": "sealed (sha256:7d9015174450de9ec15517a6ceb19e2970f3453da3e7af267bdc7058e40d8d68), made for the first candidate; not opened"}
json.dump(o, open(sys.argv[2], "w"), indent=1, sort_keys=True); print("extras written")
