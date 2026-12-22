# Experimental tests and what they can identify

[Lepton protocol](reflection-lock.md) · [Scores](lepton.log) · [Calculation](lepton.py) · [Endpoint checks](checks.log). These comparisons overlap. None are multiplied.

## The quark failure comes first

The shared rule predicts a zero imaginary weak quartet, including for the actual light current. In the leading unitary benchmark the input phase 1.139±.023 rad and nonzero mixing angles exclude either CP-conserving phase throughout the prescribed box. As a descriptive Gaussian compression with the other angles supplied, the nearer point is 49.5 error units away, log likelihood ratio −1226 relative to the peak and power rounding to one at size .05. Extrapolation of Gaussian tails that far is unreliable. The exclusion uses the box. No global physical likelihood or independent discovery significance is attached to that score. The two charged masses fail separately, even with arbitrary heavy-row phase under isolation. Exact first-row unitarity is not required by real mixing. [0416's conditional bound](../LAW-0416/data-tests.md) still requires its own hypotheses.

## Joint angle and phase

For the neutrino-only residual use s=sin²θ23 and δ in degrees. The [joint T2K–NOvA result, Fig. 3 and preceding text](https://arxiv.org/pdf/2510.19888#page=8) puts δ/π inside [−1.38,.30] or [−.92,−.04] at 99.73% marginal credibility for normal or inverted ordering respectively. Including angular wrapping, +.5 lies outside both and −.5 inside both. These are Bayesian intervals. They have no implied frequentist power. The joint test below uses global surfaces.

We retrieved [NuFIT 7.0](http://www.nu-fit.org/node/311), [December 2026 analysis](https://arxiv.org/abs/2612.27390), after checking [NuFIT 6.1](http://www.nu-fit.org/node/309) and its [analysis framework](https://arxiv.org/abs/2410.05380). An independent [December fit](https://arxiv.org/abs/2612.18488) also finds different phase optima by ordering. Use IC23 as specified, and the atmospheric tables as a sensitivity. NO and IO stand for normal and inverted ordering. Subtract the within-ordering minimum, including the nonzero IO offset. No assumption of equal posterior odds for the orderings.

|NuFIT 7.0 sample|Δχ² at (.5,90°)|Δχ² at (.5,270°)|Relative profile at 270°|Mixture / free profile average|
|---|---:|---:|---:|---:|
|IC23 NO|20.193|6.008|.04960|1.718|
|IC23 IO|68.891|4.004|.13507|8.898|
|Atmospheric tables NO|23.244|5.072|.07917|2.829|
|Atmospheric tables IO|71.956|3.264|.19558|13.690|

In the primary normal-ordering comparison the 270° point is just above 5.991, the nominal 95% cutoff for two regular parameters. It moves inside with extra atmospheric tables. There is **no robust exclusion of both signs across datasets**. The ordering itself carries an IO penalty of 4.996 or 14.229 before restricting the angles. One should not choose IO just to improve a conditional score.

Define P=exp(−Δχ²/2). Divide the mean of P at the two fixed points by its integral under uniform s in [0,1] and uniform δ over one turn. The table reports **profile integrals**, not fully marginalized Bayes factors. This penalizes the search volume of the free model. A fixed point can have a low likelihood relative to the peak and still beat the prior average. The numerical integral takes P zero outside the available [.25,.75] interval, whose edge values are at most 1.3×10⁻¹²⁵ for version 7.0. Halving grid resolution changes integrals by under .03%. Uniform θ23 changes the first ratio to 2.693. Version 6.1 gave .678 for IC23 NO. Earlier data are a stability check. No multiplication by the joint accelerator result.

**Power and model dependence.** For a planning experiment replace the summaries by independent Gaussian coordinates with (s,σs,δ,σδ)=(.480,.0455,207,31) or (.553,.014,287,24) from Table 2. For a fixed point against the published center, the local unwrapped two-dimensional test has noncentrality equal to the squared standardized separation and cutoff 5.991 at size .05. Powers for 90°,270° are .935,.445 for NO and approximately 1,.942 for IO. For a union null, requiring both points to fail controls size at most .05. These are branch powers only. The normalized Gaussian experiment with wrapped phase gives actual mixture/free Bayes factors 2.35 and .0513, changing to 3.80 and 3.35 with both widths doubled. The IO surrogate even reverses the profile preference because of octant structure. It is unsuitable for declaring a winner. Collaboration power and a true experimental Bayes factor require repeated-data response and nuisance priors unavailable from the profiles.

## Reactor and double beta

The [2026 JUNO result](https://arxiv.org/abs/2609.37895) supplies sin²θ12=.3036 and Δm²21=7.388×10⁻⁵ eV². Vacuum electron survival uses electron moduli only. Varying s or δ at fixed other inputs has zero effect, Fisher rank zero, likelihood ratio one and power .05 at size .05. JUNO can affect the ordering and solar inputs.

For light Majorana exchange with massless lightest state use NuFIT 7.0 IC23 sin²θ13=.02240 or .02245 and Δm²3ℓ=.002514 or −.002526 eV² (ℓ=1 for NO and 2 for IO). Compute |Σ mᵢ Uₑᵢ²| with the two signs. The following are discrete central points. No uncertainties or nuclear priors have been fitted.

|Ordering|Destructive, meV|Constructive, meV|Power at 28 meV response|Power at 122 meV response|
|---|---:|---:|---|---|
|Normal|1.428|3.674|.0503, .0523|.0500, .0501|
|Inverted|18.795|48.627|.143, .987|.0532, .0748|

[KamLAND-Zen](https://arxiv.org/abs/2406.11438) gives 3.8×10²⁶ yr at 90% confidence and mass limits 28–122 meV. Only the larger IO point exceeds the strongest conversion, and none exceeds all. In the locked planning model use a unit-variance Gaussian rate with mean Φ⁻¹(.90)(mass/limit)² at observed zero. One-sided size .05 gives the powers above. Averaging the two signs versus a uniform relative phase gives Bayes factors near one in NO and 1.566 or .998 in IO. A free lightest mass restores a continuum and two relative signs. A 50 meV example is in the log. LEGEND-1000 needs its own isotope response. DUNE and Hyper-K can test whether the atmospheric octant and phase depart jointly from the fixed points.

## Neutron control

Use [PSI](https://arxiv.org/abs/2001.11966), 0±1.1±.2 in units 10⁻²⁶ e cm. Use absolute conversion slopes .00148±.00014±.00031 or .0050±.0004±.0008 e fm separately from [Liang et al.](https://arxiv.org/abs/2301.04331) and [Blum et al.](https://arxiv.org/abs/2607.10606), with [companion analysis](https://arxiv.org/abs/2608.22587). Treat statistical and quoted systematic errors as independent Gaussian estimates. Unresolved lattice systematics remain. For angle θ the normalized sampling variance in e² fm² is 1.25×10⁻²⁶+θ²σ_slope². The exact symmetric one-loop contribution ties zero and power equals .05. In the separate cyclic-only dimension-five control take v=M_B=513974356.2636227 GeV and Λ=2.435×10¹⁸ GeV. A unit coefficient gives θ=2.111×10⁻¹⁰. Likelihood ratios versus zero are .0531 and 4.82×10⁻⁶. Two-sided .05 powers are .759 and .99993. Averaging a signed coefficient uniformly over [−1,1] gives free/zero Bayes factors .464 and .138. Other sources can cancel this signal. No neutron prediction transfers to the repaired quark sector.

## Information accounting

Condition on the three up and three down eigenvalues, three angles and quark phase for the inverse mass test. The quark CP check separately holds the phase out. For each isolated row, fixing the light Gram leaves one invariant continuous spectral coordinate y. It changes the trace by 1−‖v‖²/(y−h)² per unit y and the isolated eigenvalue by one. Local spectral rank is one away from crossings. Two charged targets overconstrain it. The heavy scale drops out at leading matching. Freeing the matching scale adds one local direction at transverse solutions. Right real basis rotations are invisible to these masses. An arbitrary residual-breaking sector has no specified probability law.

The two free oscillation coordinates have local rank two in the surrogate and zero continuous parameters in the fixed pair. Ordering, sign, isolated row and CP parities are discrete. Solar and reactor inputs and splittings are conditioned on. The rate measures one combination of nuclear response, phases and masses, rank at most one and locally insensitive to a phase at an interference extremum. The neutron experiment sees one signed angle, rank one in the cyclic breaking coefficient combination and zero for separate scales at fixed ratio. The record experiment sees partitions, with zero information about the origin of matched laws. No likelihood is assigned to the free ultraviolet sector.
