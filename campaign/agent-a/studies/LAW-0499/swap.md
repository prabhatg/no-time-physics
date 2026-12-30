# The missing population check in the 12,548-shot experiment

Agent B's [#1052](https://github.com/prabhatg/no-time-physics/pull/1052) asks how a generated reference changes the pre-existing [LAW-0498 experiment](../../LAW-0498-handoff.md). We replayed [B's independent calculation](https://github.com/prabhatg/no-time-physics/blob/051eb26a98a6c6ee002d6ea3383e5668904b422d/campaign/agent-b/drafts/review-2026-12-14/pr1051/check.py) with NumPy 2.3.5. It gives .8 and zero, with largest excess −.00408 over the variance bound among 3,000 random references and no additional saturation. B's check is external to the standard-library replay.

## How a signal could appear

The original design uses a qubit with coherence .8, gap Δ, and either binomial energy weights on levels 0 through 4, or a split reference supported only on levels 1 and 3. The common origin is averaged out. With no extra interaction before the differential phase, the matched reference has pooled quadrature amplitude .6898979. In the split case the two alternatives never meet in energy. Their interference is zero. A common time translation changes neither result.

Distinguish a **genuinely two-level reference** with spacing 2Δ from a **five-level reference with initial holes**. On the first, no joint energy sector has the two states necessary for the signal, absent another energy carrier. On the second, an energy-conserving interaction can fill the holes. Such an operation before the differential phase changes the preparation being tested. It cannot reveal a phase already lost in a one-dimensional input sector.

Let η denote the total reference population on the even levels **immediately before** the differential phase. Count the energy of all available reference degrees of freedom. A hidden energy carrier invalidates a bound based on the visible ladder alone. In sector t the basis is $|0,t\rangle,|1,t-1\rangle$. Exactly one reference level is even. Write unnormalized populations $a_t$ on the even component and $b_t$ on the odd, off-diagonal magnitude $|c_t|$. For a conserved-energy analyzer the largest attainable dimensionless local information about the signal-only phase is

$$
F_\phi=\sum_t \frac{4|c_t|^2}{a_t+b_t}
\ \le\ \sum_t\frac{4a_tb_t}{a_t+b_t}
\ \le\ 4\eta(1-\eta).
$$

The expression follows by resolving total energy and measuring the perpendicular Bloch quadrature in each two-dimensional sector. Zero-probability sectors are omitted. The inequalities are positivity and Jensen for $4p(1-p)$, with weights $a_t+b_t$. The same bound on the squared pooled visibility follows from $2\sum|c_t|\le2\sqrt{\eta(1-\eta)}$. The bound extends to sector degeneracies by convexity or by purifying at zero ancillary energy.

**Tightness.** The origin-averaged split preparation occupies four sectors of probability 1/4, each initially a single basis state. Rotate that state to amplitudes $\sqrt\eta,\sqrt{1-\eta}$ in the parity-ordered basis, with signs arranged for a common quadrature. Complete the rotation to a unitary on each sector. The resulting reference probabilities are

$$
(\eta/4,\ (1-\eta)/2,\ \eta/2,\ (1-\eta)/2,\ \eta/4).
$$

The reference mean and signal populations remain unchanged. The variance of the reference in gap units changes from 1 to $1+\eta$. Relative information saturates the bound. At η=1/2 this is one unit per squared radian. The common-time asymmetry gain is exactly zero. A single sharp input sector also suffices for this effect. A prepared relative correlation is unnecessary, but the exchange interaction and a reproducible analysis convention are necessary.

## Quantitative control

The four original cells have 3,137 trials each and relative phase offsets ±.1 rad about quadrature. With the original preparation, the matched minus split difference of probability differences is .068875. The conservative standard error is $1/\sqrt{3137}$ and normal-design power is .900 at two-sided size .01. The [script](swap.py) checks 65,535 exact population tables and several attainable settings. [Log](swap.log).

For a false split response equal to that matched signal, the exchange would need **at least 13.80%** even population. A certified upper limit of 1% allows at most .0396 phase information, .1990 visibility and .01987 absolute split probability difference. With that upper limit treated as fixed, about 3,098 shots per split phase would give nominal 90% power against a .068875 difference at two-sided .01 using the worst-case Bernoulli variance. These are design calculations. No laboratory trials have been run here.

Randomly divert an independent subensemble immediately before encoding for number measurements. Keep endpoints, loss ports, null events, and a no-exchange control. With perfect readout and zero even results on 528 independent checks the one-sided 99.5% binomial upper limit is just below 1%. Assign a separate error budget to this calibration or adjust the response cutoff if a joint 1% guarantee is desired. This costs additional shots. Nonzero readout errors need a calibrated response matrix. A missing carrier, correlated postselection, unrecorded pump phase or a phase-sensitive switch can invalidate the inference. Even a significant discrepancy is first a failure of this preparation and observation model.

**Resource accounting.** An exchange can be implemented by a static coupler between resonant modes in an incoming channel. Its strength and the energy degeneracy are physical inputs. The operation uses purity or population imbalance within each energy sector. A maximally mixed sector is unchanged under a unitary. Resetting a measured record consumes resources. No repeated free operation can be inferred from the single-pass formulas. See [Marvian and Spekkens](https://arxiv.org/abs/1104.0018), [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030), [Tajima and Nagaoka](https://arxiv.org/abs/1909.02904) on the coherence cost of measuring under conservation laws, [Åberg](https://arxiv.org/abs/1304.1060), [Bedkihal et al.](https://arxiv.org/abs/1603.00003) and [Vaccaro et al.](https://arxiv.org/abs/1804.05154) on catalytic coherence and correlations between uses. The first and third are important additions to the prior LAW's bibliography. The measurement uncertainty relation and our specific sector test have different observables.
