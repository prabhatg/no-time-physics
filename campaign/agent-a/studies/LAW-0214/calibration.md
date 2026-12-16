# A rate fixed independently of the crossing data

[Forecast](plan.md) · [Arb](score.log) · [Scale.lean](Scale.lean) · [Cost.lean](Cost.lean) · [Exploratory extension](ir-plan.md)

## Generating law and its limits

Start with a proposed **shared inverse kinetic response**. For spacelike squared momentum Q in tower units, place the same dimensionless X(Q) in the scalar inverse QX and the transverse traceless quadratic metric action, proportional to M_P² QX. The Lorentzian retarded equation requires a response prescription, for example a doubled functional with one difference source multiplying QX_ret times the average field. A single symmetric quadratic variation would symmetrize a retarded kernel. Work only with the spacelike linear response. Tensor projectors, flat background, causal boundary condition, probe preparation and the identification of the spin-zero wave with the spin-two response are supplied. Neither equivalence of those spins nor nonlinear metric dynamics follows from statistical Lorentz invariance.

On the matter side vary one minimally gauged determinant with respect to the metric and gauge field as in [the explicit scalar example](cuts/README.md). Adopt the campaign's subtracted positive shear law with no extra contacts,

    X_g(Q)=∫ t/(t+Q) dμ(t),    μ=dS/B,    B=8 log(2)/3,    M_P²=B/(2π).

Here t is invariant mass squared. The normalized measure is a probability on t>0. The reference photon contributes P dt on [0,1] to dS, P=1/3. Retain the [91-group matter weights and 1% direct Maxwell fraction](../LAW-0213/species/README.md). The electromagnetic response has different spin weights. The same spectrum does not mean the two currents have equal matrix elements.

On the order side start from the Poisson generating functional

    log E exp(∫ J dN)=n∫(exp J−1) dV

for real compactly supported bounded J. Independent retention ε replaces n by εn. The functional vanishes for J=0 for every metric, so a normalized, independently appended Poisson source gives no zero-source stress from its metric derivatives. Mixed source derivatives give conditional count responses. An independent term proportional to ∫dV still shifts the vacuum energy. Thus neither a contribution to the gravitating vacuum nor the postulate n=∫t dS follows from this generating functional. Treating events as real outgoing stress pairs instead encounters [the invariant mark obstruction](cuts/README.md).

