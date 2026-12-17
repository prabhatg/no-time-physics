# Two-speed pulse timing distinguishes convex shapes only under a transfer assumption

[Plan](plan.md) · [Geometry](bands.py) · [Intervals](bands.log) · [Synthetic arrivals](packets.log) · [Lean](Flight.lean) · [Solver](check.py) · [Exploratory extension](extra.md)

The [previous magnetic twins](../../LAW-0255/records/README.md) used increasingly sharp bends. Here two uniformly convex guides with minimum bend radius above 476 nm can agree on all tested charged-probe records and on independent pulse arrivals, even with perfect timestamps. The hidden freedom is a **common local response to curvature**. Reversal and arbitrary lap counts do not eliminate it.

## Two instruments, two questions

Use length unit 2πR₀ with R₀=1 μm, speed unit 100 km/s and duration unit T₀≈62.83 ps. In coordinates measured in R₀ put X=R²=1+ε cos(kθ) with ε=.03. All guides have normalized area one and polar moment 1+ε²/2. A charge traversing once at unit speed waits 1.12−L at the terminal, with L the normalized perimeter. This gives the same exposure D=1.12 and the same ideal visibility C exp(−λD) on every guide. Uniform and radial signed holonomies and the previous monitor agree. The inherited synthetic circulating interval [1.09983,1.14014] contains this D. Equalities are between guide rivals. This protocol assumes matched nonmagnetic phases, stationary wait and loss rates.

Independently, send a distinguishable pulse around the guide. A single terminal records the elapsed interval to the labeled nth return. One packet per trial, empty-guide reset, no overlapping returns, externally set extraction lap, calibrated counter and separate launches. Let s be carrier slowness and w a per-pass delay independent of s. For fixed direction h write

    T(s,n,h) = b(s,h) + n [s L + w(h)].
    R(h) = {ΔₙT(2.25,h) − ΔₙT(1.25,h)}/128,    ΔₙT=T(129)−T(1).

This model follows from nondispersive one-way transport along arc length plus fixed contact delays. It gives R=L even with distinct command offsets and direction-dependent waits. A dwell dependent on the speed setting is a direct confounder. The two nominal speeds are 80 and 44.44 km/s. Assume the path-averaged difference of slownesses transfers from the reference within .0002 in each direction. Four interval errors ≤.005 contribute at most .02/128. At L≤1.005 the total error is ≤.00035725, or 2.25 nm rounded up. This requires interval error ≤.3142 ps including accumulated drift over roughly 19 ns and differential transfer to .02%. No hardware validation.

[Packets](packets.py) use b=.061+.018j for settings j=0,1 and w=.09+.003h. Quantize each measured duration once at the terminal to .01 T₀. Columns are pair, response flag, k, direction, final lap, four integer intervals in setting-major then lap order, R and inferred endpoints under transfer. Endpoints printed to eight decimals are illustrative. Both pairs separate in both directions with flat slowness and 129 laps. Using two laps instead leaves overlapping bounds in all four comparisons. In the bend-dependent case both pairs give identical records in each direction for both lap windows. All 32 synthetic preparations yield complete four-interval records, no revocations or missing trials. The conditional probabilities here are deterministic over any allowed error for disjointness in the long flat protocol, and identity of the full arrival laws under the tuned rival given identical readout noise. Overlap alone does not imply indistinguishability. No empirical likelihood. Unlabeled returns, losses, dispersive reshaping, magnetic steering, backreaction or settings that alter the guide fall outside this prediction.

## Matched flight rival

In dimensionless curvature units κ=R₀/r_bend and with angular average brackets, set

    V=√(X+X′²/(4X)),      κ=(X+3X′²/(4X)−X″/2)/V³,
    L=〈V〉,                Q=〈V κ²(κ−1)²〉.

| k | L numerical | Q numerical | Conservative κ range |
|---|---:|---:|---:|
| 4 | 1.000844 | .025419 | .764–1.215 |
| 8 | 1.003536 | .680133 | .010–1.904 |
| 5 | 1.001349 | .067568 | .622–1.345 |
| 7 | 1.002695 | .331396 | .245–1.689 |

