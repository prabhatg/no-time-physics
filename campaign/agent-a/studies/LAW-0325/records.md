# How many records can a finite source support?

[Protocol](plan.md) · [B extension](B-plan.md) · [Energy audit](ledger-plan.md) · [Rank proofs](Rank.lean) · [Record proofs](Record.lean)

## Three meanings of a record

Distinguish a surviving event, an outcome written to a blank register, and a final excited meter. They have different scaling laws. The following bounds allow correlations.

**Survival.** In a uniform permutation order, position j+1 has a uniformly distributed number r=0,…,j of ancestors. Of the (j+1)! relative permutations, j! realize each last rank. Call the conditional mean retention f(j,r). Then

$$E R_n=\sum_{j=0}^{n-1}\frac{\sum_{r=0}^j f(j,r)}{j+1}.
\qquad f(j,r)=f_r\ \Longrightarrow\
E R_n=\sum_{r=0}^{n-1}f_r(H_n-H_r).$$

If each row sums to at most B, then E Rₙ ≤ B Hₙ. In particular f(j,r)≤qʳ, 0≤q<1 gives B=1/(1−q). [Lean](Rank.lean) checks averaging with equal multiplicities, the exact rearrangement, geometric cap, general envelope and constant case. The combinatorial uniformity argument above connects the theorem to sprinklings. At n=256 the exponential examples give 10.86 and 38.22 for q=.5 and .9. The shared-coin rival from the #689 follow-up accepts all on heads and only minima on tails. It satisfies an ancestral veto and retains (n+Hₙ)/2 on average. The summability premise is essential.

**Written outcomes.** Prewire two chain covers. Sort first null rank and assign each event to the chain whose last second rank is the largest strictly smaller one, starting a wire if necessary. Repeat in reverse with reversed ranks. Each event now sees two incoming arms and two outputs. The covers have the same minimum width, equal to the longest decreasing subsequence by the elementary patience sorting construction. No event is removed. The order, ordering fraction and longest chain of the host stay unchanged, independently of measurements. This is a limitation.

Each wire starts independently occupied with probability 1/2. A number-conserving hopping pulse of area π/4 between the arms followed by sharp occupation readout randomly swaps unlike bits. Empty and full pairs are unchanged. All swaps may be sampled in advance. Every routing realization permutes the inputs, so the unconditional probability of unlike bits at each vertex is 1/2. Given the input and all earlier results, an unlike pair generates exactly one fair bit. The chain rule gives **n/2 bits of conditional history entropy**. A deterministic exchange gives zero even with the same mean activity. Information recovered about the initial state is at most the number of input bits. This separates fresh randomness from information transfer.

[All histories](flow.log) were checked through four events, including 16,704 assignments at size four. Orders of evaluation by either null rank agree for fixed wiring. At 4096 the mean input count was 243 wires. The realized number of unlike pairs was 2051.74 ± 5.03 over 128 runs, consistent with 2048. At 1024 the mean is 510.40 ± 2.34 versus 24.97 retained events in the parent test. On [percolation controls](controls.log) the ordering fraction varies .145 to .871 while activity remains near half. Thus activity alone is a poor geometry discriminator. A classical random swap reproduces these readouts. A fork with two unrelated children also defeats a claim of autonomous wiring. Whichever child is processed first can inherit a tagged parental wire. Reverse routing requires knowledge of the completed graph. Fixed wiring protects locality only after that resource has been supplied.

The degenerate boundary energy δ times particle number is conserved by the swaps. Blank registers, control and dephasing are resources. Two independently readable copies A and B of an N-bit string with mean bit error ε require mutual information at least H(A)−N h₂(ε) in bits by the error-pattern entropy bound. With initially independent thermal reference for all resources, including maximally mixed degenerate memories, this costs at least that many bits times ln 2 in initial relative entropy plus β times supplied work. This follows by unitary entropy conservation with cyclic decoupled endpoint Hamiltonian and data processing. It assumes the full bath and controller are included. There is no zero-cost entropy source.

## Charged excitation detector on an SJ order

Use the [parent finite scalar](../LAW-0324/transfer.md). With W the positive part of iD and D=K−Kᵀ, write V=Re W. In a natural extension couple each initially ground-state meter once by exp(−ig Xᵢ φᵢ). The pulse is impulsive. X is either a Pauli flip or a local exchange between a two-level charged field carrier and meter in the one-excitation sector. The latter starts with one incoming excitation at every candidate, and transfers exactly one unit of charge and energy δ on a click. It is a supplied charged field distinct from the neutral SJ scalar. A co-located exchange leaves the Gauss source n_field+n_meter unchanged. If the charge moves to another site an electric flux change must accompany it.

For a set J of meter Z readouts expand each kick in its two X eigenvalues. Products of Weyl operators have a c-number commutator phase. Signs outside J agree on both branches. Averaging those signs gives

$$\left\langle\prod_{i\in J}Z_i\right\rangle =
2^{-|J|}\sum_{s\in\{\pm1\}^J}e^{-2g^2s^TV_{JJ}s}
\prod_{k\notin J}\cos\left(2g^2\sum_{j\in J,\,k<j}D_{kj}s_j\right).$$

