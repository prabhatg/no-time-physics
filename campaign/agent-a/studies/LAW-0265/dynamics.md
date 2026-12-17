# The two-dimensional force and a competing source

[Plane protocol](plane.md) · [Integration](cone.py) · [Outcomes](cone.log) · [Portal protocol](portal.md) · [Coupled modes](bridge.py) · [Mode outputs](bridge.log) · [Transfer extension](transfer.md) · [Endpoint calculation](transfer.py) · [Endpoint results](transfer.log)

Use the [LAW-0261 solver conventions](../LAW-0261/single/README.md), [common action](../LAW-0262/README.md) and [LAW-0264 seven-flavor test](../LAW-0264/flavors.md). In GeV set M=2.435×10¹⁸, f²=.938272 M, G=1555848.307, H₀²=G⁴/(3M²), a=.002030978105, b=.01755384599 and S=3H₀²a. The letter a here is a field displacement. Write (X,Y)=a r(cos θ,sin θ), z=(ar/f)², q=bf²/(4M²), F=1−qz−(1−q)z². Work with canonical fields and flat FLRW. Adopt a settled Higgs and an effective equilibrium potential where specified. No pre-existing thermal bath. The seven new flavors are five at 45 TeV and two at 300 TeV. Their gauge match and condensate assumptions differ from the single-flavor reference. Y is already the axion direction near the positive vacuum. There is no separate axion field in these equations.

## What the complex plane changes

For determinant phase θ use the [minimum-energy branch](dashen/README.md). For |θ|≤π the benchmark has five equal light phases p and two equal heavy phases h, with

    5p+2h=θ,   sin h=.15 sin p,
    g=(225 cos p+600 cos h)/825,    g′=−45 sin p/825.

The positive multipliers and the small equal-phase trial cost keep every principal angle inside (−π/2,π/2) at the minimum. For example the trial p=π/5,h=0 costs 225(1−cos(π/5))<45. Strict convexity there gives the symmetric branch, with both signs tied at π. The discontinuity is taken in the direction reached by the integrated path. Resolving a wall or following metastable orientations requires additional fields.

For d equal to one (force restored by hand) or .00031292872 (natural estimate), compare two **constructed** potentials

    V=G⁴ F² − d S a W(r)(1−z)² g(θ) + χ z²(1−cos θ) + a S j r sin θ.
    χ=.0755⁴,     j=4J/(√6 M S),      J=±.042⁴.

W=r to r=2.5. Either keep W=r or use W′=exp[−(r/2.5−1)²] beyond the patch with continuous W. Both keep the cold angular susceptibility and remove the light-cone coefficient at f. The tiny trace term approximates the residual matter vacuum through first order, |Y|/M≤6.21×10⁻¹⁰. The interpolation and Higgs potential require radial rematching for an exact minimum. These extensions measure missing QCD input rather than resolving it. In particular the absolute vacuum as a function of radius matters, even if all angular derivatives agree.

Measure time by n=H₀t, u=r′, w=rθ′, h=H/H₀. The canonical equations and energy constraint are

    u′=−3hu+w²/r−∂ᵣV/(H₀²a²),      w′=−3hw−uw/r−∂θV/(rH₀²a²),
    h²=V/G⁴+(a/M)²(u²+w²)/6,      N′=h.

The expansion follows the positive root. With the same potential the total energy density loses 3H times the squared field speed per proper time. No energy is handed to a bath. After r=2.5 use ln r and u/r² to integrate the steep fall. DOP853 at relative tolerances 2×10⁻⁹ and 10⁻¹⁰ agrees within 2×10⁻⁶ under the stated mixed norm. Reflecting Y and J gives a symmetry control. The first attempted decaying W had a spurious radial barrier and the monotone solver stopped. The saturating integral used here keeps W′ positive. No inference of generic escape follows from that choice.

**A trajectory-independent duration test.** In the leading local constant-H equations, g≥5/7 at every angle by putting the entire determinant phase on the lightest entry. Centrifugal and radial hilltop terms point outward. At d=1 the scaled radial equation obeys r″+3r′≥3v with v=5/7−10⁻⁸, conservatively allowing the trace term and negligible matching terms. There can be at most one radial minimum. On a connected visit to 0<r≤2.5, after its minimum the increase over time t is at least v[t−(1−exp(−3t))/3]. Going backwards from it the bound is v[(exp(3t)−1)/3−t]. These apply also to a monotone segment with the minimum at an endpoint. At a crossing the radius has an upward kink. Hence the whole visit lasts **less than 4.834 e-folds**, below ln 350=5.858 required even to launch the parent pivot mode entirely in this patch. [Lean](Pinned.lean) checks sign and interval reductions, [Arb](rot.log) the endpoint bounds. This restricts a local explanation. Earlier evolution outside the patch, d≪1 and a new transverse source evade it.

| Initial angle | Inward speed | Minimum r | N from minimum, linear W | Saturating W | θ at f, linear W |
|---|---:|---:|---:|---:|---:|
| 0 | 1 | .899 | 32.374 | 81.148 | ≈0 |
| π/2 | 1 | .898 | 32.584 | 81.265 | 1.521 |
| π−.1 | 1 | .896 | 33.165 | 81.589 | 2.945 |
| π−.1 | 5 | .00645 | 32.984 | 81.757 | .0749 |
| π−.001 | 1 | .896 | 33.218 | 81.618 | 3.041 |
| π−.1, natural d | 1 | .686 | 199.109 | 199.240 | 3.041 |

