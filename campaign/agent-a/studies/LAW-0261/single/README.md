# A single color sector can imitate the pivot

**Removing the copy passes only after rematching the slope** in the frozen comparison. Removing the radial Yukawa mismatch h as well depends strongly on the occupation of axions at one momentum. A separate analytic interaction can even imitate the cold force, at the price of new explicit symmetry breaking.

[Protocol](plan.md) · [Fixed-basis derivative](basis.md) · [Perturbation solver](roll.py) · [Mode log](roll.log) · [Thermal control](release.py) · [Release log](release.log) · [Lean](Single.lean) · [Interval and solver checks](check.py) · [Output](check.log)

## What was calibrated

This physical review within Agent A starts from [the 60 TeV history](../../LAW-0260/blocked.log). Use the same f²=M mₚ, G=1555848.307 GeV and canonical field coordinates. With mass function Φ(ℓ+yᵢ|Φ/f|²), hold each Qᵢ fixed by yᵢ=Qᵢ/f−ℓ. The common near-origin linear force is L=Σᵢ Sᵢℓ=G⁴a/M². Here a=.002030978105 GeV sets the field displacement scale, b=.01755384599 and Sᵢ=.001 GeV³. Removing the copy halves L if ℓ is held. Matching the old L then requires exactly one refit of an existing coefficient. This equality presumes equal condensates. In the [threshold interpolation](../../LAW-0260/chiral/README.md) at μ=.1 GeV use Sᵢ=χ(1/u+1/d+1/hᵢ)/(1+Qᵢ²/μ²)^(1/9), hᵢ=Qᵢ√(1+Qᵢ²/μ²). The ℓ values become 1.179 and 1.755 in units of 10⁻¹², respectively. These are alternate origin matches only.

The fixed-basis Yukawa giving h Q/f is an independent radial coupling. Deleting the heavy copy removes Q′. Setting h=0 deletes the new interaction while retaining Q and the adopted thermal dispersion coefficient. Neither operation removes the phase opacity of the visible carrier.

The new numerical evaluator uses the [previous smooth action](../../LAW-0260/pivot.py). In the real roll coordinate x=X/a each correction to the potential is χ(1−U/√(1+U²)), U=t x(1+jx²), t=Sᵢℓa/χ, j=yᵢ(a/f)²/ℓ. Off-axis use |Φ/a|² in the numerator's cubic factor and |Φ/a| for the corresponding magnitude in the square root. Add G⁴[1−qz−(1−q)z²]² for q=bf²/(4M²), z=|Φ/f|². Canonical kinetic terms, subtracted vacuum contributions, positive real roll and prepared short-wavelength modes are assumptions.

Integrate the near-origin background at constant H₀=G²/(√3 M), then use u=asinh x and w=H₀ dt/dx to reach X=f including kinetic energy in H. For the modes switch independently to ξ=k/(scale factor × H₀), solving ξ²δ″−2ξδ′+(ξ²+V″/H₀²)δ=0 from ξ=130 and 350 with δ=1−iξ, δ′=ξ up to an irrelevant phase. Project the longitudinal mode onto the velocity after ten e-folds, propagate the transverse mode from pivot crossing to f with variable H and divide by f. Use symmetric log-k steps .1 and .05. This shares the parent potential and fluctuation approximations. It omits metric mixing at leading small-field order, subsequent conversion, fragmentation and an independent determination of the initial state.

| Case | ℓ × 10¹² | N | Aₛ × 10⁹ | nₛ | rms angle × 10⁶ |
|---|---:|---:|---:|---:|---:|
| Paired | 1.00357 | 32.94040 | 2.10001 | .965000 | 2.15229 |
| Delete only | 1.00357 | 47.67885 | 8.39975 | .965072 | 3.23491 |
| Single, matched | 2.00713 | 32.94040 | 2.10001 | .965000 | 2.15229 |

The matched cases agree to the shown precision. The **14.74 e-fold miss** at the inherited shift and the factor-four change in power survive refinement. The nominal requirement is N=33.0203971+shift, allowing ±.1. For the matched case this accepts shifts from −.18 to +.02. The [new one-sector control](../controls.log) has shift −.069354 (residual −.01065). The [zero-rotation one-sector control](../extra.log) gives −.106208 (+.02621) at full phase opacity. Neither fit used dark matter. Both are conditional solutions.

## Which thermal assumption rescues zero rotation?

[Exploratory deletion](zero.md) · [Stimulation challenge](bose.md) · [Opacity](opacity.py)

Reimplement the [blocked history](../../LAW-0260/mechanism.md) in log expansion N to 9 at fixed g=106.75. Only the opacity quadrature code is shared. Track comoving matter D and radiation v,A divided by G⁴ with initial vector (1,0,0). Write R=Γ₀D exp(N)/H and V=Γvisible/Γ₀. Then

    D′ = −exp(−N) R (V+B)
    v′ = RV−J,     A′ = RB+J
    J = κ Γphase(Tvisible)(v/g−A)/H
    B = 1 + 2 bsoft nB(mI/2,Ta)

Here κ scales the whole opacity and Γ₀=mI³/(32πf²). Both 64 and 128 Laguerre nodes are tested while tightening the integration tolerance. The comoving work term is D exp(N). Use the total-energy Friedmann law. Here [phase opacity](../../LAW-0260/bridge/README.md) is a grey number rate used for energy transport. Ta is inferred from A as for one equilibrium boson. bsoft=0 recovers the unstimulated coherent source. For bsoft=.01 take a narrow deficit at the decay momentum, keeping the bulk energy proxy unchanged. Neither the deficit nor thermalization is derived. The unresolved axion spectrum matters because *equal total energy does not fix the occupation at mI/2*. There is no thermal radial gas in this control. All values are stress tests using constant degrees of freedom, with Δ=(43/7)(10.75/g)^(1/3) A/v as a diagnostic. Very large extrapolations have no likelihood interpretation.

