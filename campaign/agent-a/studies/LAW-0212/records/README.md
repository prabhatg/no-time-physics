# Can two materials measure time and length without calibrated gains?

[Frozen plan](plan.md) · [Prior records](../../LAW-0211/records/README.md) · [Lean](Transfer.lean) · [Sampler](panel.py) · [Raw scores](shots.csv) · [Checks](check.py) · [Totals](check.log) · [Exploratory mechanism](mechanism.py) · [Replay](replay.sh)

**Only with a restriction on how the standards change.** Opposite logarithmic shifts in two materials cancel exactly in the ideal phase ratio. A shared shift is invisible even with both quadratures and unlimited samples. A second challenge matches all single and two-shot laws, yet changes three-shot coincidences and the memory entropy.

## Clock and arm as separate local records

Use LAW-0211 label exchange. One excitation on each of two rails is in the equal superposition of label assignments 12 and 21. Translation of one rail with phase difference φ, followed by a swap measurement, gives mean cos φ. An analyzer phase of π/2 with chosen sign gives sin φ. For space, trace over independent uniform momentum detunings of full width w in each co-propagating packet. Both means acquire the same factor sinc²(w x/2) for translation x. For the clock the second rail is stored in degenerate memory and the first splitting is active between two local triggers. Timing visibility is one. The two quadratures require distinct preparations. Assume real positive visibility, the correct sign convention and no differential marking phase.

Take reference interval r, target x and material splittings a,b. The four phase readings are ar, br, agx, bhx. Use distinct pairs of materials for time and space. For ideal unwrapped readings,

    estimate = √[(agx)(bhx)/((ar)(br))] = √(gh) x/r.

The reader extracts angles with atan2 on empirical quadrature means. No material gap, gain or target enters the estimate. At gh=1 this is exact in the unquantized infinite-sample limit. The [Lean proofs](Transfer.lean) exchange and unique show cancellation and positive uniqueness, and Z3 checks necessity and a 1% product perturbation. One material alone biases the ratio by g. Absolute units still require a separate input. The phase law uses ℏ=1, the massless packet uses c=1, and neither follows from these records.

- For duration, take r=.96 or log(2)/.00011638 and x=r/√2 for a prescribed moving laboratory comparison. Material splittings are 1/3000 and 1/3750.
- For distance, use a separate reference arm r=.18 and target x=.24 with spacings 5 and 4 and w=1. Assume common-mode free flight cancellation and simultaneous recombination in the lab. The dimensionless 4/3 is the target. Multiplying by .18 to obtain a length requires supplying .18.

**Physical realization and cost, exploratory.** [After scoring](follow.md), consider the number-conserving two-mode clock Hamiltonian u†Hu with H=diag(a,b) and u the annihilation doublet. Use coherent lower states with zero excitation energy and a reference memory. Couple a static perturbation by H′=SᵀHS with real det S=1. The positive eigenvalue product is fixed even for mixing, provided preparation and measurement track the new eigenmodes. S=diag(√g,1/√g) implements the tested case g=6/5. The same construction on a separate generator of forward momentum spacings realizes the arm model. This is an imposed constitutive law. A passive change of basis cannot implement the example because the traces differ. A physical drive or device must change the splittings. [Exact arithmetic](mechanism.log) gives a change of 1/45000 energy for the doubly excited clock, and 1/3 momentum for the two upper arm labels together. The apparatus supplies compensating work and recoil. These are diagnostic differences, not the total preparation energy.

**Common shift attack.** Replace both gains by 5/4 times themselves and the target x by 4x/5. Change the target packet width by 5/4 in the spatial test. Leave the reference unchanged. Every phase, visibility and hence every record probability is preserved conditional on the same delivered opportunities. This can be done on either channel alone. The two 10% success bands are disjoint since .88 < .90. Even a randomized reader has worst-case success at most 1/2 for that channel. Lean hidden, overlap and globalScale and the Z3 witnesses check the algebra. Equivalent global changes to all spacings and inverse changes to all intervals also preserve the reference. A genuinely invariant third standard compared to the two local splittings could detect a factor 25/16 in the target product. Another equally drifting standard cannot. This rival challenges inference from the new parity records. It does not match an external trajectory or an old packet experiment re-run at the changed span. The inherited record generator is conditioned on, not rebuilt.

## Numerical test on every inherited opportunity

