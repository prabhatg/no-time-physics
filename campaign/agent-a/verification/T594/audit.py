"""Independent post-reveal audit. Pass the published PROBE-0012 directory."""
import cmath
import gzip
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

study = Path(sys.argv[1])
forecast = json.loads((study / "forecasts.json").read_text())
cells = ["EE", "EL", "LE", "LL"]
frequency, spin, controls, counts = {}, {}, {}, {}
with gzip.open(study / "held/held-events.tsv.gz", "rt") as events:
    for line in events:
        name, *columns = line.rstrip().split("\t")
        if name.startswith("control/"):
            channel = name.split("/")[1]
            signs, = columns
            assert len(signs) == 30000 and set(signs) <= set("+-?")
            fitted = forecast["controls"][channel]
            controls[channel] = ((signs.count("+")-signs.count("-"))/30000 - fitted["mean"])/fitted["sd"]
            continue
        pair = name.split("/")[1]
        a,b,s = columns
        assert len(a) == len(b) == len(s) == 400000
        assert set(a+b) <= set("EL?") and set(s) <= set("+-?")
        h = Counter(zip(a,b,s))
        for x,y in cells:
            tag = pair,x+y
            frequency[tag] = sum(h[x,y,c] for c in "+-?")/len(s)
            spin[tag] = (h[x,y,"+"]-h[x,y,"-"])/len(s)
        counts[pair] = len(s)
observed = np.array([v[k,c] for v in (frequency,spin) for k in ("25","26") for c in cells])
models = dict(forecast["models"])
for p in sorted((study / "reveal/agent-a").glob("*.json")):
    models[p.stem] = json.loads(p.read_text())
scores = {}
for label, model in models.items():
    delta = observed - model["mean"]
    scores[label] = float(delta @ np.linalg.solve(model["cov"], delta))

# Closed-form Fourier integral of each centered ballistic parabola.
# Average the phase over launch angles directly, without a Bessel implementation.
gravity = 9.80665
period = math.sqrt(8*.060/gravity)
omega = 2*math.pi/period
factors = {}
for route, sequence in {"A":"1LSLLSS1","B":"1LSLSLS1","C":"1LSLSSL1"}.items():
    for swapped in (False,True):
        path = list(sequence)
        if swapped:
            path[1], path[2] = path[2], path[1]
        start = 0.
        total = 0j
        for letter in path:
            duration = period * {"1":1., "L":1.12, "S":.88}[letter]
            u = omega * duration / 2
            area = 2*gravity*(math.sin(u)-u*math.cos(u))/omega**3
            total += area*cmath.exp(1j*(omega*start+u))
            start += duration
        amplitude = abs(total)*1.83247e8*.76077e-6
        factors[route+("-swapped" if swapped else "")] = sum(
            math.cos(amplitude*math.cos(math.tau*i/512)) for i in range(512))/512
error = max(abs(v-forecast["bessel_fundamental"][k]) for k,v in factors.items())
assert error < 1e-11
assert len(controls) == 2 and all(abs(z)<2.807 for z in controls.values())
assert {k for k,v in scores.items() if v <= 32} == {"candidate","A-high_B-low"}
print(json.dumps(dict(scores=scores,controls=controls,held_primary=counts,
                      nominal_spin_factor_max_error=error),indent=2))
