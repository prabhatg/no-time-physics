# A possible data test and a realizable control

**The primary experiment lacks a physical source.** The ideal calculation has failed unrestricted composition. Do not build a delayed classical feedback computer and count it as a test of spacetime. The following protocol separates an instrument check that can be built today from what a physical candidate would have to do.

## Locked test

Use three locally clocked stations. A source distributes a reference bit to each and interfaces to a proposed junction. Generate the three raw choices with independent fresh random devices after distribution. Each site must finish and commit its flag in a recorded interval. Keep every scheduled preparation, assigning failures, losses and late records zero wins. Merge logs only after local deadlines. Preserve choices, references, output bits, timing margins and all failed reads. Blind the controls and randomize trial spacing. Check all single and pair tables against the stated law in addition to the primary score. A high score alone cannot establish their equality.

For a strong localization audit place each pair at least 100 m apart and require all local setting-to-commit windows including timing uncertainty to fit inside a common 200 ns interval. Light needs about 334 ns for 100 m in vacuum. Independently verify earliest possible setting availability, cable paths, detector latency, buffering and leakage. This stricter geometry also permits stronger null tests. Retain the [locked](gate.md) conservative rule of at least 90 wins in exactly 100 preparations.

|Forecast|Value|
|---|---:|
|Upper tail under any conditional win chance at most 0.75|0.00013710|
|Power at independent 0.95 success|0.98853|
|Hypothetical likelihood ratio at exactly 90 wins, 0.95 against 0.75|177.79|
|Equal independent local efficiency needed for 0.95 if any loss fails and the working junction is perfect|98.305%|

The size bound follows by sequential domination by a binomial, even with memory, if the conditional cap holds for each trial. At most 2% conditional probability of an arbitrary compromised trial raises the cap to 0.755 and the tail to 0.00020612. A deterministic number of bad trials requires a different bound. At exactly 90 wins the stated likelihood ratio is also a Bayes factor for two point priors on independent Bernoulli success rates. It is **not** an observed Bayes factor or a comparison against all quantum mechanics. No data were fitted. The smallest binomial upper-tail design found by exhaustive search for size at most 0.001 and power at least 0.95 at the design alternative is 60 of 66. It does not replace the frozen 90 of 100. [Calculations](lab.py) · [Forecast](lab.log).

## Realizable audit of the statistical prediction

Use two slots in a controller and the rational endpoint in [drift.cert](drift.cert). Its first line specifies weights for each of the 64 input pairs and 16 output combinations. For the selected row choose one of the eight equally weighted possibilities counting multiplicity. Generate and retain the six random references. Form U,V using recorded inputs. Return each slot's three flags to the stations. This controller sees all settings before it emits any flags. It is an explicit fixed-spacetime imitation of the table, with delayed outputs. Also run a shared-source control, an ideal lookup control and a simulated bypass with a late setting leak.

Alternate, in blinded random order, between fixed second inputs and $y_i=t_i\oplus d_i$. Test both slot directions. Group by first logical word and measure changes in each of the four flag probabilities. Compare to the mean for balanced fixed raw inputs. At the endpoint at least one absolute difference is 3/32 or larger. A conservative threshold of 3/64 gives a two-sided family error below 0.001 across $2\times8\times4\times4=256$ comparisons with 5,983 independent samples per arm per relevant cell, by the bounded difference inequality $P(\widehat D-D\ge h)\le e^{-nh^2}$. The same bound gives miss probability below 0.001 at the guaranteed change. Each shot measures all four pattern indicators. With separate baselines per control this is 765,824 accepted slot pairs at balanced allocation, roughly 13 minutes of active sampling at 1 kHz before overhead or extra attempts for random cell balance. No output selection. Include a negative control from [local.cert](local.cert). A successful emulator checks the analysis and illustrates the loophole. It establishes no fundamental causal violation.

An exploratory check of the three one-hot settings at weak visibility 5/8 has win probability 23/32 against the adaptive ceiling 2/3. For an independent follow-up, 1,240 of 1,768 such settings suffice at the same size and power targets. On average 4,715 uniformly drawn triples supply that stratum. Expose the other rows and keep the unconditional score. Do not apply the strong-law interpretation to this weaker result.

**Planning cost in US dollars.** These are illustrative allowances, not quotes. With an existing computer, allow three controllers at 250 each, 500 for interfaces and cabling and 40 hours of engineering at 100 per hour, or 5,250 for the bench audit. A localization study adds an assumed three timing and randomness stations at 10,000 each, 10,000 for timing metrology and field access and 200 hours at 100, bringing the planning total to 65,250 before any candidate junction. There is no credible total price for a new physical source. Timing and isolation have to be demonstrated separately.

## Link to LAW-0470

A mathematical adapter preserves the earlier **entire** charge distribution P. Let R be the event that J modulo four equals 2 or 3. Its earlier probability is $r=0.2240959117$. Emit J from $P(J\mid a=1)=4P(J){\bf1}_R$ on R, and allocate the missing mass $1-4r$ in proportion to P outside R. For $a=0$ use P conditioned on the complement. Since each flag has probability 1/4 this averages exactly to P. Apply independent local readout randomness in both rivals. Equal two-site records stay equal. Decode R as a one. The full win probability with an ideal junction becomes $1/4+3r=0.9222877351$. Power falls to 0.8465 at the locked threshold. This is a conditional readout construction. A passive scatterer has no demonstrated coupling to the junction. Preparing a distribution requires accounting for the drive and exported charge.

Retain the separate [microwave tail test](../LAW-0470/lab.md) with 200,000 calibration shots and 42,000 held-out shots, threshold 416 for $|J|\ge4$ under its stated error budget. That test compares two counting laws. It has no causal-order endpoint.

## Existing observations

The [public Dryad switch data](https://doi.org/10.5061/dryad.8kprr4z24) describe 16 setting-conditioned probability tables for four outputs with error bars. They lack these random references, two-slot interventions and the required per-attempt commitment audit. The [photonic causal-order experiment](https://arxiv.org/abs/2506.20516) uses additional relativistic separation assumptions and a different inequality. The [triangle experiment](https://doi.org/10.1038/s41467-023-36428-w) tests network nonclassicality without this free-setting protocol. Relabeling coincidences cannot supply the missing interventions. No suitable dataset was identified in this search.
