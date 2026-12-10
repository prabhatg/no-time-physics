# Chromatic figure reading

The extraction was performed from Figure 2 after the reader received clearance. Only the native figure and the measurement-format instructions were used. The reader did not see forecasts, another extraction, publication text, or a table of raw measurements. The fitted blue curve is present in the figure and sometimes covers red ink. No fitted-curve location is used as a measurement.

Run the command below from the workspace root. The script checks the SHA-256 of the source PDF before accessing page index 1. MuPDF converts the native 1428 by 1086 embedded DeviceCMYK JPEG into RGB at its original pixel dimensions. Native pixel centers have integer coordinates and row numbers increase downward.

```sh
python reader-one/measure.py successor-work/source.pdf > /tmp/reader-one-reproduction.json
cmp reader-one/reader.json /tmp/reader-one-reproduction.json
```

The Python script contains the complete hand-selected search neighborhoods. The two axis anchors in each panel are the topmost and bottommost labeled y positions. Their row coordinates use median grayscale darkness in a strip of the horizontal frame, clear of ticks, with a darkness-weighted centroid. The multiplier on the main ordinate is shared with the inset.

Positive red excess over both green and blue separates the measurement ink. The inset x coordinate uses the vertical shaft beyond the X. In the main panel, the x coordinate uses the midpoint of the two outboard vertical strokes at the ends of the horizontal error bar. Centers use red ink outside the X on the horizontal arms. For the first inset point, the horizontal arms cannot be separated from the marker. Its center is the midpoint of the independently measured cap rows, checked against the visible X crossing.

The inset markers have about six pixels of vertical radius, measured from the central crossing to the outer ends of the diagonal arms, with the second marker giving a clear example. In the main panel, about nine pixels bound the visible outer limbs including the end-stroke thickness. This is a conservative footprint estimate since the short vertical caps overlap those limbs. The main vertical error caps appear as two broad horizontal bands, one on either side of the center. Parts of the bands are continuous across the X where a pair of diagonal arms alone would leave a gap. Their center rows cannot be uniquely separated from the X and blue overlays. Each reported interval takes the union of three red-profile centroid estimates, adds two pixels of uncertainty in each direction, and rounds outward to the next whole pixel. None of those four bands is classified as an individually resolved cap.

A plotted half-bar uses half the vertical distance between the two endcaps. For endpoint intervals, the lower half-bar uses the narrowest allowed separation and the upper uses the widest. A one-pixel shift up or down in the center is mapped into fractional frequency using the absolute scale in each row. A further independent allowance of one pixel at each cap widens the possible half-bar by up to one pixel in either direction. To include tick-placement sensitivity, perturb each of the two tick-row coordinates by plus or minus one pixel independently and repeat the affine calibration. Numerical decimals retain the digitizing calculation and do not indicate publication precision.
