# A long charge logarithm cannot keep the screened exchange fixed

**Certified under the positive spectral action below.** At most **5.459%** of the kinetic coefficient along the coupled direction can be supplied by the five old rows plus eight unit-charge light multiplets if the screened exchange at Q=16 is to stay within 1% of the two-pole prediction. This upper bound allows arbitrary different masses between multiplets, even arbitrarily small ones. A new heat-kernel construction for the added fields also ties their stress cost directly to the area entropy. Neither result entails a measurement of a physical coupling.

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Bounds.lean) · [Z3 and exact checks](guard.py) · [Arb bounds](caps.csv) · [Screened examples](shared.log) · [Magnetic challenge](magnetic.log) · [Heat profile](proper.log) · [Replay](replay.sh)

## Transfer from the soft calibration

This internal review uses the [two-field action](../../LAW-0206/vacuum/README.md) and [prior charged hierarchy](../../LAW-0206/hierarchy.md). Hold the mass matrix, canonical soft kinetic matrix, current coupling vector e w with w=(1,1/4) and e²=16π²/Z fixed. Here Z=316.018149876 from the old heat calibration. Take Q=k²≥0, μ=.5 or .25, and D=1/(Q+μ²)+1/[16(Q+1)]. The metric, energy and length units and ℏ=c=1 are supplied. A fundamental metric remains possible.

Let z(Q)=∫fJ dt/(t+Q), summing all rows. Each 0≤f≤1 is shared by current and stress within its row. Require ∫fT dt≤B=8 log(2)/3, allowing a separate nonnegative remaining gravitational coefficient. No additional derivative contacts, mass shifts or kinetic refits. This is a quadratic spectral action. Interaction corrections to the cuts, confinement and instability of degenerate masses are outside it.

The induced soft fraction along w is z(0)/Z★ with **Z★=16 Z/17=297.42884694**. The orthogonal direction requires its own kinetic term. This target follows from the eigenvalue of wwᵀ. There is no unscreened Coulomb pole and no substitution of the physical fine-structure constant. Holding the soft matrix at identity costs I−wwᵀ z(0)/Z in bare terms. It must be nonnegative. At finite Q the transverse matrix inverse problem has operator

    diag(Q+μ²,Q+1) − Q wwᵀ [z(0)−z(Q)]/Z.

Rank-one inversion gives D_dressed/D=1/(1−H), H=QD[z(0)−z(Q)]/Z. Since QD<17/16, 0≤H<1 at finite Q. Thus 1% exchange accuracy requires

    z(0) ≤ z(Q) + δ,        δ= Z/(101 Q D).

This is exact for the quadratic action. It is a diagnostic of running if one inserts free one-loop cuts, without assuming a large resummed correction is accurate perturbation theory. Positive spectral mixing realizes the retained kernel by coupled positive quadratic auxiliaries as in [LAW-0205](../../LAW-0205/action.md). This admits a constant propagator contact at saturation, and gives no interacting ultraviolet completion.

## Uniform bound including mass splittings

For every g>0, z(Q)≤gB+Σ∫[J/(t+Q)−gT]₊ dt. This also covers more suppression of current than stress. Include the entire budget even when the quantized vector completion must also pay a stress cost. For an old pure scalar or Dirac row use a=4m², β²=1−a/t and the inherited densities. The exact shapes imply

    J ≤ c T/β²,        c=10 for scalars, c=40/3 for Dirac.

The positive part of this upper bound ends at the positive root of g(t−a)(t+Q)=ct. [Arb quadrature](bound.py) integrates the resulting majorant using β as variable. Equality is unnecessary.

For each added light multiplet use two complex scalars with ξ=1/4 and one Dirac, all at the same mass and squared charge r. Then J=2rβ, T=β³/6. Relax β to an independent number in [0,1] at each t, including zero below threshold. Maximizing 2rβ/(t+Q)−gβ³/6 gives β=min(1,√(h/(t+Q))) for h=4r/g. Its integrated surplus is

    16 r^(3/2)/(3√(gQ))                           when h≤Q,
    2r log(h/Q) − g(h−Q)/6 + 8r/3               when h>Q.

Removing the upper bound β≤1 makes the first expression valid as an upper bound in both cases. The key difference from z(0) is integrability at t=0. The soft logarithm alone can be made arbitrarily large.

**Certified grid bounds.** Each entry is an upper bound in percent of Z★, rounded upward. These are sufficient exclusions, without an optimality claim. One family means a charged lepton and 3 colors each at charge magnitudes 2/3 and 1/3, with scalar partners. Every displayed charge multiplicity can have its own threshold.

| Added spectrum | μ=.5, Q=.25 | μ=.5, Q=16 | μ=.25, Q=16 |
|---|---:|---:|---:|
| None | 9.486 | 2.923 | 2.912 |
| Eight unit | 19.491 | 5.459 | 5.448 |
| One family | 12.005 | 3.557 | 3.546 |
| Three families | 17.042 | 4.825 | 4.814 |

The first column uses g=8, the others g=2. The old 6.60245% one-channel and 7.01510% two-field soft bounds still apply on their original tower. A weaker upper bound in one cell does not supersede them.

