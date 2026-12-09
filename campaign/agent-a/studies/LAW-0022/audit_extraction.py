"""Crosscheck released filled-symbol centers with pdfplumber/pdfminer independently.

Usage: python audit_extraction.py primary.pdf extraction_directory
It reads the source's filled vector graphics anew, calibrates ticks and repeats
windowing and selection before comparing to the primary MuPDF output.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import pdfplumber

EXPECTED_SHA = "43bf2890c8b02beb2d5873d82f9d58a288ed84af2427d8d29188a6c497e8f4e9"
PALETTE = {(255, 0, 0): 2, (0, 161, 161): 3, (255, 128, 0): 4, (0, 170, 0): 5}


def unique(listing):
    if len(listing) != 1:
        raise ValueError("Reference tick not uniquely located")
    return listing[0]


def read_rows(path):
    with path.open() as f:
        return [(int(r["N"]), float(r["x_mK2"]), float(r["P_fW"]))
                for r in csv.DictReader(f)]


def compare(left, right):
    if len(left) != len(right):
        raise ValueError("Independent study counts differ")
    differences = []
    for (n, x, y), (m, z, w) in zip(sorted(left), sorted(right), strict=True):
        if n != m:
            raise ValueError("Independent channel layouts differ")
        differences.append((abs(x - z), abs(y - w)))
    return [max([c[i] for c in differences], default=0.) for i in (0, 1)]


def extract(source, target):
    if hashlib.sha256(source.read_bytes()).hexdigest() != EXPECTED_SHA:
        raise ValueError("Source checksum mismatch")
    with pdfplumber.open(source) as doc:
        p = doc.pages[2]
        ticks = p.lines
        xaxis = [unique([item["x0"] for item in ticks if abs(item["x0"] - guess)<.5
                    and item["width"]<.01 and 214.7<item["top"]<214.9 and 218.2<item["bottom"]<218.4])
                 for guess in (339.3,462.2)]
        yaxis = [unique([item["top"] for item in ticks if abs(item["top"]-guess)<.5
                    and item["height"]<.01 and 339.2<item["x0"]<339.4 and 342.7<item["x1"]<342.9])
                 for guess in (215.2,60.5)]
        rows = []
        for v in p.rects+p.curves:
            if not v["fill"] or not v["stroke"] or not (337<v["x0"] and v["x1"]<503):
                continue
            if not (55<v["top"] and v["bottom"]<222 and 1.8<v["height"]<3.8 and 1.8<v["width"]<3.8):
                continue
            rgb = v["non_stroking_color"]
            if not isinstance(rgb, tuple) or len(rgb)!=3:
                continue
            n = PALETTE.get(tuple(round(x*255) for x in rgb))
            if n is None:
                continue
            xpt = (v["x1"]+v["x0"])/2
            ypt = (v["top"]+v["bottom"])/2
            if n == 4:
                vertices = {(round(x,5),round(y,5)) for x,y in v["pts"]}
                if len(vertices) != 3:
                    raise ValueError("Cannot resolve triangle centroid")
                xpt = sum(x for x,_ in vertices)/3
                ypt = sum(y for _,y in vertices)/3
            xx = (xpt-xaxis[0])*400/(xaxis[1]-xaxis[0])
            yy = (ypt-yaxis[0])/(yaxis[1]-yaxis[0])
            if 120<=xx<=240:
                rows.append((n,xx,yy))
    selected = []
    for n in range(2,6):
        same_channel=[r for r in rows if r[0]==n]
        if same_channel:
            selected.append(min(same_channel,key=lambda r:(abs(r[1]-180),r[1])))
    sums = {"source": EXPECTED_SHA, "engine": f"pdfplumber {pdfplumber.__version__}",
            "independent_x_axis_endpoints_pt": xaxis, "independent_y_axis_endpoints_pt": yaxis,
            "eligible_rows": len(rows), "selected_rows": len(selected),
            "coordinates": ["x_mK2","P_fW"], "tolerances": [0.1, 0.0001],
            "eligible_max_abs_difference": compare(rows,read_rows(target/"eligible.csv")),
            "selected_max_abs_difference": compare(selected,read_rows(target/"selected.csv"))}
    sums["pass"] = all(v < tol for key in ("eligible_max_abs_difference","selected_max_abs_difference")
                       for v,tol in zip(sums[key],sums["tolerances"],strict=True))
    (target/"independent-extraction.json").write_text(json.dumps(sums,indent=2)+"\n")
    if not sums["pass"]:
        raise SystemExit("Independent extraction exceeds registered precision")

if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source",type=Path); ap.add_argument("output",type=Path)
    args=ap.parse_args(); extract(args.source,args.output)