[Evaluation](detectors.py) gives each probability (1−⟨Zᵢ⟩)/2. The full joint distribution follows by the binary Fourier inversion used on four marked sites. For a single predecessor the spacelike factor is one. More generally, spacelike field operators commute and the two probes are distinct, so inserting or omitting one unitary leaves the other local marginal unchanged. Conditioning can still correlate them. Lean checks the commuting operator cancellation and scalar identity. [Independent oscillator simulation](controls.py) on the three-event fork reproduces all eight probabilities to 10⁻¹⁵ at 12 and 24 oscillator levels. An early implementation used componentwise real and imaginary parts for a complex Hermitian field. It failed this comparison. Matrix cosine and sine from the unitary and its adjoint fix the error. For two comparable massless events, Arb certifies .04814646 and .05737926 at g=.45.

| n | Mean click fraction | g/√n fraction | Mean sampled spacelike covariance | Scalar work/event |
|---|---:|---:|---:|---:|
| 100 | .22068 | .001338 | .00589 | .13221 |
| 200 | .29387 | .000775 | .00843 | .15337 |
| 400 | .36840 | .000442 | .00754 | .17521 |
| 800 | .42418 | .000249 | .00418 | .19715 |

[16 independent hosts at each size](detectors.log), mass two, g=.45, 40 spacelike pairs sampled per host. The 800-event fraction has host SE .00062. No asymptotic fit. In the meter-discarded scalar channel the signs are independent, so the mean final oscillator energy above vacuum is g² Tr V for unit oscillator energies. This positive energy comes from switching. A causal order supplies no preferred Hamiltonian that assigns those energies. At n=800 each recorded excitation costs one carrier quantum plus .465 scalar work on average. Failed preparations and unused incoming quanta must also be counted. On the fork the scalar energy conditioned on one click is 1.004. The scalar alone is heated.

**Finite budget.** With initially unexcited, non-reset meters of final gap at least δ and decoupled endpoints,

$$\delta\, E R_n \le E_{\rm field,initial}-E_{\rm field,min}+W_{\rm supplied}.$$

Fixed energy at fixed volume forces the final excited fraction to vanish for fixed δ. Sustaining fraction p at budget B requires δ ≤ B/(np). This is necessary, without a guarantee of sufficient coupling. Increasing physical volume at fixed event and energy densities can provide an extensive budget. A passive SJ vacuum with no work cannot power even one positive-gap click. A tempting resonant swap of only positive-frequency modes fails locality. The two spacelike leaves of the fork access the same positive mode. A single incoming quantum gives B probability one with A off and zero after A swaps it out. This agrees with the [known causality risk](https://arxiv.org/abs/1905.02235).

The four central meters of a 12-point order have mean .40479 clicks, outcome entropy 1.2851 nats and regional doubly truncated SJ entropy .4142 nats. These are classical history and quantum regional entropies with different operations. The latter does not pay for the former. For the marked three-event chain, mean and variance of the number clicked are .31038 and .31600. Across M independent patches, twice the half-efficient reports estimates actual records with conditional relative RMS 1/√R for R>0. Relative to the expected count the combined RMS is 2.550/√M, including silence. At M=1024 the empirical RMS values using the mean as denominator are .05670 and .07974. Within individual wire histories repeated pairs can worsen the clock. At 1024 candidates its RMS was .273 against the independent prediction .226.

## Can record stress change a later order?

Use the [LAW-0321 prior](../LAW-0321/response.md) for one destination patch with n=3…7. Average exp[−.05(n−2N₀+4N₁−2N₂)] over uniform permutations and multiply by 5ⁿ/n!. The Nᵢ count intervals with i interior points. For r actual earlier clicks the extra local weight is exp[−2r√(n/5)]. Normalize each conditional patch separately, then average over the full recorded distribution. No previous event changes. This is an assumed thermal response, with no derived dynamical gravity.

[Enumeration](feedback.log) gives mean 4.88882 before transfer and a shift −.35247 for one transported record. The mixture shifts the count by −.13937, the three interval means by −.19337, −.05833, −.03237 and the effective Myrheim–Meyer dimension by −.000831. The dimension is obtained by inverting the mean pair fraction and is only a statistic at these sizes. Turning off the interval action leaves −.13822 counts and zero dimension shift. Relative importance ESS .9883. Fitting the synthetic 4096-trial joint sample gives AIC 12918.4 with one slope vs 13053.9 at zero. The data were generated under feedback, so this tests recovery. The old log d and log b intercepts are absent. For zero hits the excess cost is zero, while the one-hit negative log partition ratio per conditional event is .4238.

[Randomized audit](ledger.log) assigns the drive on/off before drawing r in 8192 trials. Let D and S be independent destination and source patches with lapse factors L=√(n/5). A transported excitation adds r(L_D−L_S). The drive supplying scalar excitation and the compensating reservoir are assumed co-located or both external. Transport requires controller energy −r(L_D−L_S). The separate case lets that controller balance work outside the two scored patches. If it gravitates with the opposite local cost, the shift cancels. If source and meter remain together, the hole cancels the excitation immediately.

| Source footprint | Exact destination shift | Trial difference ± SE |
|---|---:|---:|
| Frozen or co-located | 0 | +.006 ± .029 |
| Separated, controller external | −.1394 | −.126 ± .029 |
| Net depletion in destination | +.1387 | +.143 ± .029 |
| Fully compensated | 0 | +.006 ± .029 |

The separated source patch increases by .13872. The larger-hole control assigns twice the depletion to the destination and balances it at the other patch. The same controller assumption matters for hidden excitations. A dark copy with no visible detector has no visible clicks. Giving it an identical hidden meter and transport produces the same count law at equal deposited energy. On a frozen order alone, selecting patches with at least one independent .2-probability hit increases the apparent count to 5.0925. This selection effect survives without gravitational coupling.