Start at r=1 with zero tangential speed in these rows. In the 28 runs only one passes the count window 32.9404±.1. None passes both that and the velocity proxy within 2% of aH₀ at the turn. Velocity at a turn is a diagnostic, **not a power-spectrum calculation**. Without the initial momentum budget a trajectory may skirt the origin. Without the continuation it has no unique first-arrival angle. The [positive-pivot fit](pivot/README.md) is another independent evasion with a larger source and a changed b.

## The Higgs trace supplies a force perpendicular to X

Use the [signed Higgs portal](higgs/README.md) with matter metric A²g, A=exp(βY/M), β=1/√6. At the minimum of the broken Higgs potential write D=125²·246²/8, ζ=κ f²/(125²/2). Relative to the cold matter vacuum,

    V_H=A⁴D[1−(1+ζ(1−z))²],
    S_Y=−∂ᵧV_H|₀=4βDζ(2+ζ)/M,   m²_HX=4Dζ(1+ζ)/f².

Here ∂ᵧ differentiates dimensionful Y. Eliminate D using f²=M m_p. The force-curvature relation in this model is

    β m_p m²_HX (2+ζ) = S_Y (1+ζ).

This algebra is checked by Pinned.portalLock after clearing M. At S_Y=S, κ=4.3293×10⁻²⁰, m²_HX/H₀²=.00795328. Increase the bare b by .00265109 to retain the effective curvature. The Y curvature also contains a negligible conformal second derivative. The sign of κ selects the direction. This replaces a fitted QCD force with a fitted portal and leaves the QCD force small. The cold gauge spectrum and E/N remain unchanged. This is an additional physical premise.

Use the two W choices above, replace the residual J term by the Higgs difference with J=0, and launch Y/a=−14 with X/a=.01,.1 or 1 at local slow-roll speed. Take Y=0 as pivot. Use effective b and constant Y force in the tiny-field regime (z<10⁻²¹ and |Y|/M<2×10⁻²⁰). On the fall restore the exact portal and bare b. The quadratic correction from ζ² to the radial quartic is negligible. The chiral cone at these early radii is an extrapolation, so include d=0, d natural, and both continuations. No symmetry enforces that envelope. The term supplying S_Y also permits independent counterterms.

### Independent fluctuation test

Solve both Cartesian mode columns on this background. With ξ=k/(scale factor × H₀), field displacement vector in units a, and L the Jacobian of −∇V/(3H₀²a) with respect to that vector,

    ξ² D″−2ξ D′+(ξ² I−3L)D=0,   D(K)=(1−iK)I,   D′(K)=KI.

These are the [parent](../LAW-0261/single/README.md) fixed-background light-field equations. Neglect metric corrections suppressed by the tiny kinetic fraction near the pivot and assume independent vacuum polarizations. The cone part of L in the radial and tangential basis has entries W″g, (W′−W/r)g′/r and (W′g+Wg″/r)/r, times d. Use K=130 and 350 checks, log-k step .05. Ten e-folds after exit the orthogonal power in the same velocity normalization is about .95 of the adiabatic component. Conflating the adiabatic projection with the final signal would therefore be unsafe.

For the [endpoint test](transfer.py) advance both field and velocity perturbations to one flat slice at N=10. Drop the remaining gradient O(exp(−20)). Differentiate the integrated residual e-folds and first-arrival angle at r=f/a with respect to all four initial coordinates. Centered steps .0001 and .000025 agree within 2×10⁻⁵ in the logged quantities. A time shift changes remaining e-folds by −1 per unit and the arrival angle by zero. Sum independent mode powers with factor (H₀/2πa)² and take the central log derivative. Results for d natural, linear continuation:

| Initial X/a | N after pivot | 10⁹ P_δN | Tilt | θ at f | Angular rms per log k | Correlation |
|---:|---:|---:|---:|---:|---:|---:|
| .01 | 32.9350 | 2.10195 | .96530 | 1.57012 | 2.160×10⁻⁶ | .00060 |
| .1 | 32.9344 | 2.10196 | .96520 | 1.56412 | 2.156×10⁻⁶ | .00583 |
| 1 | 32.8759 | 2.10707 | .96456 | 1.50407 | 2.161×10⁻⁶ | .05838 |

All six natural-source cases pass the three local targets. The null chiral term also passes. The −.5% force stress misses the 1% amplitude window at the ten-e-fold projection. The +.5% stress passes narrowly. There is no fitted likelihood. The first-radius surface need not be a later uniform-density surface. Inflationary entropy perturbations, fragmentation and the thermal history can change both the final curvature and the cold angle.

## Why this fit may fail

A matter-vacuum difference of −2992.89 GeV⁴ supplies the fitted force. Fixing the constant J today does not fix the difference. An allowed function of |Φ|² in the matter frame can reproduce it. A single Dirac triplet scale 3m⁴/(16π²) at 300 TeV is 1.54×10²⁰ GeV⁴. Keeping an unmatched contribution of that scale inside .5% of the target would need a residual fraction below 10⁻¹⁹. This is a dimensional matching stress, not a regulator-independent observable. Even a successful first-arrival calculation cannot distinguish the portal from an adjusted vacuum function. The more specific test is the joint prediction of Higgs mass variation and both derivatives with the same renormalized action.
