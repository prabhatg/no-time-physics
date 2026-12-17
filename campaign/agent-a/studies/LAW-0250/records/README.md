# A clock and a path test from squeezed pairs

**Two matched bins can reveal relative pair coherence without an absolute pump phase.** Joint pair counts before mixing cannot. With supplied mode matching, a reciprocal optical route and two frequency bands, the sign records recover both a duration ratio and a propagation phase. An internal phase shifter duplicates the propagation reading exactly. The added parity setting rejects a broad separable rival but still cannot distinguish a globally phase-randomized pump.

[Design](plan.md) · [Added test](parity.md) · [Lean](Pair.lean) · [Arithmetic](test.py) · [Bounds](results.log) · [Simulated readout](sample.py) · [Count histograms](sample.log)

## Independent instrument challenge

I received the pair proposal and earlier record tests. The source here is an accessible analogue. A homogeneous axial instability with negligible interactions mixes opposite wave vectors, giving a two-mode squeezed vacuum in a quadratic description. Choose two matched bins A,B prepared with the same mean occupation n. For each bin use

    |ψ(φ)⟩ = √(1−w) Σ_j w^(j/2) exp(i j φ) |j,j⟩,     w=n/(1+n).

The two local modes in a bin are the + and − partners. The joint number law survives a complete phase randomization of either bin. Independent randomization gives a separable number mixture across the two receivers. A common phase twirl instead preserves all coherence at fixed total pair number. All the proposed settings commute with this total number before loss, so the common twirl is exactly invisible. This rules out recovering an absolute birth phase. The history of a single amplified cosmological mode supplies neither a matched second bin nor a demonstrated converter to optical photons.