Keep [all 2,624 rows](echo.csv) including blank and lost preparations. At every offered S or M prepare both materials and at every R both materials on each of two arms. Unlock readout only for the inherited s,w and positive+negative tags respectively. Alternate cosine first and sine next on accepted tags. All angles must lie in (0,π], with empty quadratures and vanishing vectors blank. Every blank counts against success. The two thresholds are ≤10% relative error and ≥90% of the full group. The [independent angle check](check.py) reconstructs from a normalized cosine with Arb arithmetic. Quantize each positive probability to the nearest multiple of 1/P, P=2147483647, for the correlation test. Arb verifies each rounding. Draws are numerical. The binomial sampler uses the floating representation of that rational. The exact probability statements concern the ideal discrete model.

| Long panel and mass | Single A time / arm | Two materials time / arm / joint | Pairwise rival time / arm / joint |
|---|---:|---:|---:|
| Fixed 256, 1.99 | 7 / 0 | 4 / 1 / 0 | 6 / 1 / 0 |
| Fixed 256, 1.50 | 3 / 0 | 3 / 1 / 0 | 5 / 0 / 0 |
| Poisson 256, 1.99 | 4 / 0 | 10 / 3 / 0 | 9 / 1 / 0 |
| Poisson 256, 1.50 | 1 / 0 | 6 / 0 / 0 | 5 / 1 / 0 |
| b16, 32, 1.99 | 4 / 2 | 28 / 24 / 24 | 28 / 25 / 25 |
| b16, 32, 1.50 | 5 / 4 | 31 / 26 / 25 | 29 / 25 / 22 |
| b64, 32, 1.99 | 0 / 0 | 32 / 32 / 32 | 31 / 32 / 31 |
| b64, 32, 1.50 | 0 / 2 | 31 / 29 / 29 | 31 / 30 / 30 |

The high exposure clears the joint gate with reciprocal gains. At b64 the common shift attack gives zero successes in each affected channel for either mass and either sampling law. Every short row is blank. These are realized scores on synthetic records, not success probability bounds. In shots.csv, h=0 denotes independent and h=1 correlated samples. x0…x15 are positive counts in [plan order](plan.md), cosine then sine. Outcomes 1/0/−1 mean hit/miss/blank. hiddenT and hiddenL rescore the same observations against each shifted truth. They can be activated separately.

## Pairwise indistinguishability and entropy

For each setting in each row let m be the quantized positive threshold. Draw independent uniform residues A,B modulo prime P and report a plus on accepted index j if (A+jB) mod P < m. Use fresh A,B for every setting. For i≠j below P the map to the two residues is bijective by its nonzero determinant. Lean pair proves injectivity over any field. Finite counting gives the joint uniform law, so every pair of output bits has exactly the independent distribution. This rival is a classical detector with memory programmed for the chosen probabilities. It need not arise from independent quantum probes.

For three consecutive readings let the endpoint residues be X,Z. The middle is (X+Z)/2 in the field by Lean triple. When m<P/2 and X,Z<m, a middle plus occurs exactly for endpoints of equal parity. The probability is ⌈m²/2⌉/P². The long rest A cosine has m=641308975. A triple plus has probability **.04459076** versus **.02663253** independently. Small prime exhaustive tests check this counting. An exploratory midpoint test with 10,569 independent triples suffices by Chebyshev for ≤5% error on either side. Overlapping triples do not meet that premise. Only 32 and 31 rows per b64 panel support an independent first triple, so this comparison needs more preparations. A quadratic polynomial in j with three independent coefficients would also match triples by Vandermonde interpolation. One more check does not guarantee independence.

| b64 long | Clock pair attempts | Arm pair attempts | Delivered bits | Independent entropy, bits rounded down | Correlated upper bound, bits |
|---|---:|---:|---:|---:|---:|
| 1.99 | 692172 | 938888 | 527208 | 292222 | 31744 |
| 1.50 | 671964 | 910200 | 336138 | 185265 | 31744 |

Attempts are 2(S+M) and 4R in addition to the parent apparatus, one exchange pair per attempt. The delivered string has independent entropy Σ n H₂(m/P) conditional on masks under the first model. The second is a function of at most 32×16 pairs of residues so its entropy is at most 32×16×62 bits. These are bounds for full ordered records, not for the count summaries alone. Reversible isothermal erasure without side information would export at least the actual entropy times k_B ln 2. The low entropy upper bound does not set a heat lower bound. Pumps, alignment, trigger switches, motion, storage, phase controls, auxiliary counters and thermal bath are supplied. The scheme does not derive autonomous gates.

Causal counts set availability. Time ratios require trigger records and an assumed clock Hamiltonian. Arm ratios separately require phase records and assumed spatial generators. The entropy comparison uses those same windows and geometry. A fundamental metric with matching statistics remains allowed throughout. Run bash replay.sh with the parent Lean, LEAN_PATH and Python environment.
