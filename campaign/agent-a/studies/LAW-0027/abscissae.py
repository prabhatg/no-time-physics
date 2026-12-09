"""Recover only the velocity coordinate and conservative horizontal extents in Fig. 2.
Usage: python abscissae.py PDF > velocities.csv. Requires PyMuPDF and NumPy.
"""
import csv
import hashlib
from pathlib import Path
import sys

import fitz
import numpy as np


PDF_SHA256 = "e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b"
path = Path(sys.argv[1])
if hashlib.sha256(path.read_bytes()).hexdigest() != PDF_SHA256:
    raise ValueError("Unexpected primary-source bytes")
with fitz.open(path) as pdf:
    pix = fitz.Pixmap(fitz.csRGB, fitz.Pixmap(pdf, pdf[1].get_images()[0][0]))
    assert (pix.width, pix.height) == (1428, 1086)
    rgb = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).astype(int)
r, g, b = rgb.transpose(2, 0, 1)
red = ((r - g) > 25) & ((r - b) > 40)
# The inset and main panel repeat the first three settings. Use them once, with the higher-resolution scale.
# Fit the abscissa against the centers of the labeled axis ticks in the original raster.
main_zero, main_scale = 205.0, (1284.0 - 205.0) / 40.0
inset_zero, inset_scale = 926.5, (1381.5 - 926.5) / 10.0
main = red.copy()
main[:410, 838:] = False   # overlaid inset and callout
main[455:, :894] = False   # illustrative clocks
groups = [("inset", x1, x2) for x1, x2 in ((939, 964), (1094, 1134), (1286, 1350))]
groups += [("main", x1, x2) for x1, x2 in ((570, 639), (757, 850), (945, 1060), (1115, 1245))]
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["setting", "panel", "x_pixel", "extent_left_pixel", "extent_right_pixel",
                 "speed_m_s", "spread_envelope_lo_m_s", "spread_envelope_hi_m_s"])
for i, (panel, x1, x2) in enumerate(groups, 1):
    if panel == "inset":
        horiz = red[68:353, x1:x2].sum(axis=0)
        zero, scale = inset_zero, inset_scale
    else:
        horiz = main[30:925, x1:x2].sum(axis=0)
        zero, scale = main_zero, main_scale
    # Collapse all ordinates. Thick markers and caps are enclosed by these extents.
    # The weighted x centroid provides a provisional center for independent manual verification.
    xpos = np.arange(x1, x2)
    center = float(np.average(xpos, weights=horiz))
    occupied = xpos[horiz >= 2]
    left, right = int(occupied.min()), int(occupied.max())
    assert x1 < left <= center <= right < x2 - 1
    v = (center - zero) / scale
    lo = max(0, (left - 2 - zero) / scale)
    hi = (right + 2 - zero) / scale
    writer.writerow([i, panel, round(center, 3), left, right, round(v, 5), round(lo, 5), round(hi, 5)])
