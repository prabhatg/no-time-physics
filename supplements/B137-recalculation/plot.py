"""Render the five candidate model residuals from the recalculated scores."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / 'clocks/scores.csv').open(newline='') as stream:
    scores = {r['study']: float(r['candidate_pull']) for r in csv.DictReader(stream)}
for ident, models in json.loads((ROOT / 'bao/results.json').read_text()).items():
    scores[ident] = models['LCDM']['signed_pull']

labels = {
    'T368': 'Strontium gradient', 'T369': 'Supernova duration',
    'G430': 'S2 precession', 'G431': 'Transverse BAO', 'G432': 'Radial BAO',
}
def x(value):
    return 490 + 92 * value

parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="312" viewBox="0 0 820 312" role="img" aria-labelledby="title desc">',
         '<title id="title">Recalculated B137 signed residuals</title>',
         '<desc id="desc">All five candidate residuals lie between minus one and plus 1.4 combined standard uncertainties. The two acoustic distance residuals share a radial datum.</desc>',
         '<rect width="820" height="312" fill="white"/>',
         '<g font-family="sans-serif" fill="#172d3b" font-size="15">',
         '<text x="24" y="28" font-size="19" font-weight="bold">B137 predictions compared with published measurements</text>',
         '<rect x="306" y="49" width="368" height="177" fill="#e8f3f0"/>']
for tick in range(-2, 3):
    parts.append(f'<path d="M{x(tick)} 49 V226" stroke="{("#64766e" if tick == 0 else "#c8d9d5")}"/>')
    parts.append(f'<text x="{x(tick)}" y="246" text-anchor="middle">{tick}</text>')
for index, (ident, label) in enumerate(labels.items()):
    y = 70 + 34 * index
    v = scores[ident]
    parts += [f'<text x="24" y="{y+5}">{ident}  {label}</text>',
              f'<circle cx="{x(v):.2f}" cy="{y}" r="6" fill="#155b68"/>',
              f'<text x="749" y="{y+5}" text-anchor="end">{v:+.3f} σ</text>']
parts += ['<text x="490" y="272" text-anchor="middle">Prediction minus measurement (combined standard uncertainties)</text>',
          '<text x="24" y="298" font-size="13">Shaded range: ±2σ. The two BAO comparisons share one measurement.</text>',
          '</g></svg>']
print('\n'.join(parts))