At each receiver mix A,B with a balanced beam splitter. Read two threshold detectors. Record +1 or −1 for only the corresponding port firing and zero for both firing or neither. Store the product across the two receivers for **every** preparation. Equal independent loss with efficiency η commutes through the mixer. Each port additionally has an independent dark probability d. For pair phase δ including mixer offsets, the opposite-receiver port pair with sign product s has single-mode occupations ηn and squared anomalous covariance η²n(n+1)(1+s cos δ)/2. Its no-click probability is the vacuum overlap of a two-mode zero-mean Gaussian times (1−d)². The Gaussian Husimi covariance determinant is [A−s B cos δ]². See [Quesada, Arrazola and Killoran](https://arxiv.org/abs/1807.01639) for threshold measurements. Inclusion-exclusion cancels both single-port marginals, giving

    B=η² n(n+1)/2,    A=(1+η n)²−B,
    E[X₊X₋]=4(1−d)²B cos δ / (A²−B² cos² δ).

The independent twirl gives zero. An independent exact Fock calculation at δ=0,d=0 sums the squared threshold-difference operator through total number 21, verifying the peak .22401434 within the tail. It uses the maximally correlated bin index at fixed total and real balanced mixers. Independent signs alone are fair. Keeping only detected coincidences would change the estimand.

## Reading two quantities

Start and release markers control storage. A relative mode splitting Ω advances each A partner against B during storage. Give one partner a calibrated extra round trip L in either A or B. With a common linear dispersion and after compensating static delays, the phases in cycles are r(u±v), u=Ωτ/π and v=kL/π. The two bands have ratios r=1 and 16/15 for both the splitting and the wave number. In each routing measure offsets zero and −π/2 using matched local references. Interference requires overlapping envelopes and indistinguishable bins except for the label mixed by the optics. Translating the whole pair gives zero propagation phase because its opposite momenta sum to zero. Routing just one partner is essential.

For u=2.15, v=.35 and nominal d=.0005, the held-out upper-band cosine and sine expectations are (−.11143,−.19354) and (.19585,−.10735). With the frozen nuisance ranges, divide each estimate by .223. Including phase error and .003 sampling uncertainty, each Cartesian error is <.046. The angle error of the reconstructed unit vector is <.011 cycles by the tangent bound. For each path, multiply the wrapped band difference by 15, selecting its lift in [−.5,14.5). Both actual path sums lie in [0,14], so this gives a coarse error ≤.33. Choose the nearest lift of the first phase. The total ambiguity .33+.011 is below half a cycle, hence the recovered sum has error ≤.011. Taking half sum and half difference preserves this bound for each estimate.

One band is periodic in each sum. Both bands still allow (u,v)→(u+7.5,v+7.5) outside the window. An unknown frequency-dependent source phase proportional to r aliases u exactly. A local internal delay equal to the proposed propagation phase aliases v in both routings. Gate records require an ordered stream of preparations and matched storage. Event **counts** estimate phase statistics. They do not set seconds or metres. Independent frequency and dispersion standards, a bracket on the phase lifts, a trusted path intervention, and a phase origin are supplied. A fundamental metric with identical records survives.

## Exploratory entanglement challenge

Allow any two-receiver separable quantum state with unknown multipair tail, independent of setting choices. Assume trusted local analyzers with the same pure loss before all setting choices, no cross-talk or hidden ancillary input modes, and dark probability ≤10⁻⁵ per port per gate. For one receiver the sign observable X is a contraction. The B-mode parity Z reverses the sign of the B operator and swaps the mixer ports, giving ZXZ=−X. Equal dark rates preserve this symmetry. The variance of xX+zZ, at x=⟨X⟩,z=⟨Z⟩, implies x²+z²≤1. Cauchy and convexity then give the separable constraint

    W = −⟨X₊X₋⟩ + ⟨Z₊Z₋⟩ ≤ 1.

Use the lower band, plus routing and zero mixer offset for the negative peak. In a fresh setting split B at each receiver into D=32 equally weighted vacuum-fed ports with threshold readout. Count the occupied ports K and take (−1)^K. Let p₂,p₃ be the local probabilities of K≥2, K≥3. At least two post-loss photons give two or more clicks with probability ≥31/32. At least three yield ≥3 with probability ≥31·30/32². For exactly two, collision probability is 1/32. Therefore the local parity error probability is bounded by

    p₂/31 + p₃·32²/(31·30) + 32 d.

This includes arbitrary higher numbers and dark clicks. Subtract twice the sum of both local error budgets from the measured W, plus simultaneous sampling allowances. No calibrated number tail is required to test a rival. For the proposed source only, propagate j paired quanta with conditional independent port occupation transitions k→k+1 of probability η(1−k/D). Sum geometric probabilities through j=13 and enclose the remainder by w¹⁴. The [Arb calculation](results.log) includes dark events, twice the sampling allowance for prediction plus inference, and gives **more than .010 margin** above the separable bound. Device dependence is decisive. A setting-dependent source can send different product states for the two measurements, voiding the argument.

## Resource ledger and reproducibility

Use 2.5 million independent preparations per setting, eight phase settings plus one parity setting. For 13 bounded means (eight phase products, one parity product and four tail probabilities) Hoeffding and union give failure ≤26 exp(−2500000·.003²/2)<.00034. This is a sufficient mathematical design, not measured error. The [exploratory synthetic trial](sample.log) uses n=.25, η=.80 and d=.00001, exact phase settings, and NumPy seed 250. Each phase row counts all 16 no-click bitmasks with low bits for the first receiver. Each parity row counts a nonempty histogram cell indexed by the two counts. The ideal parity simulation truncates at j=30 and renormalizes, omitting probability .2³¹ per preparation. The decoder receives only these histograms. It gives u=2.15001212, v=.35017915 and guarded W=1.03987993. This is a synthetic consistency check. There is no astronomical or detector likelihood.

For an illustrative Ω=2π×193.5 THz and k=Ω/c, τ=5.556 fs and L=.27113 μm. The conditional errors are ≤.0285 fs and ≤8.53 nm. The supplied .002 rad calibration demands a round-trip arm-length control of .231 nm at 206.4 THz if it consumes the entire phase allowance. [NIST](https://www.nist.gov/publications/superconducting-nanowire-single-photon-detectors-98-system-detection-efficiency-1550-nm) demonstrated 98.0±.5% system efficiency near 1550 nm. Reaching 80% overall at nominal 98% permits about 18% other loss. The quoted absolute uncertainty is 2.5 times our .2 percentage point requirement. Matching all paths, ports, dark rates and both bands remains open. With carrier frequency equal to the assumed splitting in each band the mean signal energy is 2.97 pJ over 22.5 million preparations. Pump, phase references, frequency conversion, storage, switching, path supports, cooling, detector resets and recycling require additional work. There is no cost-free reference or absolute clock.

Run `bash replay.sh` or `bash replay.sh --skip-lean`. Eleven Lean identities and inequalities, three Z3 exclusions and five witnesses check algebra, phase aliases, unwrap and the separability comparison. Gaussian evolution, optical trusted-device assumptions, probability bounds and anticommutation are analytical. Arb at 170 bits bounds arithmetic. The extra finite histogram is numerical.
