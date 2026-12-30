# Two experiments with the same three systems

This is a post-gate prediction. No data were fitted to the proposed triple. The practical target is a processor with separately controllable exchange and conversion, a detuned idle configuration and calibrated single-shot readout.

## Use energy conservation to remove an external phase reference during the hold

Use gaps $E_A=E_B=\hbar\omega$ and $E_C=2\hbar\omega$. Randomly choose one of two input pairs and create its equal positive superposition. The order of occupation labels is A, B, C.

| Choice | Components | Preparation and reverse analysis |
|---|---|---|
| Exchange E | 100 and 010 | Resonant half swap between A and B |
| Conversion C | 110 and 001 | Resonant three-body half swap converting two excitations to one |

A static preparation interaction can be proportional to $|100\rangle\langle010|+\mathrm{h.c.}$ or $|110\rangle\langle001|+\mathrm{h.c.}$, with phases set by the device. Both commute with the bare total Hamiltonian on resonance. A single proper-time fluctuation multiplying that Hamiltonian contributes the same phase to the two components of either choice. The cancellation is exact for any time history. The experiment still needs a preparation phase, switching, gap spectroscopy, isolation during the hold, a stop and a stored result. Local proper-time differences, residual couplings, drive work and bath noise are possible ordinary sources of contrast loss. The basis assumes that the conversion is allowed by all conserved charges.

## Derivation against unrestricted sharing of one fixed step

Let $p_S$ be the nonnegative weight for a simultaneous update on exactly subset $S$. Use the same seven weights under both choices. Put $r=\omega/\sin\theta$, $h=1-\cos\theta$, $k=1-\cos2\theta$. The three marginal weights are $r,r,2r$. Directly counting the phase factors gives

$$
\begin{aligned}
\Gamma_E&=h(p_A+p_B+p_{AC}+p_{BC}),\\
\Gamma_C&=h(p_A+p_B+p_C+p_{ABC})+k p_{AB},\\
\Gamma_E+\Gamma_C&=2rh+2h(p_A+p_B)+k p_{AB}\ \ge\ 2\alpha\omega .
\end{aligned}
$$

Only the C marginal is needed for the last identity. Equality is possible with $p_C=p_{ABC}=g$, $p_{AC}=p_{BC}=r-g$, all other weights zero and $0\le g\le r$. The endpoints protect opposite signals. The [independent audit](triangle-audit.md) derives the same boundary. [Enumeration](machine.log) checked 9,677 weight vectors across five resolutions at three angles, with the predicted equality count at every resolution. Allowing the rates to depend on the preparation permits the two endpoints to be selected separately, which destroys the bound. The shot-selection protocol cannot guarantee against an arbitrary state-dependent law.

Let $V_E,V_C$ be surviving coherence magnitudes relative to a perfect initial preparation, each at most one. At a sharp externally calibrated exposure $T$ their product is at most $\exp(-2\alpha\omega T)$. At a common independent stop of N marks with $T=N/R$, $|1-z/R|\ge1+\Gamma/R$, hence

$$
\boxed{V_EV_C\le (1+2\alpha\omega T/N)^{-N}\le\frac1{1+2\alpha\omega T}.}
$$

This includes arbitrary fixed sharing between all subsets and does not require detecting the microscopic marks. Compare two independent ensembles with the same exposure protocol, not the product of two readouts fluctuating in one shot. A heavy-tailed or history-dependent shutter outside the assumed family needs a new bound.

**Counterexample.** Put $\phi=\theta/2$. Supply two common timed Poisson streams of rates $r(1+\cos\phi)$ and $r(1-\cos\phi)$. On A and B use $\phi$ for the first and $\phi+\pi$ for the second. On C use $\theta$ for both. Each jump is an advance of a common time modulo whole turns. Every isolated clock has exactly the original channel while both exchange and conversion are protected. This escape works at every hold time. The experiment tests fixed elementary angles and memoryless occurrences. It cannot exclude an ordinary shared time, a balanced event history with a block stop or this two-angle construction.

## Trial and decision

1. Before unblinding, calibrate the three gaps, leakage, state-assignment matrix, residual signed offset, preparation, intra-shot drift and coupling turnoff. Use zero-hold and phase-inverted blank shots, a deliberately injected phase, permuted devices and control pulses with matched power. Repeat at altered launch spacings. Log pulse work, readout heat and reset. Bound the whole coherent offset including selection to 0.005 in expectation separately for each readout, or revise the prospective power. Use worst-case lower calibrated $\omega T\ge100$. This is a dimensionless exposure, about 15.9 cycles. Its interpretation depends on the independent reference calibration.
2. Interleave the two preparations and reverse the analysis sign at random. Hold all idle settings fixed. Count failed preparations, leakage, nonreads, multiple detections and unresolved revisions among the trials. Score +1 or −1 for the two analysis outcomes after sign correction, zero for an unresolved result. Keep the unfiltered record. The mean real quadrature lower-bounds the corresponding magnitude after the offset allowance. A failure rule correlated with the sign can add bias and must be included in that allowance. Separate auxiliary shots measure the orthogonal quadrature and check for phase rotation. No selection of a favorable quadrature.
3. For 100,000 independent shots per real quadrature, a simultaneous one-sided .01 error budget gives $\epsilon=\sqrt{2\log(200)/100000}=0.010294$ by Hoeffding. Take $L_j=\max(0,\overline X_j-0.005-\epsilon)$. Reject a specified fixed angle if $L_E L_C>1/(1+200\alpha)$. This confidence statement conditions on the calibration bounds. Include their failure probability separately, and replace shot counts by independent blocks or a validated conditional bound under correlated drift.
4. If both sample means reach .95, the product lower bound is .87368, above 5/6 for $\alpha=.001$. This would bound $\alpha$ by .000723. If ideal unconditional means before adverse offsets are at least .95, including losses, the conditional power lower bound to exclude .001 is .9999985. That is a design calculation, not an achieved device fidelity. At $\alpha=0$ the result is compatible with conventional evolution. Low contrast alone does not identify a cause. Repeat at several hold durations and separations and compare with the same noise model fixed from independent controls.

A separate pilot in [score.py](score.py) uses the sum-frequency residual of two equal clocks against calibrated Gaussian diffusion. With full sharing and $\alpha=.05$, set $\omega T=(1+\alpha^2)/(4\alpha)$ so the sum magnitude is $e^{-1}$ and the residual phase is $\alpha$. At 90% unbiased retention, the signed quadrature is .01655. For 200,000 independent bounded trials, a .002 offset allowance and one-sided .01, the cutoff is .00879 and power at least .9638. This requires an external phase reference independent of the hypothesized kicks. The three-system test avoids that requirement during the hold.

## Hardware and falsifier

A [2025 superconducting experiment](https://doi.org/10.1038/s41467-025-60589-5) found an avoided crossing associated with one photon and two atoms. It did not observe the required time-domain coherence. [Autonomous refrigeration](https://research.chalmers.se/publication/544799/file/544799_Fulltext.pdf) uses a related three-body interaction involving a double excitation in one device. Its reset curve cannot substitute for these two phase comparisons. A usable device must demonstrate both operations, document residual dressing and distinguish a true single high transition from the second harmonic of an already shared clock. No matching dual measurement was verified.

The strongest falsifier is high contrast for **both** energy-matched superpositions under identical idle dynamics. The [finite ladder result](ladder.md) identifies when a held-out third harmonic can constrain the rescue. Perfectly energy-degenerate measurements alone stay blind to any random common proper time.
