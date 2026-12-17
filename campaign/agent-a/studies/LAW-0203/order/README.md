# What a larger count sample can and cannot settle

**Certified finite records.** Separating the moving clock from the radar reference costs another independent count. The disjoint calibration identifies dimension in 245/256 new synthetic histories, but only four pass dimension, duration, radar, lapse and thermometer agreement together. With the spectrum from Agent B's review of PR #440, 152 of 187 cases of thermometer agreement give the wrong lapse. **Proved ambiguity implication, certified witnesses.** Even perfect count statistics permit two independent changes of proper readings when the local event production rate is free. A positive physical population law gives a different discriminator from a signed loop.

[Primary plan](plan.md) · [Input hashes](freeze.sha256) · [Panel](panel.py) · [Raw records](data.log) · [Summary](count.log) · [B's spectrum](spectrum.md) · [Shell results](spectrum.log) · [Rival](rival.py) · [Lean](Gauge.lean) · [Replay](replay.sh)

## 1. Calibration without the dimension label

The independent operational audit received the previous masks, generator, comparator and goals. The original files common.py, shared.py, geometry.py and masks.py come from LAW-0202/order. The held-out seeds in [the plan](plan.md) were fixed before scoring. The spectrum and rival tests were separate extensions. The inherited [four-role control](masks.log) still passes duration twice, radar once and everything once on the original eight. That control shared the same moving count between the two readings.

The six new disjoint roles use a random permutation, in units of an eighth of each history. Allocate one each to calibration, station S, moving clock M and moving copy C, two to echo E and two to the two thermal stations together. The inputs include membership labels computed from integerized coordinates, event count n, a closed interval nominally two units long, the paired order relations, an equal-prior dimension menu {2,4}, motion orientation and the speed convention c=1. These are preassigned regions and the echo is a count proxy, with no simulated carrier or independent dynamical reflection. The observer does not read position coordinates. The generator uses a flat causal diamond and a uniform distribution conditional on n.

For b=n/16 disjoint calibration pairs, k unordered comparable pairs favor dimension two if 5^b ≥ 9^(b−k). This is the likelihood test because the probability is 1/2 or 1/10. To derive it, integrate the future interval fraction [((2−t)²−r²)/4]^(d/2) against the normalized radial density 1 or 6r² on 0≤r≤min(t,2−t), then double for either ordering. [Exact integrals](refinement.py) verify both. On each other register use τ=2(count/opportunities)^(1/d̂), with a blank if the count is zero. The time test uses τS/τM. The radar length estimate is τE/2, compared through τC/τE. Both ratio targets are √2 with 10% relative tolerance. The registered forward direction is primary, with opposite motion and the supplied true dimension as controls.

| Panel | Dimension | Duration | Radar | Both | All with original shell | All with new spectrum |
|---|---:|---:|---:|---:|---:|---:|
| Eight inherited | 8 | 4 | 1 | 1 | 0 | 0 |
| 256 held out | 245 | 83 | 48 | 26 | 4 | 4 |

The original shell is the earlier three binary probes. The joint test also requires correct dimension and both thermal gates. Only dimension reaches the 90% target across held-out cases. Giving the true dimension produces 81 and 51 hits with 26 joint geometric hits. Reversing motion gives 55 and 42 with 13 joint geometric hits using the learned dimension. The raw lines retain silence as −1. In 79 duration and 112 radar cases on the held-out panel a needed count is zero.

**Certified ideal sampling benchmark.** For the continuously sampled flat diamond and independently randomized permutation, S, M, C, E counts are independent binomials with probabilities .48^d, .48^d/2^(d/2), .48^d/2^(d/2), .24^d, respectively. The normalized fractions follow from proper interval volumes. Summing the exact masses accepted by the integer comparator at the correct dimension gives the duration and radar success probabilities. Multiplying by each other and by the dimension success probability gives the exact chance of those three gates and an upper bound on all gates. At d=4, n=1024 the bound is below .043960, even before asking for thermal agreement. The echo is empty with probability greater than .427. At d=2 and the same n the bound is below .214. Thus the finite-size failures are unsurprising even in the benchmark spacetime. The ideal calculation averages over independent permutations and points. The actual panel uses deterministic pseudorandom numbers with the same permutation across the two dimensions at each n,r, sorted inputs and 10⁻⁷-grid masks. The holdout table is a count of successes, without a binomial significance claim.

[Summary](count.log) gives lower ticks at 10⁻⁷ for the ideal calculation. Raw panel columns T, L and TL are the two forward gates and their conjunction. Suffix 0 supplies the true dimension. The rev columns repeat the comparison with opposite motion. Temperature columns are lower ticks in the previous shell and are replaced in the separate test below.

## 2. B's spectrum in one positive finite bath

**Certified conditional.** This [extension](spectrum.md) retains both allocations and all blanks. At each of the two sites place 5 Bose modes at mass 1, 8 Fermi modes at 2 and 3 Bose modes at 3. These count positive physical modes. A negative oscillator multiplicity for the middle species would give a negative first coefficient in its independent partition factor. Neither an interacting realization of this spectrum nor its gravitational couplings are assumed to follow from this calculation.

Use steps h=100 and f=round(100·far/near) with halves up. Here far and near are counts in the inherited equal-width Rindler masks. Their ideal volume ratio is two, the target lapse ratio. The counting prescription **feeds** a lapse into the gaps. All modes exchange energy with the same N binary bath units at fixed total J=199N/400. Uniform microcanonical mixing, an energy-free register absorbing parity, absent chemical potentials, and exact ensemble means are assumptions. They cost physical resources in any realization. No additional conserved charge is enforced. At step k the generating polynomial or series of gas weights is

    G_k(x)=(1+x^(2k))^8 / ((1−x^k)^5 (1−x^(3k))^3).

For a mode at energy m k, put y=x^(mk), s=1 for Bose or −1 for Fermi. Its mean occupancy is the coefficient of x^J in (1+x)^N G_h G_f y/(1−s y) divided by that in (1+x)^N G_h G_f. This marks one member of a degenerate species. The ideal canonical inverse temperature in gap units is log(1/mean+s). Take its far-to-near ratio for each mass. This thermometer is deliberately sensitive to backreaction in the finite common bath. Require all three ratios within 10% of two, and the largest divided by the smallest less than 1.01. The exact populations bypass sampling noise.

| N=10⁷ | Readable | Agreement | Correct lapse | Agreement with wrong lapse |
|---|---:|---:|---:|---:|
| Original four roles | 7/8 | 7 | 2 | 5 |
| Disjoint split | 6/8 | 5 | 0 | 5 |
| Disjoint held out | 206/256 | 187 | 35 | 152 |

Under forced f=200 the readings are 2.00174, 2.00855 and 2.01006 approximately. Interpreting the Fermi mode as a Bose mode gives 1.82326. At N=12000, forced readings become 2.98536, 3.45538 and 3.62755. At that size none of the 256 held-out tests passes everything. In [the additional sweep](refinement.md), 10⁷ is the first sampled power of ten from 10⁵ to 10⁸ at which the forced case passes both gates ([results](refinement.log)). This is sensitive to reservoir size and to the choice of canonical thermometer. A calibrated finite-shell inversion could recover the gap input without demonstrating that it measures the real lapse.

[Verifier](spectrum.py) uses integer coefficient recurrences. A small shell is checked by direct enumeration. When J≤20000 all bath coefficients are exact integers. Above that size normalize by binom(N,J), truncate at q=20000 and round successive weights down on the 10⁻⁹⁰ grid. The recurrence multiplier (J−q+1)/(N−J+q) is below one so absolute error through q is at most q ticks. For ρ=J/(N−J+1) and z=.9951, the omitted contribution is at most

    (ρ/z)^20001 · (1−z^33)^−16 · 2^16 · 7.

Indeed every coefficient series for the marked or unmarked gas is nonnegative, every step is at least 33 and the marking factor at z is ≤7. Arb encloses all ratios including these errors. An earlier attempt applied grid rounding to the small bath, losing positivity for rare occupations. The exact small-bath calculation repairs this. In [the log](spectrum.log), r1,r2,r3,wrongBoseR2 are lower ticks at 10⁻⁷. Split records prefix the result by N,d,n,r,near,far and append the all-gates flag.

## 3. Two independent metric rivals

**Analytical construction with certified inequalities.** Fix the external histories in coordinates (t,x,…) with t centered at zero. Compare flat spacetime with g′=Ω(x)²g. Supply an event production rate per proper volume scaled by Ω^−d. The density times the volume element then agrees pointwise, and the conformal factor preserves the causal relation. Conditional on n even the complete coordinate law agrees. Feed the same masks, settings, thermal count rule, occupation law and allocation randomness to each reader. A fundamental metric is allowed regardless of sample size. The freedom to change the local rate is crucial. Imposing a constant known proper density would block this compensation. Metric dynamics, stress of the sampling material, accelerations of supports and an independent proper thermometer are outside the compared record set.

Take a²=.48²/2, u=x²/a² and choose each background separately.

* **Time.** Put Ω=1+8u(1−u)³ at u≤1, and one elsewhere. At x=0 the reference duration is untouched. On x=±t/√2 for |t|≤.48 the proper duration acquires the factor 1+8∫₀¹ w²(1−w²)³ dw=443/315. The echo apparatus stays outside the support.
* **Distance.** Put Ω=1 for x≤.34, Ω=4/3 for x≥.74. Between these use 1+(10z³−15z⁴+6z⁵)/3 for z=(x−.34)/.40. Both moving and stationary clocks remain unchanged. The simultaneous proper length along the x-axis from .74 to .98 increases from .24 to .32. The round-trip light time on the transmitter's clock increases from .48 to .64. Half this time gives the same changed radar length.

The time rival changes the moving reference in the dimensionless radar *ratio*, despite fixing the physical echo arm. The claims of independent changes concern proper durations of the moving clock and proper lengths of the arm. The profiles are C² and positive. [Z3 and polynomial checks](rival.py) cover positivity, cone and density identities, matching jets, affected locations and the integral. **Proved finite statements.** [Lean](Gauge.lean) proves the common-denominator cancellation, coupling for equal records, disjoint 10% bands for truth ratios at least 5/4 and the corresponding sum-of-hit-counts bound for equally weighted finite trials. Consequently any randomized estimator with the identical input law hits the target with probability at most 1/2 in at least one member of each pair. In continuous spaces the final implication uses the same pointwise indicator inequality integrated against the common law. No continuum probability theory was formalized.

## 4. A reading that would discriminate the alternatives

**Certified under the [additional detector model](rival.md).** Assume an independent, stable, locally calibrated bound-versus-edge gap Δ∈{.5,.01} along each path in the same units as the stationary reference. Use a Ramsey quadrature with click probability (1+v sin(Δτ+ε))/2. This imports the rest calibrations 1.50 or 1.99, a coherent reference at two, gate closure, visibility v∈[.98,1], repeatable paths and bounded phase error. A continuum edge need not support such coherence. Registration of every independent binary trial, including zero, is assumed. This would be a new observation. It is absent in the synthetic masks.

The [decision table](rival.log) uses both phase endpoints. Its cycle column is the inverse maximum phase error in cycles, zero denoting no drift. In the range tested, the sine is monotone. If the two phase ranges already overlap, equal visibility makes the responses identical. Otherwise for positive shifted phase use minimum visibility for the shifted lower probability and maximum visibility for the flat upper probability. Tick columns truncate at 10⁻¹² for display. When the shifted lower phase is negative the comparison column is only a witness at .98 visibility. For disjoint probabilities the integer cut divided by 10¹² is the threshold for the empirical mean, higher favoring the shifted model. Let b be its smaller distance to the true probability bands. Two one-sided Hoeffding bounds give total error ≤2 exp(−2Nb²) at a common N, or sum the two contributions at individual budgets, each below .025.

At .001 cycle drift and Δ=.5, 2632 independent attempts on the moving interval and 8588 on the echo interval suffice. The .01 gap is ambiguous at this drift. At .01 cycle drift even the deeper echo test admits coincident readings. Without the assumed range, periodic aliasing permits phases differing by 2π and reflection about π/2. Zero contrast defeats both tests. A freely rescaled local gap Δ/Ω would preserve every phase integral and defeats this discriminator as well. A bare assignment of a mass near each screen is insufficient without a common transport or calibration law.

## Replay

Run bash replay.sh with the parent requirements and Lean toolchain. All synthetic seeds, incomplete readings, controls and the failed low-reservoir check are retained. Exact integer scoring follows deterministic sample construction. Interval outputs and the idealized decision budgets are conditional on the stated reductions. No hardware observations are claimed.
