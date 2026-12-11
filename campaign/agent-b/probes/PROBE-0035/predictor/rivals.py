"""PROBE-0035 · predictor: six rival rules.  Each reads only the run specification (clock, field, loop geometry) and one
calibration reading; it never sees the apparatus output of a held-out run.  Every rule has the form
phase = k * feature (mod 2 pi), k fitted on the single calibration run (and C also given Agent A's fixed k = -2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); from common import geometry as G

def features(spec):
    p = G.path(spec["loop"]); dm = 2 * spec["clock"]["s"]; gap = dm * spec["clock"]["g"] * spec["B"]
    Om = G.solid_angle_intrinsic(p); Ol = G.lab_projection_feature(p); w = G.winding(p); rec = G.meridian_crossings(p)
    return {"C": dm * Om, "E": gap * Om, "W": dm * w, "A": Om, "L": dm * Ol, "R": dm * rec}

def calibrate(cal_spec, cal_phase):
    f = features(cal_spec); return {k: (cal_phase / v if abs(v) > 1e-12 else 0.0) for k, v in f.items()}

def predict(spec, k):
    f = features(spec); out = {r: math.remainder(k[r] * f[r], 2 * math.pi) for r in f}
    out["C-fixed"] = math.remainder(-2 * f["C"], 2 * math.pi); return out
