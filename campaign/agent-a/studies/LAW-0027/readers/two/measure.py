"""Digitize native Figure 2. Usage: python reader-two/measure.py successor-work/source.pdf > reader-two/reader.json"""
from pathlib import Path
from hashlib import sha256
from io import BytesIO
import json
import sys
import fitz
import numpy as np
from PIL import Image

data = Path(sys.argv[1]).read_bytes()
digest = sha256(data).hexdigest()
assert digest == 'e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b'
doc = fitz.open(stream=data, filetype='pdf')
xref, = [t[0] for t in doc[1].get_images() if t[2:4] == (1428, 1086)]
im = Image.open(BytesIO(doc.extract_image(xref)['image']))
assert im.mode == 'CMYK'
a = np.asarray(im).astype(float)
# The red data have yellow ink and little cyan. Cyan rejects black and blue;
# the noise floor suppresses JPEG background. No tracing of the blue curve.
red = np.maximum(a[:, :, 2] - a[:, :, 0] - 20, 0)
black = a[:, :, 3]

def centroid(pos, weights):
    return float(np.average(pos, weights=weights))

def row_center(im, cols, lo, hi):
    rows = np.arange(lo, hi + 1)
    return centroid(rows, im[rows[:, None], cols].sum(axis=1))

def col_center(im, rows, lo, hi):
    cols = np.arange(lo, hi + 1)
    return centroid(cols, im[rows[:, None], cols].sum(axis=0))

def record(n, x, y, rad, top, bot, status, note):
    return dict(setting=n, panel='inset' if n <= 3 else 'main',
                x_px=round(x, 2), center_y_px=round(y, 2), marker_radius_px=rad,
                cap_top_y_px=top, cap_bottom_y_px=bot, bar_status=status, note=note)

# Use the top and bottom frame lines at labeled end ticks. Long horizontal
# strips far from labels or perpendicular ticks suppress the JPEG variation.
inset_cols, main_cols = np.arange(960, 1340), np.arange(290, 1400)
axes = {'inset': [[round(row_center(black, inset_cols, 60, 64), 2), 0.2e-15],
                  [round(row_center(black, inset_cols, 357, 361), 2), -0.6e-15]],
        'main': [[round(row_center(black, main_cols, 24, 28), 2), 2e-15],
                 [round(row_center(black, main_cols, 925, 930), 2), -10e-15]]}

settings = []
# Native positions picked in an enlarged raster and checked on CMYK ink scanlines.
# For cap y, read the wings, excluding the vertical axis of each error bar.
# Intermediate vertical stems yield x away from the center, caps and blue overlay.
insets = [
    dict(x=951, stem=list(range(132, 135)) + list(range(151, 155)),
         top=(128, 132), bottom=(154, 159), capcols=[947,948,953,954,955],
         note='The upper stem crosses blue above the X, but both cap wings are visible. The short transverse uncertainty at the center cannot isolate center y; the midpoint of the opposing X arms sets y.'),
    dict(x=1113, stem=list(range(193, 206)) + list(range(221, 237)),
         top=(184, 190), bottom=(236, 243), capcols=[1109,1110,1115,1116],
         note='Long vertical stem is clear. The lower cap is lighter and wider in y than the upper cap; both have distinct wings. The transverse bar flanks set center y.'),
    dict(x=1317, stem=list(range(278, 286)) + list(range(305, 320)),
         top=(268, 274), bottom=(320, 327), capcols=[1313,1314,1320,1321],
         note='Blue masks a short part of the upper stem and the right-hand transverse flank near the X. The outer transverse flanks and both caps are visible.'),
]
for n, s in enumerate(insets, 1):
    x = col_center(red, np.array(s['stem']), s['x']-3, s['x']+3)
    if n == 1:
        cols = np.array([945,946,947,954,955,956])
        y = (row_center(red, cols, 138, 141) + row_center(red, cols, 145, 149))/2
    elif n == 2:
        y = row_center(red, np.array([1105,1106,1107,1119,1120,1121]), 211,216)
    else:
        y = row_center(red, np.array([1301,1302,1303,1304,1330,1331,1332,1333]), 294,300)
    capcols = np.array(s['capcols'])
    top = round(row_center(red, capcols, *s['top']), 2)
    bottom = round(row_center(red, capcols, *s['bottom']), 2)
    settings.append(record(n,x,y,6.5,top,bottom,'resolved',s['note']))

# Each system of main-panel bars has two outer, vertical stops on its horizontal
# bar. Estimate x from their midpoint; estimate y from long horizontal segments
# beyond the marker, avoiding the blue curve where it intersects red.
# Vertical caps look like transverse stripes filling between the X arms near
# the top and bottom of the glyph. The arms and stripes blend. Use whole-row
# brackets around the bands instead of claiming an exact cap centerline.
mains = [
    (292, [(583,587),(623,627)], list(range(589,594))+list(range(617,622)),
     [283,289],[295,301], 'The X and both horizontal cap stripes merge. The dashed inset connector passes above the marker.'),
    (396, [(772,776),(831,835)], list(range(779,790))+list(range(817,823)),
     [386,392],[399,406], 'The diagonal blue overlay obscures the upper right-hand cap tip. The upper left and lower transverse stripes remain visible.'),
    (538, [(963,966),(1042,1046)], list(range(970,983))+list(range(1021,1037)),
     [528,534],[541,548], 'The blue overlay cuts through the X and right part of the lower stripe. Its left part and the upper stripe are visible.'),
    (729, [(1131,1135),(1229,1233)], list(range(1140,1161))+list(range(1202,1224)),
     [719,725],[732,739], 'The blue overlay splits the upper stripe and crosses the right tip of the lower stripe. Red wings remain on each side of the crossing.'),
]
for n,(seed,stops,flanks,top,bottom,note) in enumerate(mains,4):
    rows = np.arange(seed-6,seed+7)
    # The caps persist on rows above and below the horizontal bar. Excluding
    # the central five rows reduces horizontal-stem bias on their x centers.
    stoprows = rows[np.abs(rows-seed)>2]
    x = np.mean([col_center(red, stoprows, *s) for s in stops])
    y = row_center(red, np.array(flanks), seed-4,seed+4)
    settings.append(record(n,x,y,9.5,top,bottom,'bounded',note+' The brackets cover the dominant transverse stripes and their blurred edges.'))

result = dict(schema='LAW-0027-ordinate-reader-1', reader_id='R2-native-CMYK',
              source_sha256=digest, native_raster=[1428,1086],
              source_exposure='Read the common extraction format and only the designated native Figure 2 in the specified PDF. No forecast, companion extraction, numeric score, fitting, or external paper was consulted.',
              method='Native integer coordinates denote pixel centers, zero-based, y downward. Read native CMYK channels and calibrated axes with frame-line ink centroids. For each plotted setting, read either the inset (1-3) or main (4-7). Used ink-weighted scanline centers for well-separated features. Marker radii are conservative visual half-heights including stroke width rather than estimates of the plotting software size setting. In the main panel the transverse cap stripes and diagonal X arms coincide within the marker envelope. Their centers are bounded by whole native rows encompassing the visible stripe, including blur. The hundredths in computed centroids preserve the procedure and are not a claim of subpixel measurement accuracy. See measure.py for all strips and formulas.',
              axes=axes,settings=settings)
print(json.dumps(result, indent=2, allow_nan=False))
