# Charged cancellation and radiation are different tests

The common nonnegative soft mass for the lighter charged spectrum must stay below **153.11 keV** at the .5% vacuum budget in the cold subtraction convention. The corresponding shift of the physical 100 TeV mass is only **.000117 eV**. Its pair-production threshold is far above the radial pole. The 1.1 TeV scalar partners can receive energy by perturbative decay and have narrow resonance bands. Neither calculation establishes efficient conversion into visible radiation.

[Agent B #571](https://github.com/prabhatg/no-time-physics/pull/571) · [Design](design.md) · [Band challenge](edge.md) · [Arb calculation](window.py) · [Enclosures](window.log) · [Numerical bands](hill.py) · [Results](hill.log). Run `bash replay.sh`. Units are GeV except where marked.

## The factor of two and the number of copies

For each Dirac multiplet of gauge dimension d at mass m add two complex scalars, each with squared mass m²z+Δ and z=r²/f². Thus the common positive shift is Δ, the soft mass is √Δ and the physical gap is Δ/(√(m²+Δ)+m). Put B=16π² and E=2992.8911105 GeV⁴.

1. B's fourth-moment contrast from z=0 to 1 is d[(m²+Δ)²−m⁴−Δ²]/B=2dm²Δ/B. With the rounded E=2993 and d=6 for each tested group, √Δ≤1.98460 MeV at 100 TeV or 6.61533 MeV at 30 TeV. The actual mass gaps are .01969 or .72938 eV.
2. The spectrum is D,U,U,Q,Q,L with d totals **9,12,2** at 100,30,1.10 TeV. Those multiplicities give C=5.76087×10¹⁸ GeV⁴. With just d=6 at each colored mass B obtains 3.83032×10¹⁸. At full budget E/C≈5.20×10⁻¹⁶. This compares scales. The cost of a required subtraction depends on its definition.
3. Subtract the static loop value and first two z derivatives at z=1. The [cold remainder](../../LAW-0266/bosons/README.md) at zero is d m⁴[t−t² ln(1+1/t)]/B for t=Δ/m². It is positive, monotone and begins at **dm²Δ/B**, half the raw fourth-moment contrast. It follows by expanding the difference of (z+t)² ln(z+t) and z² ln z at one. The remainder shape is a matching assumption. Exact cancellation needs Δ=0 in this positive class.

The table gives **cold remainder** ceilings for single representations or for all charged partners sharing the same Δ. The common rows list gaps in order 100,30,1.10 TeV. Single rows spend the whole indicated budget on one Dirac multiplet and its two scalar partners. They cannot all saturate simultaneously.

| Group | Fraction of E | Δ in GeV² | √Δ in MeV | Actual mass gap in eV |
|---|---:|---:|---:|---:|
| One D or U | 1 | 1.5754×10⁻⁵ | 3.9691 | .07877 |
| One Q | 1 | 8.7522×10⁻⁵ | 9.3553 | 1.4587 |
| L | 1 | .19530 | 441.925 | 88772 |
| All | 1 | 4.6886×10⁻⁶ | 2.1653 | .02344, .07814, 2.1312 |
| One D or U | .005 | 7.8770×10⁻⁸ | .28066 | .00039385 |
| One Q | .005 | 4.3761×10⁻⁷ | .66152 | .0072935 |
| L | .005 | .00097648 | 31.249 | 443.86 |
| All | .005 | 2.3443×10⁻⁸ | .15311 | .00011721, .00039071, .010656 |

The Arb log includes both conventions and the previous 45/300/45 TeV case, whose common cold .005 ceiling is √Δ=64.3664 keV. For the lighter point the common full-budget ceiling produces a curvature magnitude ≈.5573 H₀². The exact origin magnitude is Σ4dm²Δ ln(1+m²/Δ)/(B f²). The separate .052662 H₀² screen thus requires √Δ≤.643685 MeV. At .005 the lighter curvature is only .003208 H₀². These are one-loop sensitivities assuming no other compensation.

Degeneracy removes the charged contribution to the cold mixed slope in the original polynomial matching. Absent new terms the reference range returns to about 52.32 μm. It does not fix the finite cosmological constant or vacuum offsets. The [gauge calculation](../gauge/README.md) tests the running with these extra fields. At the original lighter masses full pairing removes the two-loop crossing below M, invalidating the inherited proton-lifetime inference. Pair thresholds at 60 and 200 TeV mean only the former is kinematically open at a 100 TeV collider, subject to parton luminosity and decay signatures. There is no guaranteed detection.

## Can the vacuum-safe window sustain resonance?

Use V=G⁴[1−(r/f)⁴]² with G=1555848.307, f²=.938272 M, M=2.435×10¹⁸ and mσ=9059.32 GeV. For energy e G⁴ the exact turning points are r±=f(1±√e)^(1/4). Use Φ₀=(r+−r−)/2 for B's q=g²Φ₀²/(4mσ²). The log also lists both one-sided excursions from the minimum. In this asymmetric orbit Φ₀/f=.203695 at e=.5 and .461190 at e=.99.

One extra unpaired real scalar with potential g²r²χ²/2 gives (gf)⁴z² ln z/(4B) plus a quadratic. After cold Taylor subtraction the origin error has magnitude (gf)⁴/(8B). The full E budget allows g≤2.918×10⁻⁸, or 7.758×10⁻⁹ at .005. Even taking Φ₀=f gives q below 5.924×10⁻⁶ at full budget. Requiring q>1 instead gives g>5.885×10⁻⁵ or 2.600×10⁻⁵ approximately for the two physical orbits. The intervals are disjoint. This comparison assumes no cancellations. The curvature constraint can only narrow the window.

For the paired scalars take g=m/f at Δ=0. The linearized mode equation is χ̈+[k²+m²(r/f)²]χ=0. Set p=1+√e cos a so r/f=p^(1/4) and mσ dt=p^(−3/4) da up to rounding mσ. Propagate both fundamental solutions through a=0 to π. If the half-period transfer has rows (A,B₁) and (C,D), time reversal gives the full trace 2+4B₁C=−2+4AD. A real growth exponent requires B₁C>0 or AD<0. Use asinh of the square root of the relevant product magnitude divided by the half-period to avoid cancellation at a band edge.

| Mass in TeV | q for .5 | q for .99 | Sampled growth μ/mσ for .5 | Sampled growth μ/mσ for .99 |
|---|---:|---:|---:|---:|
| 100 | 1.264 | 6.479 | Unresolved | Unresolved |
| 30 | .11375 | .58311 | 6.86×10⁻⁹ | 2.07×10⁻⁸ |
| 1.10 | .000153 | .000784 | .003358 | .011995 |

At e=.99 the Q band near k/mσ=.5711774 has width only 1.074×10⁻⁷ in that coordinate. The initial .01 grid missed it. The L band near .104 spans .08907–.11812. Zeros of the half-period entries are bisected at two solver tolerances. The error column compares the two root pairs plus a bisection margin. This is numerical convergence, not an interval proof. Candidate edges for 100 TeV at e=.99 coincide within the numerical uncertainty. No exclusion of thinner bands follows. Even rounding mσ from 9059.32065 GeV can shift a Q band by more than its width. Its location is a prediction only for the specified rounded inputs. The grid covers only 0≤k/mσ≤1.5. The nonzero mean invalidates a direct identification of q>1 with a broad instability. Growth over many unperturbed periods neglects redshift through the band, rescattering, decays, self-resonance of the radial background and depletion.

## Perturbative vacuum widths

At r=f+σ a real component has a trilinear vertex 2m²/f. For each open real component the identical-particle width is m⁴√(1−4m²/mσ²)/(8π f²mσ) in the degenerate limit. Only the eight real components of L are open. They give Γ_b=2.18423×10⁻¹¹ GeV, .0067474 times Γ₀=mσ³/(32π f²), or 3.806×10⁻⁵ H₀. The two Dirac components give Γ_f=.107668 Γ₀. Together with Γ₀ to angles the total is .0062854 H₀. These numbers test a small harmonic oscillation in vacuum. Even this total includes invisible angular energy. Hot blocking or Bose enhancement needs a new state calculation. Duration uses supplied proper time and masses, wavelengths use the background Fourier scale, and a metric with identical records remains possible.
