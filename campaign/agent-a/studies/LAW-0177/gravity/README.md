# Gravity and cut records on the full fan

**REFUTED in scope.** A heat projection of the actual U(1) flux covariance fails the area and contact test at **every** density. The inherited finite crossing density also requires selection. **VERIFIED on the circuit.** The lower-edge entropy is extensive in arms. Coarser boundary records can lose most of it. **UNRESOLVED** Typical entropy per physical area, modular stress, backreaction and Einstein normalization.

Internal independent challenge to B's #388, steps 3 and 7. Received the gates and fan from the parent, and the previous heat rule and targets. Independent implementation. [Frozen design](protocol.md), [numerics](cut.py), [scores and versions](cut.log). Run `bash replay.sh` with Lean 4.19.0 in PATH and parent requirements.

## What crosses the cut?

**CONDITIONAL on external geometry.** Unit-density Poisson points in flat 3+1 with horizon x=t and a marked t=0 section. Count pairs from x>t to x<t before the section, base depth ≤L, per unit transverse area. A time difference u and spatial displacement of length r≤u allow a base x interval of width u−Δx, angular mean u. Integrate over base time. All comparable crossings give

$$
4π\int_0^L (L-u)u\int_0^u r^2\,dr\,du=2πL^6/45 .
$$

For links insert the empty-interval probability exp[−π(u²−r²)²/24]. Substitution v=u²−r² gives the inner integral divided by u tending to √6/2 by dominated convergence. Thus all links grow as πL⁴/√6. Requiring exactly one successor before the section instead inserts exp(−πs⁴/3) for base depth s. This yields

$$
(4π/15)\int_0^L s^5 e^{-πs^4/3}ds \longrightarrow a=\sqrt{3}/10 .
$$

At L=4 these densities are 571.91, 249.20 and .173205 respectively. The [earlier estimator](../../LAW-0175/equilibrium.md) counts **one-successor molecules**. Neither an arbitrary link nor a comparable pair need carry entropy. Even the full circuit leaves an isolated two-event order at zero flux. Counting crossings as independent active modes is a test assumption.

## Exact cut in a finite order

**VERIFIED analytically.** One bottom, m incomparable middle events, one top. Every comparable pair carries a rotor. Only the top kicks, with unit weight per arm. The bottom-to-top rotor is present even for m>3. Its open count m never enters the two leg weights. Let Uᵢ,Vᵢ be lower and upper edges and T the direct edge. Before the top rotation, the wavefunction is a product over arms of f(Vᵢ Uᵢ T⁻¹), with f(g)=exp(iκ Re tr(g)) up to a constant. The rotation acts within the upper subsystem. This is an evolved preparation with no ground-state condition.

For U(1) the flux labels are (n,n,−Σnᵢ) on (lower, upper, direct), independent nᵢ with pₙ=Jₙ(κ)² by Fourier expansion. Upper labels identify every lower tuple, giving Schmidt entropy mH(p). More generally, trace over V and T. Haar invariance absorbs T into each V independently by cyclicity. Expand f in irreducible characters with coefficients bᵣ. Matrix orthogonality gives each lower-edge eigenvalue |bᵣ|²/dᵣ² repeated dᵣ² times. This uses the full edge Hilbert spaces. Restricting to representation labels drops the matrix term.

| Group at κ=.5 | Label nats per arm | Additional matrix nats | Total |
|---|---:|---:|---:|
| U(1) | .45792442 | 0 | .45792442 |
| SU(2) | .58847534 | .32422999 | .91270534 |
| SU(3) | .46703469 | .26798175 | .73501644 |

**CONDITIONAL numerical values.** SU(2) character integration with Haar weight 2 sin²φ/π gives |b_d|=d|J_d(2κ)|/κ. SU(3) uses Taylor powers of (χ₃+χ₃̄)/2 with the fundamental and conjugate tensor-product recurrences. Dimension and Taylor cutoffs 24 and 36 agree to 10⁻⁸, as do U(1) winding cutoffs 10 and 16. These are numerical refinements. No non-Abelian contact follows.

**VERIFIED window dependence.** Any k lower edges give kH(p), independent of permutation. Per upper rotor the full U(1) value is mH(p)/(m+1). Assigning arm density a would give aH(p) nats per area, an imposed mapping. Pairing without discarding is invertible. Recording only each pair sum gives H(p*p)/2=.35870480 per arm, losing the distinction between (−1,1) and (0,0). The direct rotor alone gives H of the m-fold convolution, .03841345 per arm at m=64. Adding uniform unit-bin jitter and maximizing differential entropy at fixed variance bounds that total by ½ log[2πe(mκ²/2+1/12)], hence zero per arm asymptotically.

**VERIFIED first variation.** For fixed m and normalized changes on the same support, δS=Tr(δρ K), K=−log ρ at the reference state. Here K sums −log pₙ over arms. Bessel tails permit differentiation at .5. The centered step 10⁻⁵ gives 1.29371812 per arm per κ with discrepancy below 6×10⁻¹¹. No physical temperature, time or stress tensor is identified.

## Same regulator, stronger obstruction

**CONDITIONAL projection.** Divide the upper U(1) flux covariance by κ²/2. Each independent arm contributes a difference column between its upper edge and the common direct edge. The resulting star Laplacian has positive eigenvalues 1 (m−1 copies) and m+1. Adopt [LAW-0176](../../LAW-0176/gravity.md) per generator, excluding zeros, with s₀=1/(4π), D(s)=Σ exp(−sλ)/A, D₀=D(s₀), C=−½∫ from s₀ to infinity D(s) ds/s and W=2+12C. This imports the subtraction and two polarization units.

| Projection | D₀ | C | W |
|---|---:|---:|---:|
| One eigenvalue 2 per molecule | .14772 | −.12243 | .53084 |
| Twice that density | .29544 | −.24486 | −.93832 |
| Fit contact, density .707363 | .60328 | −.50000 | −4 |
| Fit D₀, density 1.172520 | 1 | −.82880 | −7.94555 |
| Fan m=64, density a per arm | .15747 | −.17321 | −.07856 |

**VERIFIED analytical extension.** All these spectra have positive-mode mean 2. For any mean ≤2 the decreasing weight exp(−s₀λ) can only lower the mean. Jensen gives D(s)/D₀≥exp[−2(s−s₀)] for s≥s₀, so −2C/D₀≥exp(2s₀)E₁(2s₀)=1.6575924. This rules out even 1% joint agreement without a mode cap. Freeing both eigenvalue and density to 5.464087 and 1.544682 fits both targets but gives D(2s₀)=.647382 against .5. The plane spectrum remains possible only with extra input or a different microscopic derivation.

[Lean](Fan.lean) checks neutral, injective, directPerm, leafModes and radial over integer lists. Neutrality required an explicit arithmetic tactic after simplification. [Z3](verify.py) checks two heat exclusions using the Arb bound, the paired-flux collision and invertibility with the difference retained. Neither tool proves the continuum limit.
