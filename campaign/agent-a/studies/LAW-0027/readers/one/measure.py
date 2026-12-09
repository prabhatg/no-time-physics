"""Read Figure 2 directly from the registered PDF; output a deterministic JSON record."""
import argparse
import hashlib
import json
from pathlib import Path

import fitz
import numpy as np

EXPECTED = "e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b"

# Visually identified neighborhoods, all in the native raster (pixel centers at integers).
# First three: x, marker y, upper cap y, lower cap y, usable horizontal arm span.
INSET = [(951, 143, 130, 156, 0), (1113, 214, 187, 240, 10), (1317, 297, 271, 324, 19)]
# Last four: x, y, unsigned distance to the vertical stroke ending the horizontal error bar.
MAIN = [(605, 292, 20), (803, 396, 30), (1005, 538, 40), (1182, 729, 49)]


def weighted_coordinate(coords, signal, cutoff=0):
    weights = np.maximum(0, signal - cutoff)
    if weights.sum() <= 0:
        raise ValueError("Missing digitizing signal")
    return float(np.average(coords, weights=weights))


def axis_center(rgb, x1, x2, y):
    ys = np.arange(y - 4, y + 5)
    darkness = np.median(255 - rgb[ys, x1:x2].mean(axis=2), axis=1)
    return weighted_coordinate(ys, darkness, 12)


def inset_caps(red, x, peaks, cutoff):
    out = []
    for peak in peaks:
        ys = np.arange(peak-3, peak+4)
        # Flanks isolated from the thin red vertical shaft.
        xs = x + np.array([-5,-4,-3,3,4,5])
        signal = red[np.ix_(ys, xs)].mean(axis=1)
        out.append(weighted_coordinate(ys, signal, cutoff))
    return out


def stem_x(red, x, cy, cap_y):
    ylo, yhi = cap_y
    ys = np.r_[np.arange(ylo+3,cy-7), np.arange(cy+8,yhi-2)].astype(int)
    xs = np.arange(x-4, x+5)
    return weighted_coordinate(xs, np.median(red[np.ix_(ys,xs)], axis=0), 12)


def horizontal_y(red, x, y, inner, outer, cutoff):
    ys = np.arange(y-4, y+5)
    offsets = np.arange(inner, outer+1)
    xs = x + np.r_[-offsets, offsets]
    profiles = red[np.ix_(ys, xs)]
    # Use a quantile to suppress localized curve overlays without favoring one arm.
    return weighted_coordinate(ys, np.quantile(profiles, .65, axis=1), cutoff)


def main_x(red, x, y, offset):
    # Measure both outboard caps of the long horizontal bar; take their midpoint.
    endpoints = []
    ys = y + np.r_[np.arange(-6,-2),np.arange(3,7)]
    for cx in (x-offset, x+offset):
        xs = np.arange(cx-4,cx+5)
        endpoints.append(weighted_coordinate(xs, red[np.ix_(ys, xs)].mean(axis=0), 20))
    return sum(endpoints)/2


def main_bands(red, x, y, cutoff):
    # The span at x-offset 3..8 pixels broadens again above/below the X waist.
    # The upper percentile preserves the unoccluded side where the curve crosses.
    wings = np.arange(3,9)
    xs = x + np.r_[-wings, wings]
    estimates = []
    for ys in (np.arange(y-12,y-2), np.arange(y+3,y+13)):
        profile = np.quantile(red[np.ix_(ys,xs)], .65, axis=1)
        estimates.append(weighted_coordinate(ys, profile, cutoff))
    return estimates


def round_pair(pair):
    return [round(float(a),2) for a in pair]


def ordinate(yp, ticks):
    (y1,v1),(y2,v2) = ticks
    return v1 + (yp-y1)*(v2-v1)/(y2-y1)


