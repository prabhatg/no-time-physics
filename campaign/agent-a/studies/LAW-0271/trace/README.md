# Gravity measures a sign that shell counts miss

**The instantaneous total trace goes negative even after spatial averaging. Every tested 40- and 160-unit sliding integral remains positive.** This addresses [review #581](https://github.com/prabhatg/no-time-physics/pull/581). Neither result proves positivity after the measured history.

[Design](design.md) · [Records](sample.log) · [Count comparison](extension.md) · [Sign rivals](exact.log) · [Lattice check](witness.log)

## Direct record test

Use the [LAW-0270 field](../../LAW-0270/waves/fields.cpp), E=K+D+V and X=(ρ−3p)/ρ=(−2K+2D+4V)/E, all terms spatially averaged first. Include every quarter mass time from mt=480 through each run's end. Join the fine restart at 2400 once. The minima below are lower bounds rounded down for the worst sliding trapezoid, integrating numerator and denominator separately.

| Run | Instantaneous X<0 | Records | Minimum 40 | Minimum 160 | Largest primary J² |
|---|---:|---:|---:|---:|---:|
| base | 2835 | 17281 | .09479 | .12032 | .08665 |
| fine | 3524 | 17281 | .09116 | .12096 | .08678 |
| other | 1019 | 7681 | .12087 | .14431 | .09218 |
| box | 656 | 7681 | .12514 | .13493 | .07770 |
| larger | 108 | 4481 | .14152 | .15881 | .08221 |

At mt=4149.75 the fine trace is near −.176. The maximum absolute recorded mean O(2) charge density in field units is below 4.4×10⁻¹⁶. On each trajectory, even the smallest tested window mean exceeds the largest primary J² over the recorded snapshots. This persists at .5 cadence. The stronger comparison against all four J conventions fails on fine for the zero-inclusive quadratic projection, whose maximum squared is .09870. These extrema need not be contemporaneous. This diagnostic cannot promote a window test to the differential inequality of LAW-0270. The field solver is numerical, coarse grids develop ultraviolet contamination and no continuous interpolation is certified.

[Extraction](extract.py) records integers floor(2000 EX), checking .49995≤E≤.50005 using the printed decimals. Negative integers detect exactly the negative samples. [Scoring](sample.py) applies trapezoid endpoint weights and exact rational bounds using the integer bins and E envelope. The archived signed integers use little-endian int16, zlib and Base85 with a row count and encoded length. The replay checks these inputs directly. For optional regeneration, run python extract.py with the absolute path of the LAW-0270 replay scratch tmp/cascade270 before cleanup. Run python maxima.py with the path to that replay's waves directory to regenerate [the four maxima](maxima.dat). Both sets were compared to the parent replay here.

## Exact rivals with matching energy spectra

The two configurations below match **each other's** complete radial and angular shell energies. They match the final fine record's primary J=.2210400886 and fractional interaction remainder −.00210184722. They do not match its entire spectrum.

Use a 48³ torus, spacing h=2/3 and E=.5. Let r be constant in space, V=(1−r⁴)², and choose 2[V−16(r−1)²] equal to that remainder on .965<r<.98. Put C(i)=cos(2π·9i/48), ω²=1+9 sin²(3π/16), R=EJω and B=E−V−R. Both states have radial velocity √(R/8) C(i). For the second axis j choose

* **A.** Constant phase and transverse velocity √(B/8) C(j).
* **B.** Zero transverse velocity and phase jumps 2 asin[h√(B/8) C(j)/(2r)] on successive j links.

Half-period opposition cancels the jumps and gives zero winding. The signed angular link 2r sin(Δθ/2)/h in B equals the transverse velocity in A. Squared amplitudes average to half their peaks and the kinetic and gradient prefactors are 16. Thus all radial and angular shell intensities coincide using the parent decomposition. The radial potential sits in k=0, omitted from J. Charge vanishes and total momentum cancels by summing over i. Rotating and translating the pair gives spatially symmetric ensembles if desired.

The normalized traces are −1.85828 and +.32871. [Z3 and Arb](exact.py) check existence of the calibrated algebraic solution, frequency bracket and opposite signs throughout the enclosing box, plus zero-count and sign controls. Direct simultaneous polynomial queries timed out in development. The split checks use an existence query and universal box bounds. Arb additionally brackets a root by opposite signs and continuity. [The numerical construction](witness.py) checks the full spectra to 10⁻¹². This is an instantaneous sign rival, not evidence for a sustained negative trace.

## What can be conserved?

No positive universal lower bound on the **nonzero-mode** J∞ follows from initial E=.5, zero momentum, charge and winding alone. Choose the homogeneous real positive outer turn r=(1+√.5)^(1/4) at rest. Homogeneity and the real axis are invariant under the field equation including Hubble friction. The energy remains below the r=0 barrier. All radial power stays at zero momentum. Thus J is exactly zero indefinitely under this counting convention even when radial oscillations carry the energy. This gives no lower bound for the inhomogeneous run, nor does it settle an all-mode plateau. A ratio inferred from these moments cannot supply an absolute clock or ruler. The metric, mass and spacing are inputs.

Run bash replay.sh with the study dependencies.
