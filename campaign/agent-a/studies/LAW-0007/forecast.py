"""Analytic oriented Wilson-product prediction; no propagator or outcome input."""
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parent
d = json.loads((root / "design.json").read_text())
k = d["visibility"] * d["efficiency"] * (1 - 2*d["flip_given_detected"])
result = {}
for row in d["cases"]:
    phi = row["reference_quarters"] * math.pi/2
    holonomy = sum(1j**t for t in row["sectors"]) / len(row["sectors"])
    entry = {}
    for model, w in (("retained", holonomy), ("factorized", 1 if row.get("identity") else 0)):
        phases = (w, w.conjugate())
        analyzer = complex(math.cos(phi), -math.sin(phi))
        signed = [k*(x*analyzer).real for x in phases]
        entry[model] = {"oriented_signed":signed,"difference":(signed[0]-signed[1])/2}
    result[row["id"]] = entry
print(json.dumps(result, indent=2))
