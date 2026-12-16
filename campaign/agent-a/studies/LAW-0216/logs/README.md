# Do the three logarithms determine an infrared length?

[Forecast after review #467](plan.md) · [Lean](Band.lean) · [Arb and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**A conditional link between two logs survives.** The exponential mixture in LAW-0214 itself generates the critical cubic spacing law asymptotically. The exposure of a Poisson diamond remains independent, and no horizon length follows. This argument uses supplied volume and spacetime dimension. It yields no absolute duration, length, vacuum energy or cosmological prediction. A fundamental metric remains allowed.

## Sharp unthinned band

Let p>0 almost everywhere on 0<a<r≤ε, with both costs finite, and write

    A = ∫ p/r⁴ dr,    D = ∫ r²/p dr,    L = log(ε/a).

**Proved in Lean using Mathlib.** Band.bandLog integrates the reciprocal, and Band.pos establishes positive spacing almost everywhere on the interval. Band.bound proves AD≥L² with equality exactly when p=c r³ almost everywhere for some c>0, assuming D>0. In the nondegenerate band D is positive since the integrand is positive almost everywhere. The deficit AD−L² equals D times the integral of (p−c r³)²/(p r⁴) at c=L/D. Band.cubic gives A=cL and D=L/c. Equality optimizes their product. This does not identify the minimum of either factor taken alone.

**Analytical transfer.** For the [unthinned shell ensemble](../../LAW-0215/shells.md), the law at an event differs from the ordinary law by the site intensity r⁻⁴. With p normalized on the band, c=4/(ε⁴−a⁴), and Z=E_p r⁴=(ε⁴+a⁴)/2. Holding ε fixed while a goes to zero keeps c and Z bounded above and away from zero. An ordinary bounded window of positive volume v has count second moment at least v² A/Z by conditioning on spacing. The [independent boost bound](../noise/README.md) at h=1 and q=2 gives an upper bound of constant times (1+A)/Z. The mean v/Z stays bounded. For an event-conditioned detector patch intersecting the cone away from its tip, the absolute timelike row mass has second moment comparable to D near zero. Indeed the number of unit timelike directions is at most a constant times r⁻² by packing, with mean bounded below by another constant times r⁻² by unfolding. Each weight has magnitude comparable to r³/p near zero for nonzero f(0). The null component can use bounded conditional row mass with coefficient proportional to r², normalized for this band. Thus the two second moments grow as Θ(L) at fixed ε. The exact coefficients c and 1/c refer to the integrals, with geometry and target factors needed for physical moments. Finite lower cutoff omits the interior layer with 0<σ<a². A finite band alone cannot give the entire smooth response. Thinning changes the cost estimates.

## A shared asymptote with the old response control

**Exploratory analytical identification after the freeze.** In [LAW-0214](../../LAW-0214/density.md) the exponential control uses s=2k√U, k²=2π/3, U exponential of mean one. Density equals s⁻². Set the effective spacing r=√s and define ε⁴=4k² in those units. Then

    U=(r/ε)⁴,   p_exp(r)=(4/ε⁴) r³ exp[−(r/ε)⁴].

This is the density of mixture weights. Interpreting it as the spacing law at an event requires an additional identification. It is asymptotically cubic at small r, with a soft upper cutoff. On [a,ε] use the original density without renormalizing it. With δ=(a/ε)⁴,

    A_exp = ε⁻⁴ ∫_δ¹ exp(−u) du/u = (4/ε⁴)L + O(1),
    D_exp = (ε⁴/16) ∫_δ¹ exp(u) du/u = (ε⁴/4)L + O(1).

Subtracting 1 from either exponential leaves an integrable remainder at zero. Their product approaches sharpness in relative terms. The LAW-0214 clipped mixture has an atom at a and a tail above ε. Both add bounded costs to A_exp. Hence the leading count factor is precisely the response approximation coefficient

    (4/ε⁴)L = [3/(8π)] log(1/δ).

Here δ is the designed error allowance, and the identification comes from that particular clipping prescription. It is free to vary. The mean-one exponential response also failed the campaign's historical wave test. No equality of actions or of event-generation mechanisms follows.

## A distinct diamond exposure

**Analytical with Arb evaluations.** [LAW-0215](../../LAW-0215/records/README.md) gives the mean number of incoming links in a diamond as 3√(πλ)−3 log λ−3γ+O(λ⁻¹ᐟ²), where γ is Euler's constant and λ=πnT⁴/24 at density n and duration T. Even imposing λ=1/δ=(ε/a)⁴ by hand gives a leading area term 3√π(ε/a)² and a subleading **negative** term −12L. Holding the band and tolerance fixed, doubling the exposure multiplies λ by 16 and changes the measured mean. The other two costs remain fixed. This is an independent control at the same density.

| Imposed ratio ε/a | Leading response cost | Clipped cost | Diamond mean | Diamond log contribution |
|---:|---:|---:|---:|---:|
| 2 | .33095 | .38511 | 10.555 | −8.318 |
| 4 | .66191 | .71261 | 66.544 | −16.636 |
| 16 | 1.32381 | 1.37428 | 1326.231 | −33.271 |
| 256 | 2.64763 | 2.69809 | 348410.333 | −66.542 |

**Z3 counterexample to uniqueness.** For the normalized pure cubic band, fix even Z=1 so the ordinary intensity is one, in addition to leaving the gravitational normalization B=8 log(2)/3 and M_P²=B/(2π) untouched. The fourth-power pairs (a⁴,ε⁴)=(2/17,32/17) and (2/257,512/257) give ratios 2 and 4 with exactly the same normalization and fourth moment. Z3 verifies simultaneous feasibility and excludes equal upper endpoints under both ratios. This example tests the stated normalizations alone. Neither ratio is a fit to a cosmological observation. Without a rule fixing exposure and tolerance independently of the target, the conditional Hubble comparison is inapplicable.
