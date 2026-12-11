"""PROBE-0029 · stage 2 helper.  Usage: python3 transcribe.py inputs/transcriptions.json <out readings.json> [--programmed-exact]
Builds the reading file for the frozen scorer.  Without the flag a programmed or defined quantity (a pulse separation, a
cycle time, a defined frequency) carries no uncertainty and its log-uncertainty is null, as the frozen register says of
any number given without one.  With the flag it is taken as exact (zero).  The window of every row is one cycle, so the
number of spans m is 1; the products do not depend on the window.  Standard library only."""
import json, math, sys
t = json.load(open(sys.argv[1])); exact = "--programmed-exact" in sys.argv; prog = 0.0 if exact else None; R = []
def row(i, cls, **k):
    r = dict(id=i, sector="atoms", role="primary", observable="phase", process="interrogated", entangled=False, count_mapping_registered=False,
             u2=None, s_ln_u2=None, S=None, S_kind="exact", s_ln_S=None, M=None, M_kind="exact", s_ln_M=None, m=None, M_shot=None, q=None, q_kind="exact", q_independent=False, s_ln_q=None)
    r["class"] = cls; r.update(k); return r
a = t["A3"]; c, sc = a["instability_coefficient_at_1s"]; N, sN = a["atoms"]; Tc = a["cycle_s"]
q = math.sqrt(Tc / N) / (math.pi * a["projection_noise_coefficient_same_parameters"])
R.append(row("A3", "ramsey", entangled=True, count_mapping_registered=True, u2=c * c / Tc, s_ln_u2=2 * sc / c, m=1, M_shot=N, M=N, s_ln_M=sN / N, q=q, q_independent=True, s_ln_q=prog))
a = t["A2"]; c, sc = a["instability_coefficient"]; Tc = a["ramsey_s"] + a["dead_s"]; N2 = 2 * a["atoms_per_ensemble"]
R.append(row("A2", "ramsey", count_mapping_registered=True, u2=c * c / Tc, s_ln_u2=2 * sc / c, m=1, M_shot=N2, M=N2, s_ln_M=None, q=2 * a["clock_frequency_hz_recalled"] * a["ramsey_s"], q_independent=True, s_ln_q=prog))
a = t["A1"]; R.append(row("A1", "ramsey", M_kind="lower", u2=None, M=None))
R.append(row("A1b", "ramsey", role="apart")); R.append(row("A4", "ramsey", role="apart", entangled=True))
for i, cls, sec in (("R1", "resonator", "atoms"), ("R2", "resonator", "condensed matter"), ("R3", "resonator", "mechanics"), ("R4", "resonator", "condensed matter"), ("L1", "laser", "optics")):
    R.append(row(i, cls, sector=sec, role="primary" if i in ("R1", "R3", "L1") else "apart", process="inertial"))
for i, sec in (("J1", "biochemistry"), ("J2", "biochemistry"), ("J3", "statistical")):
    R.append(row(i, "jump", sector=sec, role="apart" if i != "J3" else "primary", observable="signed_current", process="continuous_jump"))
R.append(row("E1", "laser", sector="optics", role="apart")); R.append(row("F1", "ramsey", role="apart"))
json.dump(dict(what="readings for the frozen scorer; built by transcribe.py; programmed quantities %s" % ("taken as exact" if exact else "without uncertainty, as the frozen rule is written"), rows=R), open(sys.argv[2], "w"), indent=1); print(len(R), "rows")