def record():
    args = argparse.ArgumentParser()
    args.add_argument("pdf", type=Path)
    path = args.parse_args().pdf
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise ValueError("Wrong PDF")
    with fitz.open(path) as pdf:
        images = [i for i in pdf[1].get_images(full=True) if i[2:4] == (1428,1086)]
        assert len(images) == 1
        pm = fitz.Pixmap(fitz.csRGB, fitz.Pixmap(pdf, images[0][0]))
        rgb = np.frombuffer(pm.samples, np.uint8).reshape(1086,1428,3).astype(float)
    red = (rgb[:,:,0] - np.maximum(rgb[:,:,1],rgb[:,:,2])).clip(0)
    axes = {"inset":[[round(axis_center(rgb,970,1080,62),2),2e-16],
                     [round(axis_center(rgb,970,1080,359),2),-6e-16]],
            "main":[[round(axis_center(rgb,250,400,26),2),2e-15],
                    [round(axis_center(rgb,250,400,928),2),-1e-14]]}
    items = []
    notes = [
        "Upper and lower cap wings visible beyond the inset X. The blue trace passes above the center, over part of the upper shaft. Horizontal arms are too short to isolate a clean shaft, so the center uses the midpoint of the two cap-wing centroids, with the red X crossing as visual check.",
        "Two red endcaps at the ends of the long vertical stroke, clear of the X. Center measured on red horizontal arms.",
        "The blue trace crosses the upper part of the marker and right horizontal arm. Both outboard cap wings are isolated from the crossing. Center uses both horizontal arms with a 65th-percentile red signal.",
        "Both horizontal cap bands merge into the upper/lower arms of the red X. The blue curve is above the marker.",
        "The blue curve crosses the right arm and right side of the upper band. Both cap bands merge into the X.",
        "The blue curve crosses part of the lower band. Both cap bands merge into the X.",
        "The blue curve cuts the upper band and crosses the right side of the marker. Both cap bands merge into the X."
    ]
    for i,(x,y,top,bot,w) in enumerate(INSET):
        cx = stem_x(red,x,y,(top,bot))
        ix = round(cx)
        ct, cb = inset_caps(red,ix,(top,bot),18)
        cy = (ct+cb)/2 if not w else horizontal_y(red,ix,y,7,w,12)
        items.append(dict(setting=i+1,panel="inset",x_px=round(cx,2),center_y_px=round(cy,2),
                          marker_radius_px=6,cap_top_y_px=round(ct,2),cap_bottom_y_px=round(cb,2),
                          bar_status="resolved",note=notes[i]))
    for i,(x,y,w) in enumerate(MAIN):
        cx = main_x(red,x,y,w)
        ix = round(cx)
        cy = horizontal_y(red,ix,y,12,w-3,16)
        # Changing the cutoff samples the band crest rather than the full stroke.
        variants = np.array([main_bands(red,ix,y,t) for t in (90,120,145)])
        bounds = [[int(np.floor(v.min()-2)),int(np.ceil(v.max()+2))] for v in variants.T]
        items.append(dict(setting=i+4,panel="main",x_px=round(cx,2),center_y_px=round(cy,2),
                          marker_radius_px=9,cap_top_y_px=bounds[0],cap_bottom_y_px=bounds[1],
                          bar_status="bounded",note=notes[i+3]+" The intervals enclose the repeated broad red horizontal bands including a two-pixel allowance for overlap, stroke width, and antialiasing."))
    for s in items:
        cy = s["center_y_px"]
        ticks = axes[s["panel"]]
        top,bot = s["cap_top_y_px"],s["cap_bottom_y_px"]
        if not isinstance(top,list):
            top,bot = [top,top],[bot,bot]
        scale = abs(ordinate(cy+1,ticks) - ordinate(cy,ticks))
        def sci(x): return float(f"{x:.8g}")
        s["center_fractional_frequency"] = sci(ordinate(cy,ticks))
        s["mean_vertical_half_bar_fractional_range"] = [sci(scale*(bot[0]-top[1])/2),sci(scale*(bot[1]-top[0])/2)]
        s["one_pixel_center_shift_fractional"] = sci(scale)
    return dict(schema="LAW-0027-ordinate-reader-1",reader_id="chromatic-wings-01",
                source_sha256=digest,source_exposure="After explicit release, opened only the registered PDF's native Figure 2 via page index 1. Saw its points and fitted curve, and used only the designated panel for each point. No published numerical ordinates, other reader output, or outcome forecasts were consulted.",
                method="Native PDF CMYK image converted to RGB with MuPDF, red dominance R-max(G,B), horizontal-shaft and cap-wing profiles, straight axis calibration. Main-panel bands overlap X limbs, so their coordinates are interval-censored. See measure.py and README.md.",
                coordinate_convention="Native raster, pixel centers integer, y increasing downward.",
                pixel_controls="One-pixel upward/downward motion changes an ordinate by the per-record magnitude with positive/negative sign. Independent one-pixel endpoint motion widens each half-bar range by one pixel at either end. Perturb axis endpoints independently by one pixel in either direction for calibration sensitivity.",
                axes=axes,settings=items)


if __name__ == "__main__":
    print(json.dumps(record(), indent=2, allow_nan=False))
