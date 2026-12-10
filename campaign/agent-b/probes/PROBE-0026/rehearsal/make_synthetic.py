"""Agent B · PROBE-0026 · synthetic rehearsal and coverage.  Standard library only.  No published reading is used.

Usage: python3 make_synthetic.py ../inputs/register.json OUT_DIR

Synthetic readings are drawn about a made-up truth with made-up uncertainties of realistic size, then scored by the
registered scorer.  Worlds: one length; a common fractional excess of echo over geometric distance; one gravitational
reading biased; one campaign biased; most readings unread; a control that is not flagged.  Then a coverage study:
how often the primary verdict fails when the candidate is true, and how large an excess it resolves.
"""
import json, math, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
reg_path, out_dir = sys.argv[1], sys.argv[2]
reg = json.load(open(reg_path)); os.makedirs(out_dir, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import score

SIG = {"T-GILL-1889": 0.0045, "T-EROS-1900-HINKS-PHOT": 0.003, "T-EROS-1900-HINKS-MICR": 0.004, "T-EROS-1900-PERRINE": 0.003, "T-MARS-1924": 0.005, "T-EROS-1931": 0.0015,
       "D-RABE-1950": 0.0006, "D-LUNAR-INEQUALITY-1911": 0.006, "V-ABERRATION-1911": 0.006, "V-RADIAL-1928": 0.004, "S-PIONEER-V-1960": 0.0008,
       "R-GOLDSTONE-1961": 0.001, "R-JODRELL-1961": 0.017, "R-USSR-1961": 0.002, "R-RCA-1961": 0.003}


def world(rng, excess=0.0, bias=None, unread=(), control_offset=0.45):
    """excess: fractional excess of the echo distance over the geometric one, for every non-radar reading."""
    base = score.evaluate(reg, {"held_out": []})["prediction"]
    tau0, pi0 = base["light_seconds"], base["parallax_arcsec"]
    held = []
    for s in reg["held_out_sources"]:
        i = s["id"]
        if i in unread:
            continue
        if s["class"] == "R":
            v = tau0 + rng.gauss(0, math.hypot(SIG[i], base["sigma_light_seconds"]))
        else:
            v = pi0 * (1.0 + excess) + rng.gauss(0, SIG[i]) + (bias or {}).get(i, 0.0)
        held.append({"id": i, "value": "%.5f" % v, "u": "%g" % SIG[i], "u_kind": "standard", "source": "synthetic", "secondary": False})
    return {"synthetic": True, "held_out": held, "control": {"id": "K-MILLSTONE-1958", "value": "%.4f" % (tau0 - control_offset), "u": "0.01", "u_kind": "standard", "source": "synthetic"}}


def run(name, readings):
    p = os.path.join(out_dir, "synthetic-%s.json" % name); q = os.path.join(out_dir, "synthetic-%s-score.json" % name)
    json.dump(readings, open(p, "w"), indent=1); open(p, "a").write("\n")
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), "score.py"), reg_path, p, q], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return json.load(open(q))["verdict"]


rng = random.Random(26)
worlds = {"one-length": world(rng), "echo-excess": world(rng, excess=-6e-4), "gravitational-bias": world(rng, bias={"D-RABE-1950": 0.0042}),
          "campaign-bias": world(rng, bias={"T-EROS-1900-HINKS-PHOT": 0.012, "T-EROS-1900-HINKS-MICR": 0.012, "T-EROS-1900-PERRINE": 0.012}),
          "most-unread": world(rng, unread=("T-GILL-1889", "T-EROS-1900-HINKS-PHOT", "T-EROS-1900-HINKS-MICR", "T-EROS-1900-PERRINE", "T-MARS-1924", "D-LUNAR-INEQUALITY-1911", "V-RADIAL-1928")),
          "control-not-flagged": world(rng, control_offset=0.002)}
verdicts = {k: run(k, v) for k, v in worlds.items()}
# coverage
N = 4000
cov = {"worlds_per_row": N, "candidate_true": {}, "excess": {}}
fails = sum(not score.evaluate(reg, world(rng))["verdict"].startswith("PASS") for _ in range(N))
cov["candidate_true"] = {"primary_verdict_not_PASS": fails, "fraction": fails / N,
                         "nominal_for_eight_independent_primary_readings": 1 - (1 - 0.001) ** 8}
for ex in (-1e-4, -2e-4, -3e-4, -5e-4, -8e-4, 3e-4, 8e-4):
    f = d = 0
    for _ in range(N // 4):
        e = score.evaluate(reg, world(rng, excess=ex))
        f += e["verdict"].startswith("FAIL"); d += e["rival_R1"].get("standing") == "favoured over the candidate"
    cov["excess"]["%+.0e" % ex] = {"fail_transfer_fraction": f / (N // 4), "rival_favoured_fraction": d / (N // 4)}
json.dump({"lane": "PROBE-0026", "kind": "synthetic rehearsal, no published reading", "verdicts": verdicts, "coverage": cov}, open(os.path.join(out_dir, "coverage-study.json"), "w"), indent=1)
open(os.path.join(out_dir, "coverage-study.json"), "a").write("\n")
for k, v in verdicts.items():
    print("%-22s %s" % (k, v))
print(json.dumps(cov, indent=1))
