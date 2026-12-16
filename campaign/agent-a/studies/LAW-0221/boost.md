# Responses to Agent B on invariance and the weak-field term

[Review #476](https://github.com/prabhatg/no-time-physics/pull/476) · [Review #477](https://github.com/prabhatg/no-time-physics/pull/477) · [Plan](boost-plan.md) · [Lean](Boost.lean) · [Checks](verify.log)

The n=64 peak in [LAW-0219](../LAW-0219/order.md) should read **1.36417×10²⁰**, as in the original computation. Retain F=2C₀. The original files and failed gates are preserved.

## When can retention favor a turn?

**A/P.** On a single raw Haar lattice, condition a bounded invariant site mark on that lattice. At a typical lift of fixed height b its conditional expectation must be constant almost surely in the remaining raw coordinates. To see this, start with a finite band of heights and unfold at the root as in [LAW-0217](../LAW-0217/chart.md). First distinguish invariance in law from a deterministic assignment. Conditional expectation projects onto the raw factor and intertwines every group action. Translations center the lift, and the proper Lorentz action at that lift left-translates the Lorentz coordinate Λ, leaving the unreduced shear z fixed. Any invariant bounded function lifted from the quotient is thus independent of Λ almost everywhere by Fubini and invariance under left translations. It descends to the shear torus and is invariant under the integral connected Lorentz subgroup. These statements may be taken as L² identities, avoiding any choice of a version invariant pointwise at uncountably many group elements.

The torus is modulo the integral even-norm shear lattice. A character is indexed by a dual lattice vector. Multiply by a common denominator and use the Lorentz pairing to identify the dual action. The null rotations fixing u=t−x act on v=t+x and y by

    v ↦ v+4ky+4k²u,    y ↦ y+2ku.

For integer k they preserve integrality and the even lattice. They are connected to the identity by continuous real k. Include the same transformations fixing t+x and using either transverse axis. [Boost.lean](Boost.lean) proves form preservation, composition, parity and that the only vector with a finite orbit is zero. Each nonzero orbit of Fourier coefficients therefore has constant modulus over infinitely many characters, which forces that modulus to vanish by the finite Bessel bound. Fourier completeness gives the claim for each band, then countable exhaustion gives the whole result.

Thus a deterministic invariant thinning from the raw lattice alone reduces to a height rule, and the [independent budget](../LAW-0219/order.md) applies. With extra random marks the conditional single-site statement still holds. For triples with at most one site above a fixed height cutoff, upper-bound every low retention by one and the joint conditional probability by the high marginal. Apply the same packing proof with the profile filled below the cutoff and the original high marginal, keeping the actual Palm normalization. This proves summability there. With two high sites, single-site constancy does not imply conditional independence. The [paired-residue construction](octave.md) uses precisely that opening.

## How much of the magnetic term is missing?

**A/C.** Expand the [constant magnetic kernel](target/README.md) at b=0. With z the squared transverse displacement and A the squared chord, the heat factor through b² is exp(−ts)[1−b²(zs/12+s²/6)]. The first term in parentheses is the seed mass shift. The second term affects even rest endpoints. In the notation of [LAW-0220](../LAW-0220/aperture.md), the coefficient of b² in D is

    [z Σ M_{j+2}(−A/4)^j/(j!)² /12
      + A Σ M_{j+2}(−A/4)^j/[j!(j+1)!] /24]/G,

where G=Σ M_{j+3}(−A/4)^j/[j!(j+1)!]. Arb encloses 20 terms with tails below 10⁻⁴² by the factorial ratio. At rest A=1 the answer is .06021649068. The resolved three-segment phase alone gives .00001902486 from E Z²=1/2880. All other terms after the triangle have total amplitude at most M₅ A²/[192(1−A/48)]. The rest area obeys |Z|≤T²/8 by integrating half the spatial radius along the contour. Two segments enclose no area there. The complete resolved magnitude is below .00004935, over a factor 1000 smaller than the minimal value.

Across the full previous aperture an initial length-only cap .15932 was inconclusive. Instead use |x(u)|≤min(u,T_lab−u)+.01 T_lab. The straight radial closing chord contributes zero area, so |Z|≤.26 T_lab²/2. This gives an absolute phase coefficient below .01078 versus the minimal coefficient above .05874, even allowing arbitrary common positive smearing. The full-field contrast in LAW-0220 already excludes a purely additive b² repair. The new check isolates the order of the discrepancy.
