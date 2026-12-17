# A null matter source and a local charge–gravity test

[Review #481 · Gauge dynamics on Hasse squares](gauge.md)

[Forecast](plan.md) · [Lean](Matter.lean) · [Theorems](Matter.log) · [Tensor, solver and interval checks](check.py) · [Scores](check.log) · [Second forecast](closure.md) · [Ratio checks](closure.py) · [Ratio scores](closure.log) · [Replay](replay.sh)

**Decision.** An exact Einstein–Maxwell source exists on a restricted set of the null histories. Its stress fixes a sign for the direct wave defect. Two source-free fields can give the same spacetime, all of its geometric order statistics, and different charged signals. A short-interval comparison of order and matter then tests the gravitational coupling to this radiation. This uses assumed classical dynamics and an extra physical probe. It gives no independent value of Newton's constant.

A denotes an analytical derivation conditional on the stated inputs. P denotes a step proved in Lean. C denotes a certificate using exact algebra, Z3 or Arb. This review concerns [Agent B #478](https://github.com/prabhatg/no-time-physics/pull/478) items 2 and 3. No physical observations were used.

## Which null profiles have a physical source?

**A/C.** On a local patch take ds²=a(x)²(2 dx dy−dz·dz) with z a transverse pair, x a null coordinate and b=1/a positive. Use c=ℏ=1, a(0)=1, and the focusing sign for Ricci in Einstein's equation Rᶠᵢⱼ−gᵢⱼRᶠ/2=8πG Tᵢⱼ. This convention gives negative scalar curvature for expanding de Sitter with signature +−−−, so Rᶠ is the negative of the scalar convention in LAW-0222. Here both scalar curvatures vanish.

Use a Maxwell kinetic term −F²/4 and a transverse potential B(x), with Fₓᵢ=Bᵢ′. A single fixed commuting generator also solves the Yang–Mills equations with kinetic term −Tr F²/2 and generator norm Tr T²=1/2. Matter probes are test fields. Their backreaction is neglected. The only gravitational source here is the null wave. The nonzero entries are

    Rᶠₓₓ = 2b″/b,      Tₓₓ = b² |B′|²,      b″ = 4πG b³ |B′|².

[SymPy](check.py) contracts the connection and radiation tensors. The null inverse metric makes F²=0 and Ricci squared zero. The source-free Maxwell divergence vanishes since derivatives of the transverse flux would run along y. The aligned stress is conserved. The local solution can have infinite transverse extent. Finite beams, boundary supports, vacuum terms, particle production and quantum backreaction are outside this test.

**P/A.** The null energy condition forces b″≥0. Conversely any smooth strictly convex profile with b″>0 can be supported locally by integrating a transverse vector of norm √(b″/(4πG b³)). With W=6∫₀¹ t(1−t)/b(t)⁴ dt the [direct amplitude](../../LAW-0222/shape.md) is A=1/(b(1)√W). Matter.chord proves b(t)≤1+(b(1)−1)t. Matter.affine integrates that reference using the LAW-0222 primitive. Matter.bound proves W≥1/b(1)² with strict inequality if the chord bound is strict anywhere inside. Thus **A≤1 with equality only for affine b**. Changing the normalization multiplies b by a constant and leaves A invariant.

**C.** The constant and b=1+x give A=1. The positive Maxwell profile a=1−x/2 gives A=.83457619. The concave b=1+x−x² gives A=1.42394014 and would require negative null stress. This excludes only the indicated Einstein sourcing. The metric here depends on a null coordinate. In spatially flat FLRW the thin interval along a ray can have the same limiting volume profile, but the full spacetime has different transverse derivatives and generally nonzero scalar curvature. A time-dependent FLRW history cannot automatically be sourced by this plane wave.

## A rival with identical geometric data

**A/P/C.** Set 8πG=1 in the selected units and a=1−x/2. The field needs |B′|=1. For integer n≥1 put r=1/(4πn). In each of 2n successive subintervals of width 1/(2n) let θ run uniformly from 0 to 2π. Use

    B = r (±(1−cos θ), sin θ),

alternating the sign in the first coordinate. The potential and first derivative match at every join. Its endpoint values vanish and its two endpoint derivatives equal (0,1). Every pair of arcs has zero average potential. All n have identical stress point by point and hence identical geometry. For any common event density and geometry-based sampling law the entire order can be coupled identically. The geometric apparatus has no local polarization sensor. The added resource is the choice of incident radiation polarization history. Its frequency is unrestricted in this classical model.

With bars denoting uniform averages along x, [Matter.paired, circles and gap](Matter.lean) and [exact checks](check.log) give

    V = mean |B|² − |mean B|² = 2r² = 1/(8π²n²),
    D = m² mean a² + q²V = 7m²/12 + q²/(8π²n²).

At any fixed nonzero electric charge q, D decreases strictly with n. Squared field strength, endpoint fields and zero transverse impulse do not distinguish these pulses. A local polarization history or the charged propagator can.

### A · Deriving the charged observable

The scalar kinetic term is |(∂−iqB)φ|² with metric contraction and mass term −m²|φ|². Rescale χ=aφ. The flat wave operator on a(x) vanishes, so the transformed equation has a scalar potential m²a². Fourier transform with modes exp(−ipy+ik·z). The reduced retarded operator and its solution across a positive x span d are

    −2ip∂ₓ + |k−qB|² + m²a²,
    i/(2p) exp[−i d (|k−q mean B|² + D)/(2p)].

Here p carries the retarded p+i0 prescription, and D uses averages on that span. The exponent follows by completing the transverse square. The potential variance is the familiar plane-wave effective mass contribution. For related background see [Dinu, Exact final state integrals for strong field QED](https://arxiv.org/abs/1302.1513). The following argument concerns a scalar response on this particular curved patch.

Integrating over k gives a factor exp(iq mean B·Δz), canceled by closing the endpoints with the inverse straight Wilson line. The remaining factor is 1/(4πd) times exp(ip|Δz|²/(2d)−idD/(2p)). Restoring the endpoint conformal factors, the p integral gives the usual retarded radial distribution at σ=2dΔy−|Δz|². The constant term yields δ(σ)/(2π). For σ>0 expand the exponential in 1/(p+i0), whose jth inverse power transforms to (−i)ʲ Θ(t) t^(j−1)/(j−1)! at t=σ/(2d) for j≥1. The sum of interior terms in units of −1/(8π a₀a₁) is

    f(D,σ) = 2√(D/σ) J₁(√(Dσ)),       f(D,0+) = D.

The expression is continuous in D at zero. This gauge-closed endpoint comparison uses the physical ability to define the reference transporter. The phase of a colored open field by itself is gauge dependent. At Δz=0 the chosen gauge has identity straight transport. The fixed-p test Fourier transforms the closed response in Δy at that separation and divides out the known free propagation and common mass phase. It requires a coherent reference and extended mode preparation.

### C · Timelike and color tests

For SU(3) take the normalized fundamental trace after Wilson closure with generator H/2 or K/2, H=diag(1,−1,0) and K=diag(1,1,−2)/√3. Set g=2|q|. Average the three responses using q² times each squared diagonal entry of H or K. The quadratic and fourth moments agree. The sixth moments differ. This commuting classical example tests a nonlinear trace. It has no confinement or hadron dynamics. The timelike gate at σ=1 is a 1% difference relative to n=1. Charge reversal preserves the closed response.

| m² | absolute q | Abelian n=1 | Abelian n=2 | Relative gap | H gap | K gap |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | zero | zero | zero |
| 0 | 1 | .0126451 | .0031650 | 74.970% | 74.970% | 74.970% |
| 0 | 4π | 1.53997 | .46939 | 69.519% | 69.519% | 69.673% |
| 1 | 0 | .54182 | .54182 | 0% | 0% | 0% |
| 1 | 1 | .55269 | .54454 | 1.474% | .989% | .989% |
| 1 | 4π | 1.83424 | .94311 | 48.583% | 42.331% | 42.540% |

The 192-bit Arb results use a second Bessel-series check through 26 corrections. For 0<D<5 the ratio of subsequent magnitudes is below 5/(4·27·28), so the last retained term bounds the omitted tail. Both massive color gaps at q=1 miss the gate. Comparing H against K for the **same** pulse misses 1% in all timelike cells, even at 4π. The largest relative gap is .538% rounded up. The prespecified fixed-p test changes this. At p=1/(16π³), n=1 and |q|=1, d=1, the extra phase is exp(−iπλ²) on each weight λ. The traces are −1/3 and exp(−iπ/3)/3, giving an absolute complex separation 1/√3. Their magnitudes coincide. A phase-blind instrument misses the separation.

## Exploratory closure of the matter and order tests

[Second forecast](closure.md) after the full-span scores · [Code](closure.py) · [Enclosures](closure.log)

**A/P/C.** Let c be the fraction of comparable unordered pairs in a causal diamond of null width d. For the null profile this shape statistic is exact at finite positive tip separation. The near-cone tail probes use the same x endpoints and take σ→0+ from the interior. Let R=(D_q−D₀)/D₀ be their fractional charge contrast at fixed nonzero mass. In a short interval with nonzero field,

    .1−c = 2(b″/b) d²/525 + o(d²),
    R = q² b² |B′|² d²/(12m²) + o(d²),
    (175/(32π)) (.1−c)/R  →  Gm²/q².

The [pair formula](../../LAW-0222/shape.md) gives the first expansion, with coefficients checked in SymPy. The second uses the linear Taylor approximation of B. Its variance is proved by Matter.variance on each component. Uniform o(d) errors after subtracting the constant shift the variance by o(d²). The optical mass tends to m²/b². Substituting the source equation and taking the quotient gives the last limit. Matter.closure proves the limit from those two asymptotics, including a second stress term. Neither the interval width nor absolute event density enters the final ratio. It predicts a dimensionless combination under specific physical hypotheses.

If a hidden positive co-propagating flux contributes b²T to Tₓₓ, the limit is multiplied by 1+T/|B′|². For example coupling an equal second Maxwell field gravitationally but withholding its charge from the probe doubles the result when it supplies half the total flux. With no visible field there is no ratio. The neutral and charged probes must have equal mass and calibrated source strengths. The result uses expectation values and controlled endpoint readings.

**C.** In the first arc of each earlier wave, V=r²[1−sinc²(d/(2r))] with sinc t=sin(t)/t and mean a²=1−d/2+d²/12. Integrate the polynomial pair formula exactly. For m=|q|=1 the inferred coupling divided by its true value is

| d | n=1 | n=2 |
|---:|---:|---:|
| 1/4 | 1.37401 | 3.26857 |
| 1/8 | 1.08379 | 1.38085 |
| 1/16 | 1.02038 | 1.08505 |
| 1/32 | 1.00506 | 1.02067 |
| 1/64 | 1.00126 | 1.00513 |
| 1/512 | 1.000020 | 1.000080 |

Both enter 1% by 1/64. All eight dyadic widths and the half-visible rival are in the log. Resolution is a severe cost. At 1/64 the pair deficit is only 4.69×10⁻⁷ and R about 2.04×10⁻⁵. Taking c near .1, even a one-standard-deviation precision of 1% on that deficit would take about 4.1×10¹⁵ independent Bernoulli pair draws, ignoring error in R and expansion bias. Pairs sharing events need separate covariance control. Shrinking the diamond at fixed density also removes events. No finite autonomous instrument is established.

**Emergence and removals.** The pair fraction uses order records. Both the null-coordinate preparation and the timelike and spectral reference apparatus use background durations and lengths. A fundamental metric remains possible. Removing gravitational coupling to the same wave breaks the closure relation. Removing coherent references erases the fixed-p color discriminator. Metric data alone leave the paired-wave ambiguity intact. No microscopic event density, temperature, physical mass or charge follows here. Run bash replay.sh with the parent environment.
