"""Extract Sivre et al. Fig. 2b numerical markers from the pinned, user-supplied PDF.

Usage: python extract.py /path/to/1802.04993v1.pdf output_directory
This script neither downloads nor redistributes the article.
"""
import argparse
import csv
from hashlib import sha256
import json
import math
from pathlib import Path

import pymupdf

DIGEST = "43bf2890c8b02beb2d5873d82f9d58a288ed84af2427d8d29188a6c497e8f4e9"
COLORS = {2: (1., 0., 0.), 3: (0., 161/255, 161/255), 4: (1., 128/255, 0.),
          5: (0., 170/255, 0.)}
SHAPES = {2: "re", 3: "cccc", 4: "lll", 5: "llll"}
SELECTION = (120., 240., 180.)
COLS = ["N", "drawing", "x_mK2", "P_fW", "x_pt", "y_pt"]


def close_color(a, b):
    return a is not None and len(a) == len(b) and max(abs(i-j) for i, j in zip(a, b)) < .001


def one(values):
    if len(values) != 1:
        raise ValueError(f"Ambiguous vector-axis reference ({len(values)} candidates)")
    return values[0]


def calibration(draws):
    # Use only major ticks whose labels are 0/200/400 mK², 0/1 fW. The axes'
    # distinct baseline, below y=0, is expressly excluded.
    black = [d["rect"] for d in draws if d["type"] == "s" and close_color(d["color"], (0, 0, 0))
             and len(d["items"]) == 1 and d["items"][0][0] == "l"]
    x = [one([r.x0 for r in black if abs(r.x0 - target) < 1 and r.width < .005
              and 214 < r.y0 < 215.5 and 217.8 < r.y1 < 218.8])
         for target in (339.3, 400.75, 462.2)]
    y = [one([r.y0 for r in black if abs(r.y0 - target) < 1 and r.height < .005
              and 339.0 < r.x0 < 339.6 and 342.5 < r.x1 < 343.2])
         for target in (215.2, 60.5)]
    return x, y


def extract(pdf, output):
    if sha256(pdf.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Primary PDF checksum mismatch")
    with pymupdf.open(pdf) as doc:
        page = doc.load_page(2)
        draws = page.get_drawings()
    xt, yt = calibration(draws)
    mx = 400 / (xt[2] - xt[0])
    my = 1 / (yt[1] - yt[0])
    low, high, target = SELECTION
    eligible = []
    all_shapes = []
    for d in draws:
        r = d["rect"]
        # Actual experimental markers are single filled/stroked colored closed paths.
        # Dashed theoretical curves, legend text/keys, open markers, error strokes
        # and the separate left-hand graph cannot satisfy these same conditions.
        if d["type"] != "fs" or not (337 < r.x0 and r.x1 < 502.8 and 55 < r.y0 and r.y1 < 222):
            continue
        if not (1.8 < r.width < 3.8 and 1.8 < r.height < 3.8):
            continue
        which = [n for n, color in COLORS.items() if close_color(d["fill"], color)
                 and close_color(d["color"], color)]
        if not which:
            continue
        n = one(which)
        signature = "".join(x[0] for x in d["items"])
        xpt, ypt = (r.x0+r.x1)/2, (r.y0+r.y1)/2
        if n == 4 and signature == "lll":
            corners = {(round(p.x, 5), round(p.y, 5))
                       for item in d["items"] for p in item[1:]}
            if len(corners) != 3:
                raise ValueError("Triangle does not have three distinct vertices")
            xpt = sum(x for x, _ in corners) / 3
            ypt = sum(y for _, y in corners) / 3
        xm, pf = (xpt - xt[0]) * mx, (ypt - yt[0]) * my
        if low <= xm <= high:
            if signature != SHAPES[n]:
                raise ValueError(f"Unrecognized marker path at drawing {d['seqno']}")
            row = dict(N=n, drawing=d["seqno"], x_mK2=xm, P_fW=pf, x_pt=xpt, y_pt=ypt)
            eligible.append(row)
            all_shapes.append(dict(N=n, drawing=d["seqno"], fill_RGB=d["fill"], path=signature,
                                   width_pt=r.width, height_pt=r.height))
    selected = []
    missing = []
    for n in sorted(COLORS):
        choices = [row for row in eligible if row["N"] == n]
        if choices:
            selected.append(min(choices, key=lambda row: (abs(row["x_mK2"]-target),
                                                         row["x_mK2"], row["drawing"])))
        else:
            missing.append(n)
    output.mkdir(parents=True, exist_ok=True)
    for name, rows in (("eligible.csv", eligible), ("selected.csv", selected)):
        with (output / name).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    meta = {"pdf_sha256": DIGEST, "page_1_based": 3, "panel": "2b", "pymupdf": pymupdf.VersionBind,
            "nominal_base_mK": 8.1, "pdf_coordinate_origin": "upper left; x right, y down",
            "x_axis_ticks_pt": xt, "x_axis_ticks_mK2": [0, 200, 400],
            "y_axis_ticks_pt": yt, "y_axis_ticks_fW": [0, 1],
            "x_linear_mK2_per_pt": mx, "y_linear_fW_per_pt": my,
            "middle_xtick_calibration_residual_mK2": (xt[1]-xt[0])*mx - 200,
            "selection_x_window_and_target_mK2": list(SELECTION), "missing_N": missing,
            "marker_definition": "centroid of the three unique triangle vertices for N=4; bounding-box center otherwise",
            "eligible_shapes": sorted(all_shapes, key=lambda r: (r["N"],r["drawing"])),
            "marker_source": "published figure, no raw acquisition logs or unplotted covariance"}
    (output / "extraction.json").write_text(json.dumps(meta, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("primary_pdf", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    extract(args.primary_pdf, args.output)
