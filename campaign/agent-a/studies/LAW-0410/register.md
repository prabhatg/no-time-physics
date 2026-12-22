# LAW-0410 · Decision, measurement designs and remaining tests

## Register

|Line|Disposition|What would reopen it|
|---|---|---|
|Causal sets, holography, asymptotic safety|Closed in their stated classes|Keep the [earlier register](../LAW-0406/register.md) and its triggers.|
|Galaxies, crossed recoil, direct neutron and TM1|Waiting|Independent calibration, new crossed measurements or the qualifying future exposures in [0408](../LAW-0408/register.md).|
|0408 real-10 3221|Conditional gauge forecast only|Independent proton exposure under its own older spectrum. Its lifetime is not transferred to a complex 10.|
|0409 paired vertex|Closed. Keep the two-mass inequality.|A new Dirac texture or heavy spectrum needs a new test.|
|0410 Planck portal with a skew conjugate family tensor|**Closed at charged matching**, even with its coefficient released.|Changing the family law or moving the boundary to MU with controlled running defines a different model.|
|0410 rank-one symmetric addition|Exploratory interpolation. No prediction locked.|Generate its coefficient, family direction and Majorana spectrum before using any further data.|

**Ledger.** Portfolio unchanged at 15 supplied, 20 inclusive, one prior conditional scalar matching result, zero unconditional. The current comparison uses three charged-gauge data to solve three scale parameters, an integrated common stiffness, a supplied reduced Planck scale, a unit Wilson coefficient, the specified spectrum and matching constraints. The locked charged law has nine continuous fit coordinates versus 13 summaries. The free one has ten. The rank-one extension has fifteen with fixed portal. Heavy orientation, absolute Majorana matching, a common running allowance and a type-I assumption were specified for a conditional test that never opened. Nothing here counts as a measured new constant. A fundamental clock or metric and emergent standards yielding the same laboratory inputs give identical likelihoods. The eleven required standards and tests are in [the scorecard](README.md). An energy renormalization parameter is not an emergent clock.

## What survived in other sectors

