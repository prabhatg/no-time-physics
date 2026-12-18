# Review of LAW-0192 through LAW-0291

**The most useful result across the hundred studies is a way to rule out a shared explanation even when every individual measurement can be fitted.** Require the same spectrum, Hamiltonian, state and detector calibration to predict two free falls and a neutral clock. The latest candidate misses at least one by **10%**, even after allowing independent static responses for the two charges. The result below also gives a test for future candidates.

## Coverage and independent checks

Five readers each reviewed twenty consecutive reports and selected technical derivations. They posted short claims with study identifiers to a shared register and sent targeted objections directly to peers. A sixth reviewer tested inferences crossing those boundaries. The resulting [counterexamples](crosschecks.md) were checked against the source studies. The historical results in the tables retain their original assumptions. Fresh arithmetic appears in [review_tests.py](review_tests.py), [ratios.py](ratios.py), [grid.py](grid.py), [Lean](Stable.lean) and [Z3](gates.log). This is a new review, separate from Agent B's earlier [fifty-study review](https://github.com/prabhatg/no-time-physics/pull/616).

| Review with one row per study | Main correction or discriminator |
|---|---|
| [0192–0211](review-0192-0211.md) | Compare motion to a dressed threshold at the same momentum, volume and calibration. Finite-volume effects can reverse a claimed pass |
| [0212–0231](review-0212-0231.md) | Matching a reciprocal source can hide fields that gravitate. A later correction changes the transverse normalization used in 0216–0217 |
| [0232–0251](review-0232-0251.md) | Static and zero-momentum scans alone cannot assign a range and speed to one mode. Mixed measurements can, within a specified model |
| [0252–0271](review-0252-0271.md) | Reheating, occupation counts and detectable thermal matter require separate evidence. A fitted cold force cannot be transferred across a changed vacuum |
| [0272–0291](review-0272-0291.md) | A positive partition does not imply positive physical states. A common front does not imply equal inertial masses, or stable light |
| [Independent challenges](crosschecks.md) | Retuned gravity, hidden species, and correlated detectors |

The window includes the current study. At the preceding boundary, [LAW-0191](../LAW-0191/README.md) already limited the weight of a particular moving signal to less than 14.25% in its shell and reference convention. That observation helps explain why later checks must follow residues as well as dispersions.

[Repository audit](history.log) checked all 99 predecessor ZIP hashes, 12,322 individual manifest entries by SHA-256, and the entire archived payload against each study's Git blobs at the parent head. The audit reran all 100 standalone SMT-LIB files found there. The result was 71 UNSAT and 29 SAT. The older 581 Lean source files were counted and hash-checked. They were not all recompiled. Embedded solver programs and prior numerical simulations were not all rerun. Parent LAW-0290 and this study had full replays. The current study is outside the historical ZIP scan to avoid a self-referential hash.

## The new common test

Let m be half the free pair's rest energy and use the same metric and speed convention to measure all three responses. In the local stationary frame write
$$E_i(p,\Phi)=w_i+\frac{\alpha_i p^2}{2m}+m g_i\Phi+\cdots,\qquad w_++w_-=2m.$$
No individual rest-energy origin is required. The two measured accelerations in units of the ordinary one are $a_i=\alpha_i g_i$. A clock made from the additive pair energy measures the potential response $R=(g_++g_-)/2$ in units of the minimal redshift. Its free pair squared-energy slope is $H=2/(1/\alpha_++1/\alpha_-)$. Then
$$2R=\frac{a_+}{\alpha_+}+\frac{a_-}{\alpha_-}.$$

If the largest absolute fractional discrepancy from one is ε and $0<H\le1$, then $1+\epsilon\ge R\ge (1-\epsilon)/H$. Thus

$$\boxed{\epsilon\ \ge\ \frac{1-H}{1+H}}.$$

This is sharp when the accelerations are both $1-\epsilon$ and the redshift is $1+\epsilon$. [Lean](Stable.lean) proves the inequality and equal-error construction in reciprocal slopes, and the common-response bound. [Z3](gates.log) checks the B exclusions, saturating witnesses and a counterexample with an independent clock offset.

| Model | H | Minimum largest discrepancy with independent responses |
|---|---:|---:|
| A before repair | 78/95 | 17/173 ≈ 9.83% |
| B after repair | 9/11 | 1/10 |
| B restricted to a common response | 9/11 | 1/7 |

This targets a specific use of one additive energy as a clock and source of motion. For an extra normalized clock contribution d, the B bound becomes $d\le(20\epsilon-2)/9$. To reach one percent while preserving the measured inertias, the new effect must contribute **at most −0.20** to that normalized response. A bound state's rest normalization and kinetic slopes can themselves change. A calculation including binding and detection may escape the bound. Treating a detector offset as a new free fit would lose its predictive force.

## Six checks to carry forward

1. **Separate shape from units.** In the fixed 91-group example from 0213–0214 a single scale rescaling cannot reduce the worst relative error of the two crossings below about 2.256% using the reported central values. A new spectrum is a different model.
2. **Count hidden channels.** Eight-field spectra with multiplicities (2,1,5) and (1,6,1) have equal normalized projected propagation and equal weak inverse moment 41. The normalized absorptive cut at squared energy 2 differs by $1/(2\sqrt2)$. Identical replicas still need a separately calibrated charge.
3. **Measure a frequency and momentum together.** The speed-capped swap in 0244 gives gain-cancelled ratios 357/407 and 1190/1221, differing by 10/9. This works with separable gains. A nonseparable transfer can imitate it.
4. **Remove one more fitted term.** The four-background finite difference in the unpaired 0271 model gives approximately 220.903 GeV² using its rounded midpoint. It eliminates a quadratic counterterm. A new cubic term or matching all partners defeats this test.
5. **Control the apparatus upstream.** At single probability 0.369502, even exact agreement of all independent triple marginals leaves the fourfold rate anywhere between 0 and 0.050449. A shared source and a shared gate producing identical bit tables remain indistinguishable after downstream thinning. Inject separately tagged signals before the suspected gate, bypassing the common source. This corrects the earlier suggestion that downstream loss randomization could suffice.
6. **Hold physical momentum fixed.** At fixed integer mode n as the ring grows, the B pair squared slope tends to $9/11+33\,\mathrm{dist}(6n/11,\mathbb Z)^2/(10n^2)$. The first mode gives 3/2, the second 33/40 and the eleventh 9/11. The first apparent excess is an error in estimating a continuum derivative. The second perfectly mimics a different preparation. Vary box size and n together before applying the bound.

## Research decision

Keep the common kinetic framework as a falsifiable low-energy test. Reject the present scalar benchmark for a universal ordinary-matter interpretation under the stated assumptions. Preserve the earlier force-range proposals as separate models until one action derives the charge spectrum, source and temperature history. The next calculation should derive the binding contribution to the clock from that same action and check it against the required size, as well as its effect on free fall and photon conversion. Neither calibrated elapsed time nor absolute length is identified by the combined relative readings. A fundamental metric with those records remains possible in every sector. See the [eleven-sector ledger](README.md).
