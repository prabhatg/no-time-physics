# Is a second confining sector required?

[Protocol](squeeze-plan.md) · [Printed fit entries and interpolation](squeeze.py) · [Arb log](squeeze.log) · [Spin cross-check](README.md)

**No.** At the proposed f₀=1.51152×10⁹ GeV, a single ordinary QCD contribution gives λ=52.325 μm. The local tabulation gives an absolute strength limit .3665 and a positive limit .4302. Both exceed 1/3. A second equal susceptibility moves the pole to 37.00 μm. It is permitted by these tests, with added costs elsewhere.

## Where the extrapolation fails

[Agent B #557](https://github.com/prabhatg/no-time-physics/pull/557) explicitly flagged a rough extrapolation. Starting from absolute limits 1.18 and .923 at 37 and 39.47 μm gives 49.71 μm using log strength versus range or 51.60 μm using log strength versus log range. Both extend the short-range slope past several measured knots. Instead use [Eöt-Wash](https://www.npl.washington.edu/eotwash/inverse-square-law), [Lee et al.](https://arxiv.org/abs/2002.11761) and [Lee's thesis §11.4, Table 11.4](https://hdl.handle.net/1773/45542), cross-checked against a [text rendering of the table](https://www.scribd.com/document/990433504/Lee-Washington-0250E-21241). The positive limit uses their Δχ²=6.17 contour. The absolute limit encloses 95% of their fitted normal distribution within symmetric endpoints about zero. These are different summaries of the same torsion measurements.

| Range μm | Absolute | Positive |
|---:|---:|---:|
| 35 | 1.45 | 1.77 |
| 40 | .877 | 1.06 |
| 45 | .585 | .699 |
| 50 | .419 | .494 |
| 56 | .300 | .350 |
| 63 | .218 | .251 |

Use log-log interpolation between adjacent rows. Absolute and attractive limits reach 1/3 at **54.034 and 56.976 μm** respectively. Linear chords give 54.319 and 57.178. Changing every ordinate by ±.0005 gives [54.006,54.062] and [56.945,57.007] with outward rounding. This is a design stress with trailing zeros assumed. The text renders .350 as .35. Even allowing .345 there, the attractive contour admits the fixed single pole under arbitrary monotone interpolation, since λ<56 μm across our input box. Monotonicity alone on the absolute column leaves that verdict undetermined. The exact likelihood between rows remains unavailable.

## Bounds with f released

Assume an unscreened single exchanged scalar with fixed strength 1/3. Write f₉=f/(10⁹ GeV), u=χ^(1/4) in MeV and K=√n u²/1000 for n=1,2 equal contributions. Import u=75.5±.5 from [QCD matching](https://arxiv.org/abs/1511.02867). The meV mass is K/f₉ and range in μm is h f₉/K, h=197.32698. For the [finite-density supernova KSVZ calculation](https://doi.org/10.1007/JHEP02(2025)138) use separate lower-scale tests S=.8,1,1.5. They are theory scenarios around one calculation. Retain its visible current, cooling assumptions, escape, negligible mass suppression, and no new stellar backgrounds or channels. For each contour crossing L the interval is

    S ≤ f₉ ≤ K L/h,     h/L ≤ m_meV ≤ K/S.

The two coordinates are tied. This is a scan in the low-energy parameters. Changing f can require refitting the inflaton sector. At central u and strict S=1.5 the arithmetic gives

| Contour | n | f₉ window | m in meV | f₉ upper edge as u varies |
|---|---:|---:|---:|---:|
| Absolute | 1 | 1.5–1.56090 | 3.65191–3.80017 | [1.5402,1.5817] |
| Absolute | 2 | 1.5–2.20744 | 3.65191–5.37425 | [2.1782,2.2368] |
| Positive | 1 | 1.5–1.64589 | 3.46332–3.80017 | [1.6241,1.6678] |
| Positive | 2 | 1.5–2.32765 | 3.46332–5.37425 | [2.2969,2.3586] |

Arb at 128 and 192 bits encloses the printed-input functions. Endpoints suffice because K increases with u and limits fall with λ. Inner numbers are rounded for display. The logarithmic model, held coupling, plasma transfer and supernova assumptions have no interval guarantee.

## What would close each window?

A uniform reduction factor greater than 3 times the strength limit at the shortest allowed range hS/K closes the window with torsion alone. Alternatively the cooling lower bound must rise by more than KL/(hS), whose square is the required emissivity enhancement at fixed f under inverse-square scaling. The following are thresholds at central u.

| S | n | Shortest μm | Torsion absolute / positive | Cooling f absolute / positive |
|---:|---:|---:|---:|---:|
| 1.5 | 1 | 51.93 | 1.1245 / 1.3211 | 1.0406 / 1.0973 |
| 1.5 | 2 | 36.72 | 3.6322 / 4.4180 | 1.4716 / 1.5518 |
| 1 | 1 | 34.62 | 4.547 / 5.556 | 1.561 / 1.646 |
| 1 | 2 | 24.48 | 21.415 / 26.461 | 2.208 / 2.328 |

At S=1.5 covering the full u box for both n needs more than 3.8173 / 4.6478 in torsion strength, including ranges down to 36.24 μm, or more than 1.4912 / 1.5724 in cooling f. A scan confined to 37–52 μm misses part of this test. At S=.8 even the central duplicate needs coverage to 19.58 μm. At *fixed* f₀ the central absolute gaps are only 1.099 and 3.529. Improved nuclear calculations may weaken or strengthen a cooling limit.

## Likelihood scope

For each tested (f,V), condition on n and χ. Interpolate the positive reported mean α*, standard error σ and minimum χ² at the predicted λ. Use log-log chords for mean and error and linear χ² in log range. As a local quadratic approximation let

    −2 ln L_tor = χ²_min(λ) + [(1/3−α*)/σ]² + constant.

At f₀ the ratios relative to zero strength at the same range are .772 and 2.34 for n=1,2. The reconstructed zero-strength χ² varies with range, e.g. 274.90 and 274.86 where the null model should coincide. These are approximate profiles from empirical summaries. Do not use them to replace the printed contours, multiply rows, assign model odds or claim discovery. A raw torque refit is needed. For supernovae the available summary gives a conditional acceptance indicator 1[f₉≥S] only. A neutrino event likelihood needs a time-dependent source, detector response and nuisance priors. Neither comparison constrains V directly here. Keep the radiation likelihood separate.

The force range requires calibrated distance. The burst duration requires a clock. No inference here establishes either from event order alone.
