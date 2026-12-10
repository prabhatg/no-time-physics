"""Post-score check: vary the aperture but keep issue 82's recorded time and calibration."""
import json

import run


def check():
    scores = json.loads((run.OUT / "scores.json").read_text())
    for u, q0 in run.Q0.items():
        spectra = {s: run.band(u + s * run.DELTA/2) for s in (-1, 1)}
        arm = next(a for a in scores["arms"] if a["u"] == u and a["width"] == .06 and a["direction"] == 1)
        t = arm["marker"]["crest"]
        for radius in (1, 3, 7, run.N // 2):
            run.HOME = run.DIST <= radius
            rates = []
            for center in (run.MOMENTUM[u], 0):
                r = run.phase_ratio(spectra, run.weights(center, .06), t, q0, (), [])
                rates.append(r["ratio"])
            print(f"{u},{t},{radius},{rates[0]/rates[1]:.9f}")


if __name__ == "__main__":
    print("u,recorded_t,readout_radius,relative_beat")
    check()