Arb at 128 and 192 bits sums outward interval ranges over 4096 equal cells of kθ modulo 2π. Independent periodic sampling checks the integrals. Positive radial function and positive curvature give simple strictly convex curves. The perimeter differences are about 16.91 nm and 8.46 nm. For each rival pair i,j consider one material law shared by its two guides

    s_local = s [1−aκ²(κ−1)²],       a=(Lⱼ−Lᵢ)/(Qⱼ−Qᵢ).

This positive slowness can be realized as a local delay per unit arc in an ideal transport equation. Straight and unit-radius calibrations are unchanged, even with an exact reference clock. The effective length L−aQ is identical for both paths at **every** commanded s and lap. A common local law with a≈.00411 for 4,8 or .00510 for 5,7 suffices. Respective slowness changes are bounded by 2.23% and 2.77% on the curvature range. These are two alternative material hypotheses with one parameter each. They violate the .02% transfer assumption on at least one member of each pair. A reference ring κ=1.5 would shift slowness by at least .225%, detecting both at .02% sensitivity.

## Additional observable and surviving rival

Apply independent fourth angular harmonic magnetic profiles Re and Im of (x+iy)⁴. They are harmonic on the plane, with local source-free field extension from scalar potential proportional to z times the profile. For the parent signed and monitored phase use .6 rad per normalized area moment, absorbing e/ℏ and field calibration as inputs. The complex flux integral divided by π is 〈X³ exp(4iθ)〉/3. Its norm for k=4 is ε/2+ε³/8, and for k=8,5,7 it vanishes. A uniform angular blur of half-width π/16 multiplies the moment by sinc(π/4), leaving .00810467 rad in the 4 case. Assume linear averaging of the field itself, signed phase recovery and ≤.001 rad total error per real component, including active residuals. Even unknown rotation leaves the norm above .004 for k=4 and below .004 for k=8. The second pair 5,7 matches every polynomial profile through degree four by the [finite Fourier argument](../../LAW-0255/records/README.md). It also matches the independent flight under its own shared material law. Either pair survives the area and polar moment controls.

## Why more calibration rings need not prove uniqueness

Exploratory after the primary test. For any fixed finite degree d choose j>i>max(d,1). Replace κ²(κ−1)² by a smooth bounded function equal to (κ−1)² near one, vanishing at all finitely many calibration curvatures. This can be done with a smooth cutoff supported inside the gap to the nearest distinct calibration value. For small enough ε the whole guide lies in that neighborhood. Uniform Taylor expansion for fixed k gives

    Lₖ = 1+(k²−1)ε²/16+O(ε³),
    κ = 1+(k²−1)ε cos(kθ)/2+O(ε²),
    Qₖ = (k²−1)² ε²/8+O(ε³).

Thus the exact tuning tends to 1/[2(j²+i²−2)] and remains finite. A sufficiently narrow support keeps slowness positive with arbitrarily small deviation. Both shapes meet any strict curvature cap above one for small ε. Their perimeter difference remains positive but tends to zero. This defeats exact uniqueness in that response class, without establishing a fixed lower bound on uncertainty. A calibrated constitutive law, independent local geometry measurements or continuous bend/speed monitoring can remove this freedom.

**Emergence.** Exposure records constrain duration only after calibrating the dephasing rate. Arrival differences measure a slowness integral. Replacing length by αL and slowness by s/α preserves arrival data. A traveling field's observed group delays do not by themselves set its causal front speed. Even in nondispersive transport an independent length scale or an independently tested propagation law is needed. The magnetic discriminator consumes spatial coordinates, amplitude, orientation and charge per unit action. A fundamental metric with these same records remains allowed.

Run bash replay.sh or bash replay.sh --skip-lean with parent dependencies. Twenty-one Lean results cover the estimator, algebraic bounds, indistinguishability, curvature and limiting coefficients. Six Z3 exclusions and four witnesses use explicit polynomial relaxations, with the curved-flight witness using rounded moments. Arb handles the actual shape bounds. The continuum transport, Taylor and Fourier arguments are analytical.
