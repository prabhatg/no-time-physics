"""Issue 101. All position and phase readouts use independent preparations."""
import csv
import gzip
import io
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "ring-return"
sys.path.insert(0, str(SOURCE))
import run as ring

REPS = 256
SEED = 2026121001
BUDGETS = (65536, 8388608)
WORLDS = ("contact", "equal", "reader")
LIMIT = 2.326348
MARKER_ISSUES = 2048


def position_laws():
    laws = {}
    with gzip.open(SOURCE / "marker.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            t = int(row["t"])
            direction = int(row["direction"])
            if float(row["width"]) != .06 or direction < 0 or t >= 520:
                continue
            h, a = float(row["home"]), float(row["antipode"])
            law = laws.setdefault((int(row["u"]), direction), [])
            assert len(law) == t
            law.append([.8*h, .8*a, .8*(1-h-a), .2])
    return laws


def trigger(counts):
    armed = None
    for t, (home, away, outside, lost) in enumerate(counts):
        if armed is None:
            if away >= 82 and home < 62:
                armed = t
        elif home >= 123:
            return armed, t + 1
    return armed, None


def phase_reader(u):
    bands = {sign: ring.band(u + sign*ring.DELTA/2) for sign in (-1, 1)}

    @lru_cache(None)
    def read(t, moving):
        weights = ring.weights(ring.MOMENTUM[u] if moving else 0, .06)
        raw = []
        contact, uniform = ring.tags(bands, weights, t, ring.Q0[u], (), raw)
        return float(raw[0][1]), float((contact * uniform.conjugate()).imag)
    return read


def measure(rng, n, home, signal, efficiencies, bias):
    """Draw full physical counts before decoding which port meant plus."""
    normal = rng.binomial(n, .5)
    rows = []
    for swap, issued in enumerate((normal, n-normal)):
        inside = rng.binomial(issued, home)
        sector = rng.binomial(inside, .5)
        plus = rng.binomial(sector, (1+signal)/2)
        inputs = (plus, sector-plus) if not swap else (sector-plus, plus)
        detected = [rng.binomial(inputs[j], efficiencies[j] * (1+bias if j == swap else 1-bias))
                    for j in (0, 1)]
        rows.append([swap, issued, issued-inside, inside-sector, sector-sum(detected), *detected])
    return rows


def decode(rows):
    plus = total = 0
    for swap, issued, outside, other, missed, a, b in rows:
        assert issued == outside + other + missed + a + b
        plus += (a,b)[swap]
        total += a+b
    return plus, total


def score(lap, stationary):
    x, n = decode(lap)
    y, m = decode(stationary)
    if not min(n, m) or x+y in (0,n+m):
        return None
    p = (x+y)/(n+m)
    return float((x/n-y/m) / np.sqrt(p*(1-p)*(1/n+1/m)))


def write_csv(name, rows):
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator="\n").writerows(rows)
    (ROOT / name).write_bytes(gzip.compress(buf.getvalue().encode(), mtime=0))


def main():
    rng = np.random.Generator(np.random.PCG64(SEED))
    laws = position_laws()
    traces = {}
    summaries = []
    triggers = [["u","rep","moving","armed","read_index"]]
    data = [["u","rep","world","budget","moving","swapped","issued","outside","other_sector",
             "missed","A","B"]]
    decisions = [["u","rep","world","budget","read_index","z","detected"]]
    for u in (3,6):
        read = phase_reader(u)
        marker_times = {}
        for moving in (0,1):
            law = np.asarray(laws[u,moving])
            counts = rng.multinomial(MARKER_ISSUES, law, size=(REPS, len(law)))
            assert np.all(counts.sum(axis=-1) == MARKER_ISSUES)
            # The fourth count is 2048 minus these three stored counts.
            traces[f"u{u}_moving{moving}"] = counts[:, :, :3].astype("<u2")
            marker_times[moving] = []
            for rep, trace in enumerate(counts):
                armed, t = trigger(trace)
                triggers.append([u, rep, moving, armed, t])
                marker_times[moving].append(t)
        times = [t for t in marker_times[1] if t is not None]
        valid = sum(320 <= t <= 480 for t in times)
        false = sum(t is not None for t in marker_times[0])
        summary = dict(u=u, in_window=valid, no_marker=REPS-len(times), stationary_triggers=false,
                       times=np.percentile(times,[0,50,100]).tolist() if times else [],
                       marker_pass=valid/REPS >= .95 and false/REPS <= .01, tests=[])
        for world in WORLDS:
            for budget in BUDGETS:
                hits = undefined = 0
                for rep, t in enumerate(marker_times[1]):
                    z = None
                    if t is not None:
                        readings = []
                        for moving in (1,0):
                            home, signal = read(t, moving)
                            ports = (.88,.64) if moving else (.64,.88)
                            bias = .02 if moving and world == "reader" else 0
                            rows = measure(rng, budget, home, signal if world == "contact" else 0, ports, bias)
                            readings.append(rows)
                            data.extend([u,rep,world,budget,moving,*r] for r in rows)
                        z = score(*readings)
                    hit = z is not None and z > LIMIT
                    hits += int(hit)
                    undefined += int(z is None)
                    decisions.append([u,rep,world,budget,t,z,int(hit)])
                passed = None
                if world == "equal":
                    passed = hits/REPS <= .035
                elif budget == BUDGETS[1]:
                    passed = hits/REPS >= .90
                elif world == "contact":
                    passed = hits/REPS < .50
                summary["tests"].append(dict(world=world, budget=budget, hits=hits,
                                             undefined=undefined, gate=passed))
        summaries.append(summary)
    np.savez_compressed(ROOT / "positions.npz", **traces)
    write_csv("triggers.csv.gz", triggers)
    write_csv("ports.csv.gz", data)
    write_csv("decisions.csv.gz", decisions)
    (ROOT / "summary.json").write_text(json.dumps(summaries, indent=2)+"\n")
    for s in summaries:
        print(s)
    if any(not s["marker_pass"] or any(x["gate"] is False for x in s["tests"]) for s in summaries):
        raise SystemExit("Registered gate failed. All rows retained.")


if __name__ == "__main__":
    main()
