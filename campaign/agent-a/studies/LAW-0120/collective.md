# How much common phase information can a finite reference disclose?

This complementary theorem concerns simultaneous discrimination of a sign that persists across signals. It is a different problem from sequential prediction of a fresh random B outcome. An independent reviewer supplied the finite-strength bound and the asymptotic construction. The derivation is analytic, with exact combinatorial checks and formal support for selected inequalities.

## Operational constraint

Let D=d+1 and use the same pure shared ladder state as in the [model](model.md). Give the decoder m≥1 signal pairs, each (|10⟩+s|01⟩)/√2 with one equiprobable s=±1 shared by all m. Require its effects to commute with each lab's total charge separately, with no extra phase resource. Let J count A signal excitations and n the A ladder charge. In the squared input amplitudes these are independent, J∼Bin(m,1/2), n∼p with pₙ=|cₙ|².

Coherence between different local totals K=n+J cannot affect these measurements. Within each K split the unnormalized pure vector into orthogonal even-n and odd-n parts with squared norms E_K and O_K. Reversing s multiplies the odd component by −1 relative to the even component, since (−1)^(m−J) differs from (−1)^n by a sector constant. The difference of the two block density matrices has eigenvalues ±2√(E_K O_K) on that span. The optimum bias B=2 Pr(correct)−1 is half the trace norm, attained by projecting on the positive and negative eigenvectors. Hence

    B_m = Σ_K 2√(E_K O_K) ≤ 2√(p_even p_odd).

The upper bound follows by Cauchy and equals the pure reference trace distance under the phase reversal (−1)^n. It is strict for finite m when both parities occur, since the lowest occupied K has only one parity. This tests an internal half-cycle phase inversion. No spatial rotor law is inferred. At m=1 the sum reduces to Σ |cₙ cₙ₊₁|. A phase-incoherent reference gives zero even with many signals because the surviving sign is then global in each fixed n,K block.

The bound is achievable under the measurement constraints with one-way classical communication. Within K the two states have a common matched A/B basis indexed by n and a binary string of m excitations. A measures a Fourier basis in that degenerate space and sends its outcome. B undoes the known diagonal phases on its matching basis. This leaves two pure alternatives with the same overlaps as in the original sector. B performs the corresponding two-state test. This communication is forbidden in the two-station forecasting comparison. Unrestricted quantum pooling that conserves only the sum of A and B charges also invalidates the bound, since it can recombine a single split signal directly.

## A finite lower bound and the optimum exponent

Let z_K=E[(−1)^n | K]. Then B_m=E√(1−z_K²). For 0≤t≤1, (1−t²)/2 ≤ 1−t ≤ 1−t². Thus

    E z² /2 ≤ 1−B_m ≤ E z².

Represent n by d signs with n negatives and J by m independent fair signs. The product of the first d signs is (−1)^n. Let F be the sum of all products of d distinct signs from the combined list of d+m. F depends only on K. Conditional on the first d signs, every term involving a fair sign averages to zero. Therefore E[zF]=1. Distinct subsets of the fair signs give orthogonal products. For a particular subset of d−i fair signs its coefficient has absolute value at most binomial(d,i). Consequently

    E F² ≤ L = Σᵢ binomial(m,d−i) binomial(d,i)²,
    1−B_m ≥ 1/(2L).

Choose pₙ=binomial(d,n)/2^d. Then all d+m signs can be taken fair and exchangeable. Conditional on K, the original product has expectation F/binomial(m+d,d). Orthogonality gives E F²=binomial(m+d,d), hence E z²=1/binomial(m+d,d). For fixed d≥1, the fourth moment of F is O_d((m+d)^(2d)), since only quadruples of subsets in which every index occurs evenly survive. At most 2d distinct indices occur. Using 1−√(1−z²)−z²/2=(1−√(1−z²))²/2≤z⁴/2 gives the same leading term as the lower bound. Thus for **fixed d≥1 and m growing**, optimized over the stated preparations and allowed decoders,

    minimum sign error ∼ d! / (4 m^d).

D=1 instead gives error 1/2 for all m. The binomial reference attains the asymptotic optimum. The sine state solves the one-pair optimum. We make no finite-m optimality claim for the binomial profile.

For uniqueness among fixed probability profiles, repeat the product argument at subset size ℓ<d. The numerator in Cauchy becomes the square of the coefficient of x^ℓ in Σ pₙ(−1)^n(1−x)^n(1+x)^(d−n). A nonzero coefficient forces deficit at least of order m^(−ℓ). To achieve order m^(−d) the polynomial must therefore be x^d, since its leading coefficient is one. Substitution y=(x−1)/(x+1) gives Σ pₙ yⁿ=((1+y)/2)^d. This identifies probabilities only, with no restriction on phases accessible to the decoder.

## Why a perfect reusable reference cannot reveal this sign

Suppose a unitary preserves local charge with sharp local ancillary charges and returns the same **pure** reference for both signs. Purity forces factorization on each output. By linearity this remains true for the even and odd signal parity superpositions of the two inputs. In each case the generating polynomial of total A charge factors into the reference polynomial times the rest polynomial, initially and finally. Conservation equates these polynomials. Cancel the nonzero reference polynomial. The two rest alternatives still occupy disjoint local charge parities, so an invariant readout on the rest cannot see their cross term. Its sign bias is zero. This covers exact pure return with a separate recorded answer. It does not rule out approximate recovery or strategies retaining correlations with a mixed reference.

## Checks and scope

[147 comparisons](collective.csv) use exact rational probabilities for flat and binomial profiles, rationalized floating-point amplitudes for the sine profile, and 55-digit decimal square roots. The exact second moment and binomial identities are checked by [the evaluator](collective.py). For D=4, m=256 the binomial sign error is about 8.73×10⁻⁸. It requires 256 jointly processed pairs carrying the same sign. It says nothing about 256 successive independent forecasts. At m≤8 the two-dimensional block trace norms were also diagonalized. The non-asymptotic bound, proof of the limit, and pure-return theorem are mathematical arguments. Lean checks the underlying finite Cauchy and square-root inequalities in cleared integer form.

Background includes [Bartlett, Rudolph, Spekkens and Turner, Sec. IV](https://arxiv.org/abs/quant-ph/0602069), [reference frames and superselection](https://arxiv.org/abs/quant-ph/0610030), [White, Vaccaro and Wiseman](https://arxiv.org/abs/0807.0064) and [Paterek and colleagues](https://arxiv.org/abs/1004.5184). The one-signal sine optimization is an established benchmark. The absorption rule and its cutoff are device-specific. No literature priority is asserted.
