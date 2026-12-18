# Can mode records reveal how many layers elapsed?

**Independent measurement review.** Four mode readings in a cubic leapfrog field resolve 128 elapsed layers and 16 sites per edge without directly counting either. The crucial information is a small failure of the continuum frequency relation. An absolute unit remains free.

[Protocol](design.md) · [Arb and Z3](read.py) · [Results](read.log) · [Lean](Recorder.lean) · [Axioms](Recorder.log)

## Observer and competing calibrations

Use the parent lattice in the free, neutral, positive-frequency sector. The ideal observer retains unwrapped turns between two local gate marks in separately tagged quadratures of four standing modes. These are the homogeneous mode, first axial, planar diagonal (1,1,0), and second axial. A pair of real oscillators in quadrature permits directed counting without a charged phase reference. Supply phase preparation and tracking through every winding, including an unambiguous frequency branch below half a turn per layer. No external duration or layer count is provided. The simulator chooses endpoints separated by K layers. This tests inference after the stop mark, without explaining its generation.

Global mode preparation, labels, absence of mixing, tracking electronics, periodic cubic topology and equal spacings on all axes are supplied. Copies of the same experiment or distinct probe channels must preserve the gate. Every prepared, resolved line is assumed available. Missed cycles, a missing tag, loss, gate jitter above tolerance or unresolved quadratures invalidate this ideal test. It has no assigned probability of success on physical detectors. Fix the long wavelength speed to one. Vary mb and b/a across rivals because the reader has no direct calibration of either. The parent values specify the hidden target, so these are more general calibrations than a reader already promised ma and b/a.

| Hidden K, n | mb | b/a | mT | mL | Diagonal gap in turns | Second harmonic gap |
|---|---:|---:|---:|---:|---:|---:|
| 128, 16 | .25 | .5 | 32 | 8 | 0 | 0 |
| 160, 16 | .200189 | .400991 | 32.030198 | 7.987760 | −.002484 | −.011233 |
| 128, 8 | .25 | .254898 | 32 | 7.846282 | 0 | −.385038 |

All three match the homogeneous and first axial turns 5.106315222 and 6.487538480. The target diagonal and second axial turns are 7.629300114 and 9.395142228. Equality in the first two lines follows by solving the two equations below. The entire free band obeys (mb)²/4+3(b/a)²<1 for every row.

## Layer test

For a trial K apply sin²(πC/K) to each observed turn count C, giving H,A,D,W respectively. Set p=sin²(π/n), G=(b/a)². The dispersion implies

    H=(mb)²/4, A=H+Gp, D=H+2Gp, W=H+4Gp(1−p).

Hence the diagonal condition H+D=2A is independent of the spacings and box. To prove uniqueness let x=π/K, and denote the three ordered turns by h<c<d. The ratio

    (D−A)/(A−H) = ∫[c,d] sin(2xt) dt / ∫[h,c] sin(2xt) dt

is strictly decreasing with x on 0<2xd<π. Its logarithmic derivative is the difference of weighted averages of 2t cot(2xt). That function decreases in t because sin(y)cos(y)<y on (0,π). The upper interval therefore has smaller average. The ratio increases strictly with K, and equals one only at the required layer count. This argument is analytic.

Allow ±.00001 turns per line without distributional assumptions. Any other ideal prediction consistent with the same recorded values lies within twice that tolerance of the target. Over these doubled errors Arb bounds H+D−2A below −.0000003 at K=127 and above +.0000003 at 129. Thus every admissible integer K equals 128. The conclusion can fail near the continuum limit if the frequency curvature is too small to resolve.

## Independent ruler test

With K fixed the pair H,A recovers Gp. The diagonal supplies no additional spatial information. The second axial mode fixes p=1−(W−H)/[4(A−H)]. Inverting on n≥5 gives n=π/arcsin√p. Arb bounds |n−16|<.008, hence n=16. Finally mT=2K√H and mL=2n√(H/G), giving **|mT−32|<.00013 and |mL−8|<.00015**. Lean proves the polynomial identities, inversion of the spacing combination, ratio sign and rescaling rule. Z3 supplies two exclusions and two controls including the loss of identifiability with no harmonic response.

Changing (a,b,m) to (ra,rb,m/r) at positive r preserves all these readings and rescales both dimensional intervals. If a material wave speed v is also unknown the measured ratio becomes vb/a, leaving L/v in place of L. A separate known-speed channel can distinguish that extra rival. The record counts recover a lattice interval conditional on the dynamics and assumptions. A fundamental metric supporting the same records remains possible.

Run bash replay.sh with the parent environment. The partial option --skip-lean omits recompilation.