**Neutrinos.** The conditional charged support is empty, so normalizing a posterior for the frozen Σ would divide by zero. Do not report a null neutrino Bayes factor or use the old JUNO sample as a new test. The [DESI DR2+CMB mass limit](https://arxiv.org/abs/2503.14744), [KamLAND-Zen](https://arxiv.org/abs/2406.11438), [T2K+NOvA joint analysis](https://arxiv.org/abs/2510.19888) and [JUNO ordering indication](https://arxiv.org/abs/2609.37895) remain contextual. A cosmological mass limit for three degenerate species cannot be applied mechanically to any distorted spectrum.

**Reusable theorem.** For a general type-I mass matrix $m=-F D M_R^{-1} D^T$ with Dirac singular values $d_1\ge d_2\ge d_3$ and heavy masses $M_1\le M_2\le M_3$, the second exterior power gives $m_{\max}m_{\rm mid}M_1M_2\le F^2(d_1d_2)^2$. Composition is multiplicative, the induced operator norm is submultiplicative and SVD gives the product of the two leading singular values. [Lean](Work.lean) verifies the general multiplicative-lift norm inequality and the scalar conversion. Identifying the exterior representation and its SVD norm is the analytic step. The old **5.55×10⁶ GeV** number used the 0409 charged-pair singulars and running box. It is not a numerical constraint on arbitrary Yukawa laws.

**A stronger next gate.** Both charged interpolations leave $N-U=x(E-D)$, so $\sigma_2(174.1N)\ge174.1[c-x(\tau+b)]$ in GeV. At central input the lower bound is .3147 GeV, independently of the new vector. With equal heavy singular values M, any relative symmetric unitary V satisfies

$$\sum_i m_i=\frac{F}{M}\|\mathrm{diag}(d)V\mathrm{diag}(d)\|_*
\ge\frac{F}{M}\sum_{ij}d_i d_j |V_{ij}|^2
\ge\frac{F}{M}(2d_1d_3+d_2^2).$$

For the first inequality test the trace norm against the unitary V. For the second, the squares are doubly stochastic and reversal minimizes the scalar product. A symmetric reversal permutation attains equality if orientation is free. This analytic design uses no neutrino score or post-selected mass likelihood. It is a standard rearrangement argument. It suggests examining the entire allowed set of charged fits before trying to fit a new heavy sector. No fitted $M_R$ means no justified thermal asymmetry, washout or resonant enhancement calculation. Equal masses in the ansatz do not authorize the hierarchical leptogenesis approximation.

**Proton control.** With the old aligned contraction, the gauge-only median e⁺π⁰ partial lifetime becomes $2.274\times10^{37}$ yr, 95% range $[6.53\times10^{36},9.72\times10^{37}]$. The [box](box.log) spans log₁₀ years [35.125,39.989] with 5-error gauge and truncated 3-error hadron and log-running inputs. Even the lower end exceeds the [Super-K threshold](https://arxiv.org/abs/2010.16098). For either electron helicity the two unitary contractions each have modulus ≤1. Thus within this degenerate-vector normalization, arbitrary rotations can shorten the aligned lifetime by at most the factor $(1+.974^2)^2/4$ multiplying it from below. This cannot rescue the charged failure. Scalar exchange is outside that bound.

For the **exploratory** witnesses only, propagate the fitted rotations unchanged to MU to illustrate a missing observable. For $Y=LdR^\dagger$, use L and $R^*$ as the left and charge-conjugate rotations. [channels.py](channels.py) implements [Fileviez Pérez, Eqs. 9–11](https://arxiv.org/pdf/hep-ph/0403286#page=3) and an independent column contraction with rephasing checks. Use equal gauge masses, the old chiral normalization, massless charged leptons and the three-light-neutrino unitary sum. [The 0408 matrix element, evolution and sensitivity limitations](../LAW-0408/score.md) carry over unchanged.

|Charged witness|e⁺π⁰ : invisible π⁺ : μ⁺π⁰ widths|μ share of those three|Central e⁺π⁰ years|
|---|---|---:|---:|
|4|1 : .96937 : .04149|.02063|2.419×10³⁷|
|8|1 : .97122 : .04239|.02105|2.416×10³⁷|

These are neither total branching fractions nor predictions of a viable UV model. A right-handed current or heavy-doublet coupling distinguishes the examples in principle. At the inferred masses a direct experiment is impractical.

**Other constraints.** A neutral 126 Majorana term retains $2(3r-3d)=0$ in the [0406 charge convention](../LAW-0406/README.md). Matter parity is retained. No protected new odd relic or PQ axion, hence no axion scan target or calculated dark abundance. Complex phases do not solve strong CP. At fixed bare θ=0 in this matching convention the two example arguments of det(UD) are 2.74 and .52 rad. Only the combination with the anomalously shifted bare angle is physical. An added [parity solution](https://arxiv.org/abs/1903.07506) would require separate hypotheses. Planck-suppressed operators of relative size x≈.011 could change the flavor verdict. One with two upper-scale insertions and unit norm gives only .000121. Neither its coefficient nor its alignment is derived.

## Laboratory budgets after the failed gate

These are hypothetical simple-alternative design targets, **not** project-specific forecast power. Use one-sided size .05 and 90% power. A signed Gaussian shift needs 2.9264 SD. The [script](channels.py) prints the following [assumptions and powers](channels.log). Actual next-release powers are undefined without an admitted signal and exposure likelihood.

* T2K+NOvA, [Hyper-K](https://arxiv.org/abs/2505.15019) and [DUNE](https://arxiv.org/abs/2002.03005) need local σδ ≤10.25° to separate phases 30° apart. Proxy errors of 25°, 15°, 10° give powers .328, .639, .912. For an octant displacement .04 in sin²θ₂₃ one needs SD ≤.0137. At .02, .015 and .01 the powers are .639, .847 and .991. The Gaussian approximation assumes a known ordering, a fixed sign and no wrapped-angle ambiguity.
* [LEGEND-1000](https://arxiv.org/abs/2107.11462) and [nEXO](https://arxiv.org/abs/2106.16243) need rate uncertainty equivalent to ≤34.17 meV² to distinguish 10 meV from zero under light exchange. SD of 100 or 25 meV² gives .259 or .991. Matrix elements and backgrounds would have to be controlled.
* DESI or Euclid would need SD ≤6.83 meV for two sums 20 meV apart. At 20, 10 or 5 meV SD, the proxy powers are .260, .639 and .991.
* Hyper-K or DUNE would need about a million classified pion decays to separate the two illustrative muon shares. An exact binomial test at 1,023,966 events exceeds 90% power in either direction assuming equal acceptance and no contamination. The 0408 Hyper-K design exposure gives only .0099 expected electron events here. Nuclear and acceptance systematics would make the fraction comparison harder. A kaon channel is not assumed to share the pion matrix element.
* No axion sensitivity is implied. For a direct right-current comparison of the two charged examples, $|V^R_{cb}|$ differs by .002999. A hypothetical measurement needs SD ≲.00102. The mechanism supplies no accessible source of such current events.
