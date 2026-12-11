"""PROBE-0030 · stage 2 helper.  Turns inputs/transcriptions.json and inputs/admissions.json into a readings file.
Usage: python3 transcribe.py inputs/transcriptions.json inputs/admissions.json <out readings.json> [--s3-main-only]
A stated 2-sigma half-life term is halved.  For S2 a variant is the mean of its two degrees with their uncertainties
added in quadrature, as the paper does for its headline.  Standard library only."""
import json, math, sys
t = json.load(open(sys.argv[1])); adm = json.load(open(sys.argv[2]))["studies"]; s3main = "--s3-main-only" in sys.argv
m = t["meteoritic"]; out = dict(what="readings for the frozen scorer; built by transcribe.py", meteoritic=dict(t_gyr=m["t_gyr"], sigma_measurement_gyr=m["sigma_measurement_gyr"], sigma_half_lives_gyr=m["half_life_term_2sigma_gyr"] / 2.0), studies=[])
def study(i, variants, role="primary", suffix=""):
    a = adm[i]; out["studies"].append(dict(id=i + suffix, group=a["group"], role=role, zero_class=a["zero_class"], variants=[dict(label=l, t_gyr=x, sigma_gyr=s) for l, x, s in variants]))
study("S1", t["S1"]["variants"])
study("S2", [(l, (a + b) / 2.0, math.hypot(sa, sb)) for l, a, sa, b, sb in t["S2"]["by_degree"]])
study("S3", t["S3"]["main_calibration_only"] if s3main else t["S3"]["variants"])
study("S4", t["S4"]["variants"]); study("S5", t["S5"]["variants"]); study("S6", t["S6"]["variants"]); study("S8", t["S8"]["variants"])
study("S2", [("favoured headline", *t["S2"]["favoured_headline"])], role="apart", suffix="-favoured")
study("S4", [("v%d" % k, x, s) for k, (x, s) in enumerate(t["S4"]["apart"]["error-integrated likelihood"])], role="apart", suffix="-error-integrated")
study("S4", [("v%d" % k, x, s) for k, (x, s) in enumerate(t["S4"]["apart"]["median statistics"])], role="apart", suffix="-median")
study("S8", [("v%d" % k, x, s) for k, (x, s) in enumerate(t["S8"]["apart"]["ratios"])], role="apart", suffix="-ratios")
study("S8", [("v%d" % k, x, s) for k, (x, s) in enumerate(t["S8"]["apart"]["with a pre-main-sequence phase"])], role="apart", suffix="-pms")
study("S1", [("v%d" % k, x, s) for k, (x, s) in enumerate(t["S1"]["apart"]["single degree"])], role="apart", suffix="-single-degree")
json.dump(out, open(sys.argv[3], "w"), indent=1); print(len(out["studies"]), "studies")
