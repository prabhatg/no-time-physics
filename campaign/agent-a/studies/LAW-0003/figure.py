"""Portable, deterministic work-meter figure made from the scored readings."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
scores = json.loads((root / "results.json").read_text())
rows = scores["readings"]
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="670" height="220" viewBox="0 0 670 220">',
         '<rect width="100%" height="100%" fill="white"/>',
         '<g font-family="sans-serif" fill="#222"><text x="20" y="26" font-size="18">Work per issued reset (kBT)</text>']
for i, case in enumerate(["paired", "shuffled"]):
    for j, col in enumerate([0, 2]):
        v = rows[case]["observed"][col]
        y = 50 + (2*i+j)*40
        parts += [f'<text x="20" y="{y+15}">{case}, slot {j+1}</text>',
                  f'<rect x="170" y="{y}" width="{v*2800:.3f}" height="19" fill="{("#277782","#c1592a")[j]}"/>',
                  f'<text x="{176+v*2800:.3f}" y="{y+15}">{v:.5f}</text>']
(root / "figure.svg").write_text("".join(parts) + "</g></svg>\n")