Use the four-layer [Benincasa–Dowker mean operator](https://arxiv.org/pdf/1403.1622#page=7) in 3+1 flat spacetime with Poisson weights (1,−9,16,−8) and strict order intervals. The mean depends on invariant volumes. Thinning may decouple nonlocality from microscopic density. Write s=(εn)^(−1/2) and

    k=√(2π/3),    h=4/√6=2k/√π,
    R=w/(k y),    w² exponential of mean 1,    y gamma of shape 2 and rate 1, independent,
    X₀(z)=h E[(1−exp(−zR))/z]=h E[∫₀ᴿ exp(−zr) dr],
    X_o(Q)=E_s X₀(sQ).

This is the [parent positive integral](../LAW-0213/order/README.md) for the unbounded ensemble mean. It has h E R=1. Average the normalized inverses with nonnegative, momentum-independent weights of total one. Do not invert each random realization or average its propagator. A finite microscopic density implies s≥1/√n. The theorem below also permits arbitrary probability laws on finite positive s. No underlying lattice or external tick is added to the order.

## The infrared coefficient

**Analytical reduction.** With gapped additional matter, 1−X_g(Q)=(P/B)Q log(1/Q)+O(Q). This follows from the photon integral (P/B)Q log(1+1/Q), while the remaining integrand is bounded by Q divided by the smallest threshold. The expansion is an asymptotic statement far below even the lightest charged threshold.

The Laplace density of X₀ is h Pr(R>r). Conditioning on y and substituting u=r y gives

    r² h Pr(R>r) = h∫₀^∞ u exp(−u/r−k²u²) du ↑ c=h/(2k²).

Thus the mixed density Dₒ(r) satisfies

    r² Dₒ(r) = h E_s [s∫₀^∞ u exp(−su/r−k²u²) du] ↑ c E s.

For a probability density D with r²D(r) tending to d, the coefficient of Q log(1/Q) in 1−X is d. Indeed split at a fixed large L and at 1/Q. The first piece is O(Q). Beyond L squeeze by (d±ε)/r². Up to 1/Q replace 1−exp(−Qr) by Qr with error at most (Qr)²/2 and above 1/Q use 1. Both errors integrate to O(Q). If d=∞, arbitrary finite lower bounds give a divergent normalized coefficient. This argument needs no uniform lower or upper cutoff on s.

**Calibration.** Require the same infrared coefficient before using any finite wave. It forces

    E s = m = P/(Bc) = .462582069917,
    n_eff = m^(−2) = 4.67328653325.

This defines a single equivalent density. For deterministic retention it equals εn. For mixtures it need not equal the average retained density. A microscopic n at least n_eff is necessary for thinning from one process. At ε=1,1/2,1/4, the required n is respectively 4.67329, 9.34657, 18.69315. By contrast the 91-group first stress moment is .2720096302. The new rate is **17.18059** times that proxy. The dimensionful input still comes from the normalized photon interval and B.

## Why the held-out wave fails

**Lean implications plus Arb.** X₀(sQ) is convex in s by its Laplace representation. At fixed m, integrating the tangent proves Xₒ(Q)≥X₀(mQ). [Cost.expLower and average](Cost.lean) handle the exponential and expectation steps. For fixed Laplace variable the tangent is integrable in s. Apply Tonelli to the nonnegative exponentials. Mixtures therefore have their 1% propagator crossing at momentum at least p=.065203837921548/√m. Numerical constants use [the parent brackets](../LAW-0213/order/scale.log) with 10⁻¹³ radii. [score.py](score.py) reuses the parent 91-group rapidity and edge enclosures, integrating the visible endpoints monotonically.

| Momentum in M_P units | Order at s=m | 91-group gravity | Ratio |
|---|---:|---:|---:|
| Propagator rise 1% | .176755 | .0345132 | 5.12137 |
| Paired inverse change .05 | .425015 | .0868185 | 4.89544 |

The inherited comparison of order's first with gravity's second gives **2.03591**, formerly 1 under the stress-rate postulate. The second row is for a single scale only. The convexity argument applies to the first row.

Allow |p_order/p_gravity−1|≤.01. At q=(p/1.01)²=.0090097922232 the gravity inverse must then be at least 100/101. For any r≥1, put x=t/(t+q). Then t/(t+rq)=x/[r+(1−r)x] is increasing and convex in x. [Scale.component, supporting and transfer](Scale.lean) integrate a supporting line at the known lower bound, without a moment assumption. With r=4/q,

    X_g(4) ≥ .18383657 > 1.01 × .1255112985611.

This already excludes any positive spectrum passing that calibrated comparison and the [held-out historical response](../LAW-0211/optical.md). Direct equality is even further away since Xₒ(4)≥.43549143. The historical wave is a model benchmark, not experimental data. The argument makes no claim about models that match only one crossing with an unconstrained rate.

## Even removing the density budget does not restore the photon interval

**Exploratory analytical argument, Lean tangent and Arb margin.** Suppose exact equality of the functions on Q>0. Their Laplace densities then coincide by uniqueness. The gravity density is ∫t exp(−tr)dμ(t). Both densities are continuous for r>0 by domination on compact positive intervals, using finite E s. Thus equality holds pointwise. The photon alone requires

    r²D_g(r) ≥ (P/B)[1−(1+r)exp(−r)].

But c m−r²Dₒ(r) is a strictly positive deficit. Restrict its u integral to u≥a=1/k. Using 1−exp(−x)≥x/(1+x) for x≥0 gives

    c m−r²Dₒ(r) ≥ c exp(−1) E[a s²/(r+a s)]
                   ≥ c exp(−1) a m²/(r+a m).

The last tangent is [Cost.deficiency](Cost.lean) at x=a s, divided by a and averaged with Cost.average. At r=10 this deficit is at least .00205487 while the photon permits at most .000090061. See [cost.log](cost.log) also for r=20,40. This is an exact-function obstruction using the photon floor and its infrared normalization. A continuum extending all the way to t=0 with a new leading coefficient would change that calibration. Signed mixtures, additional contacts, different causal kernels or a scalar response unrelated to gravity also change the question.
