"""Render the measured and extrapolated deuteron S-tail normalizations."""
import csv
import json
from pathlib import Path

with Path("results.csv").open() as f:
    rows = list(csv.DictReader(f))
target = json.loads(Path("measurements.json").read_text())["anc"]


def x(value):
    return 185 + (value - .58) * 1725


def label(left, top, message, size=16, color="#243448", anchor="start"):
    return f'<text x="{left:.2f}" y="{top:.2f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{message}</text>'


low, high = (x(target["value"] + sign*target["standard_uncertainty"]) for sign in (-1, 1))
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 350" role="img">',
       '<title>Deuteron tail normalization by scattering calibration</title>',
       '<desc>Four predictions lie below the proton-deuteron measurement. The closest prediction uses data through 3 MeV.</desc>',
       '<rect width="780" height="350" fill="white"/><g font-family="sans-serif">',
       label(24,34,"Deuteron S-wave tail normalization",24),
       label(24,59,"Points and whiskers show prediction and fit-only standard uncertainty.",14),
       f'<rect x="{low:.2f}" y="80" width="{high-low:.2f}" height="186" fill="#f8deaa"/>']
names = ["Zero range", "Fit through 1 MeV", "Fit through 2 MeV", "Fit through 3 MeV"]
for i, (row, name) in enumerate(zip(rows, names)):
    y = 100 + i*48
    a, u = float(row["AS_fm_mhalf"]), float(row["u_AS_uncorrelated"])
    svg.extend([label(22,y+6,name), f'<path d="M{x(a-u):.2f} {y} H{x(a+u):.2f}" stroke="#00687b" stroke-width="3"/>',
                f'<circle cx="{x(a):.2f}" cy="{y}" r="5" fill="#00687b"/>'])
for t in (.60,.65,.70,.75,.80,.85,.90):
    svg.extend([f'<path d="M{x(t):.2f} 264 v6" stroke="#677381"/>',label(x(t),290,f'{t:.2f}',14,anchor='middle')])
svg.extend([label(185,316,"S-wave normalization (fm⁻¹ᐟ²)",15), label(185,339,"Shaded band: proton–deuteron result, 0.8781 ± 0.0044.",14), '</g></svg>'])
Path("figure.svg").write_text("\n".join(svg)+"\n")
