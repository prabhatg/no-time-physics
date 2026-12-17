# Reconstructing the direct sheet from the full predecessor distribution

[Plan](plan.md) · [Lean](Transport.lean) · [Volume derivatives](Layers.lean) · [Six chords](shell.log) · [Failures of finite summaries](rivals.md) · [Finite reader](finite.md)

A denotes an analytical derivation with its premises. P identifies proved Lean steps. C identifies exact or interval certificates. N identifies numerical checks. The statistical reductions to which the proofs apply are A.

## A · Two geometries and one calibration problem

Use a 3+1 conformally flat metric of signature +−−−, physical Poisson density ρ and two timelike tips. In flat null coordinates scaled by the full extents, let x,t range from zero to one and let r² be transverse squared separation from the axis divided by the flat squared tip chord σ. The diamond has r²≤min(xt,(1−x)(1−t)). Two cases give the same shape calculus.

* **Exact** for metric a(x)²η depending on a single null coordinate. The width in the other null direction may be finite. This describes a plane wave geometry with scalar curvature zero and generally nonzero Ricci tensor.
* **Limiting** for a spatially flat conformal expansion. Along a fixed ray of conformal duration D put h(x)=a(xD)⁴. In a timelike diamond approaching the ray, the normalized time is x plus a uniformly vanishing transverse correction. At nonzero width h also depends on t. The formulas below then apply in the thin limit. The [finite FLRW counterexample](endpoint/README.md) uses a separate argument.

Let h=a⁴ in the first case and set W=6∫₀¹ x(1−x)h(x)dx in both. Integrating the transverse disk gives physical volume πσ²W/24. The incident conformally coupled massless scalar has exact direct sheet δ₊(σ)/(2πa₀a₁) by conformal reduction of the kinetic action. The normalized empty-link rule of [LAW-0222](../LAW-0222/cone.md) instead gives δ₊(σ)/(2π√W), since the void probability is exp(−ρπσ²W/24). Thus the error ratio is

    A = a₀ a₁ / √W,         A⁴ = h(0) h(1) / W².

Correct a direct reading by **dividing** by A. Do not interpret the delta as a value at a timelike pair. The target is the coefficient of the Green distribution measured against smooth pulses, and the timelike diamond provides calibration. The convention is standard in [causal-set Green functions](https://arxiv.org/abs/1701.07212). No spin connection, quantum state or gravitational trace follows from this normalization.

## A/P · The inverse

A uniform interior event has x density p(x)=6x(1−x)h(x)/W. Conditional on x, the relative squared flat subchord to the lower tip equals xZ, with Z of density 2(1−Z). Indeed set r²=x(t−Z). For fixed x,Z, t lies in [Z,1−x+xZ] with Jacobian x. The physical subvolume divided by the whole is therefore

    R=Z²F(x),       F(x)=(6/W)∫₀ˣ y(1−y/x)h(y)dy.

The function F increases from 0 to 1, with F′=6∫₀ˣ y²h(y)dy/(Wx²). Write G for the CDF of F(X). Subtract F(x) from ∫₀ˣ p to get the key identity

    J(F(x)) = G(F(x))−F(x) = x(1−x)F′(x) > 0.

**P** Layers.coordinate proves the derivative and identity given the two incomplete moment derivatives. The terms are finite for positive smooth h.

Let u=√F and T(t)=Pr(√R>t). Conditional angular integration gives

    T(t)=∫_{t}¹ (1−t/u)² dG(u²),
    G(t²)=1−T(t)+t T′(t)−(t²/2) T″(t).

**P** Transport.angular and tail check the survival integral and moving-limit cancellations, with the three incomplete integral derivatives supplied. One needs more than the average ordering fraction c=2E R. The upper-tip reader uses a reversed profile. At Poisson mean n the lower-tip link ratio of means is E exp(−nR). Vary thinning continuously to get the Laplace transform of R on a nonempty interval. Compact support gives its unique continuation and all moments, which determine the measure by uniform polynomial approximation. This last statement is about exact expectations. Analytic continuation is not a stable finite reader.

Write D(u)=J(u²)/[2u²(1−u)], P=(D−1)/[u(1−u)]. Then

    d[logit x−logit u]/du = −P(u)/D(u),
    I = ∫₀¹ −P/D du.

**P** Transport.derivative and recover prove this differential and integrated relation on every closed interior interval. Specifying G fixes the shape up to a constant translation in logit x. Conversely any smooth P with D>0 and positive derivative of G in the interior, of the regular endpoint form used here, gives a positive metric. Integrate to get x(u) with arbitrary additive constant. Recover h/W=(dG/dx)/[6x(1−x)]. It is normalized by construction. The reconstructed F solves the displayed equation uniquely because (x²F′)′=6x²h/W with zero lower boundary and F(0)=0.

**A · Endpoint factors.** Set α=h(0)/W, β=F′(1), γ=h(1)/W. Near zero u∼√α x. Near one 1−u∼β(1−x)/2. The integrated logit identity gives exp I=β√α/2. Moreover 1−G(u²)∼12γ(1−u)²/β². Inserting this expansion into the survival integral gives

    K = lim_{d→0+} T(1−d)/d⁴ = 2γ/β²,
    A = [2 K exp(2I)]^(1/4).

Equivalently K=(3−2P(1))/6, by expanding J. Smooth positive h makes D→1 and P bounded at both ends. The arbitrary translation of logit x cancels. For constant h and for reciprocal affine a the result is A=1. For an alternate normalization h→λh, all dimensionless quantities are unchanged. This cannot fix a Planck conversion.

## N · Returning to all six original challenges

[Code](shell.py) computes F and G from independent integrals and integrates the residual after substituting x for u. It evaluates T directly at d=10⁻⁶, refining the I quadrature from 20 to 40 nodes. This validates the continuum formula using the **true distribution**. It is not a 1% recovery from finite samples.

| Profile a(v) | D | True A | Reconstructed A | Earlier corrected ratio |
|---|---:|---:|---:|---:|
| 1+v | .25 | .98041235 | .98041245 | .999356 |
| 1+v | .50 | .93769625 | .93769635 | .993648 |
| 1+v | .75 | .88669267 | .88669277 | .979600 |
| (1+v²/2)/(1+v) | .25 | 1.01475056 | 1.01475066 | .999986 |
| Same | .50 | 1.06247049 | 1.06247056 | .998255 |
| Same | .75 | 1.13972358 | 1.13972363 | .988110 |

Maximum relative error below 1.2×10⁻⁷ numerically, 6/6 at 1% versus 4/6 for the [previous short-chord correction](../LAW-0222/shape.md). The new formula uses the entire density, including its rare upper tail. Neither method claims access to that information inside an empty link. [Finite access and noise](finite.md).