| h | κ | bsoft | Δ | shift | Pass Δ<.1 and pivot |
|---|---|---|---:|---:|---|
| 1 | 1 | 0 | .02677 | −.08410 | Yes |
| 0 | 1 | 0 | 755 | +.51008 | No |
| 0 | 1 | 1 | .02677 | −.10668 | Yes |
| 0 | .1 | 1 | .02677 | −.06702 | Yes |
| 0 | .01 | 1 | .18898 | −.04394 | No |
| 0 | 1 | .01 | .07072 | −.82899 | No |

All four unstimulated h=0 runs fail, including full opacity. This contradicts the expectation of partial acceptance in that reduced system. Retaining coherent stimulation alone with full phase scattering rescues this case. Reducing just the soft occupation can pass the radiation screen while missing the expansion screen by .749 e-fold. A collision operator that resolves angular particles is essential before removing h. Starting from a pressureless reservoir, supplying a metric and using a prescribed opacity do not derive a clock. Neither the expansion ratio nor A/v fixes a length. The same records permit a fundamental metric.

## Cost of replacing the copy

[Arb and Z3 checks](check.log) evaluate the same [quality diagnostics](../../LAW-0260/quality/README.md) at the blocked pivot. In a common shell prescription with w=(G/4π)², the summed fractional slope change is 4w Σᵢ Sᵢyᵢ/(f² L). It falls from 13.90 to .531. The paired shell correction must be canceled down to 7.19% of its magnitude. In this single-sector diagnostic the correction is smaller than the signal, yet a 1% adjustment would still need control at 1.88% of it. No protection is found. Under any linear internal symmetry preserving |Φ|², multiplying the linear operator by |Φ|² cannot change its charge. This limits the symmetry argument to one canonical complex field. Even at h=0 the shell contraction of the cubic gives an additive linear contribution. For Dᵢ=12 Qᵢ⁴/(64π²) the sum divided by G⁴ drops from .01692 to 4.20×10⁻⁸. With one Jordan constant c and universal A=exp(Y/(√6 M)), the origin requires |c|<L M√6/400. At f the cold phase test requires |c+1.5 Σᵢ Dᵢ|<nχ 10⁻¹⁰ M√6/(4 f) for n copies. These intervals are disjoint even after removing the copy, with offsets over 10¹⁶ times the first radius. The P₃ subtractions of the linked study remove the endpoint problem at one loop. The isolated local radial double contraction Σᵢ 12 Dᵢ[(3−2ℓf/Qᵢ)mI/(4πf)]⁴ divided by the cold allowance then falls from 778025 to 3.86. This is a finite-subtraction stress. Further P₅ matching removes this term. Neither prescription predicts the physical strong angle.

## Can a 37 μm force identify a second color sector?

[Exploratory rival](rival.md). With χ=.0755⁴ GeV⁴ and m²=nχ/f² the paired and single ranges are 37.00 and 52.32 μm. A one-sector fit to the first range using only f requires f=1.069×10⁹ GeV, breaking the common scaling and missing the stricter [stellar scenario](../../LAW-0260/spin/squeeze.md). The weak numerical floor used here admits it before imposing the common scaling. A 37 μm detection separates the two minimal branches of [B’s proposal](https://github.com/prabhatg/no-time-physics/pull/559) at fixed f, equal χ and no other source of angular stiffness. A 52 μm pole would require a ruler calibration in either description. A measurement of the pole alone would not identify the contents of the other sector or establish a baryon source. At unchanged f add instead

    W = χ [Y²r²/(2f⁴) + cY⁴/f⁴ + dY⁶/f⁶].

This explicitly breaks the phase symmetry and assumes alignment. Its dimensionless quartic scale χ/f⁴ is 6.22×10⁻⁴². It vanishes on the entire real trajectory and adds transverse curvature χX²/f⁴, at most 4.32×10⁻¹¹ H₀² through the first fall. This is a local bound only. The cold angular stiffness doubles. Displacing the added angular minimum by a small δ shifts the equilibrium visible angle by δ/2 to first order, so an angle screen of 10⁻¹⁰ needs |δ|<2×10⁻¹⁰. A charge-two contribution can also change high-temperature defect physics.

At r=f let α=−E⁽⁴⁾/χ and k=E⁽⁶⁾/χ for one sector evaluated along θ. Use either a cosine or the two-flavor leading chiral shape E/χ=[1−√(1−4R sin²(θ/2))]/R with R=ud/(u+d)², u=.00216, d=.00467 GeV. These give (α,k)=(1,1) or (.35129,−.13943). The local term contributes (4−24c,16−480c+720d) in the same units. With c=d=0, normalized minus-quartic becomes 2.5 or 2.176, against 1 or .351 for equal copies. But c=(4−α)/24 matches even this test. The chiral case then has normalized sixth derivative −28.56 instead of −.139. Finally d=.07894 restores even the sixth while preserving positivity. This gives explicit nested rivals at successively greater parameter cost. The cumulants are static fixed-radius diagnostics. Extracting them from a finite-momentum experiment or relating them to a lattice measurement of ordinary QCD needs additional matching.

Lean checks 22 algebraic implications. Z3 gives six exclusions and four witnesses. Arb uses 160 and 256 bits for fixed numerical inputs. SymPy differentiates the angular actions. Mode propagation and heating are numerical. An initial symbolic comparison failed on an unexpanded polynomial, then passed after expansion. Run `bash single/replay.sh` with the parent environment or add `--skip-lean`.