**Exploratory magnetic cost.** At μ=.5, Q=16, [g=52](magnetic.py) requires Σ|q|³>1056.38 to meet 99% induction and 1% transfer. This follows by subtracting δ, gB and the old-row surplus from .99 Z★ and applying the unrestricted cubic bound. For charges at most one in magnitude Σq²≥Σ|q|³. More generally (Σq²)^(3/2)≥Σ|q|³. The **unfiltered** magnetic log 75+Σq² must therefore exceed 1131.38 or 178.72 respectively. A large charge would itself challenge the free-loop approximation. A cutoff can remove the asymptotic log but changes the original magnetic test.

## Explicit shared step

**Certified example.** Apply one spectral step t≤1 to every row. The five old thresholds exceed one. The eight light masses are equal, or use one family with masses m,2m,4m for the lepton, up and down sectors. For a=4mᵢ², b=√(1−a), h=√(1+a/Q), integrate each row to obtain z(0)=4r(atanh b−b), z(Q)=4r[atanh b−h atanh(b/h)] and spent stress [b³−3a(atanh b−b)]/6. Bisection on the soft target gives these [results](shared.log) at μ=.5.

| Spectrum | m | Bare gravity fraction | D_dressed/D at Q=.25 | Light Γ/M |
|---|---:|---:|---:|---:|
| Eight unit | 3.38135×10⁻⁵ | .27865 | 1.7876 | .15906 |
| Split family | 1.69858×10⁻¹³ | .36882 | 1.8812 | .05302 |

Γ/M=π J_retained(μ²)/Z is the leading absorptive width of the light **vector**, obtained from the discontinuity of the same current integral and the unit light residue. It is distinct from the neutral bound-state width. The heavy vector sits on the step edge and no on-shell value there is inferred. A notch could suppress a width but cannot evade the integrated transfer bound.

For the [area convention](../../LAW-0206/area/README.md) the step's hypothesized image is proper time τ≥1. The tower gives entropy per area .445595, contact −.463781 and net −.018187, requiring a separate local Newton term. The eight or seven extra multiplets add .318310 or .278521 to entropy with exactly opposite contact. This step mapping is an extra rule, without a derivation from the timelike weight.

## A common proper-time regulator for the added fields

**Exploratory construction with certified constants.** Instead put W(τ)=[Yτ/(1+Yτ)]^(3/2), Y=1/16, inside every added light determinant, taking the old sector as externally calibrated and inactive in this example. To derive the cuts set s=t/4, x=mᵢ², v=s−x>0. The Laplace transforms in s of √s J and s^(3/2) T before regulation are 2r Γ(3/2)e^(−xτ) τ^(−3/2) and Γ(5/2)e^(−xτ) τ^(−5/2)/6. Multiply both by W. This is a common mass convolution since a shift in x translates the expressions in s. Equivalently one can expand W as a signed superposition of positive mass shifts using the convergent binomial expansion in 1/(1+Yτ). Inverting gives

    J_W=2r β exp(−v/Y),
    T_W=(β³/6) [3/(2v^(3/2))] ∫₀ᵛ u^(1/2) exp(−u/Y) du.

The current attenuation never exceeds the stress attenuation, so the previous upper bound still applies. Crucially, by representing s^(−3/2) as a Laplace integral and using Γ(5/2)/Γ(3/2)=3/2,

    ∫T_W(t)dt = ∫₀^∞ W(τ)e^(−xτ)dτ/τ² = 8π E,

where E is this multiplet's raw area entropy per unit area. Its curvature contact is −E. A stress cost can be nonzero even though this signed Newton contribution vanishes. The rate proposal ∫tT_W dt diverges since the shear tail decays only as t^(−3/2). A finite physical event rate still requires a detector response or a changed high-energy law.

[Arb results](proper.log) use z(0)=r√π U(3/2,1,x/Y) and stress Y√π U(1/2,0,x/Y) from the Tricomi integral. The eight and split-family roots are 1.26683×10⁻⁵ and 6.36377×10⁻¹⁴. Their stress costs are about 1 and .875, and light-vector width fractions .05851 and .01950. The common action here only regulates the added determinants. It does not reproduce every old tower calibration by itself.

## Limits and replay

Flat and Newton weights of each multiplet vanish separately at degeneracy under a common regulator. If its two scalar masses squared both shift by Δ relative to its Dirac partner, the flat first moment changes by 2Δ and the curvature first moment by −Δ. An interaction protecting degeneracy was not derived. The signs of the regulated response functions do not establish a positive microscopic Hilbert space for the signed regulator.

Run `bash replay.sh` with the parent dependencies. [Lean](Bounds.lean) and [Z3](guard.py) verify finite implications and pointwise polynomial bounds. Integration, analytic continuation, heat prescriptions and the interacting interpretation remain analytical assumptions. The [grid](caps.csv) gives upper ticks of 10⁻⁹ after spectrum, 4Q and 4g, with the last two columns fractions. An initial ceiling call on an interval crossing a tick was replaced by ceiling of the outward upper endpoint. [Magnetic bounds](magnetic.log) give lower ticks of 10⁻⁸. The other logs use Arb balls. The mass brackets have opposite endpoint signs. No material measurements, independent clocks or rulers were introduced. A fundamental metric remains possible.
