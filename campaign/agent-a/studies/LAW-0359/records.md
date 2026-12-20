# Can an observer certify the energy window from order records?

[Plan written before scoring](recordplan.md) · [Reader and evaluator](records.py) · [Results](records.log) · [Preceding instrument](../LAW-0358/order.md)

**Independent instrument audit.** The input from the primary study was the requested [1.98,2.02] window. No branching or response scores entered this test. At the largest dose a moving carrier of invariant energy 1.989975 qualifies in 1,993 out of 2,048 synthetic preparations. A carrier of energy 1.959592 can imitate energy 2 perfectly if one transverse measurement is absent or its timing is uncontrolled. Dose alone cannot fix either ambiguity.

## Two readings and a separate bridge between them

Supply five independently sprinkled flat 3+1 causal diamonds of the same proper span H in a common apparatus frame, at rest, with identified tips. Set c=1 and express coordinates in units of H. Each diamond has N conditioned interior events, equivalently independent uniform positions. A fraction [P,Q] between timelike marks gives an estimate of the fourth power of their proper duration relative to H by the spacetime volume law. Marks and their interpretation are supplied. The simulation draws the sufficient counts directly.

* **Duration.** The first and second hosts give initial and final marks one full phase cycle apart on a central rest line, one from a reference and one from the pump. The reader uses the fourth roots of the two binomial fractions to estimate A and T respectively. The hidden values are both .22. No absolute span follows from the counts.
* **Length.** The remaining hosts each carry a phase probe on one of three supplied orthogonal axes. Its marked event has unknown time h and radius r from the center. Two disjoint intervals, from initial tip to mark and from mark to final tip, give joint multinomial fractions u,v. The true fractions obey $\sqrt u=h^2-r^2$ and $\sqrt v=(1-h)^2-r^2$. Thus $h=(1+\sqrt u-\sqrt v)/2$ and $r=\sqrt{h^2-\sqrt u}$. No reading from either clock enters this radial inference. Hidden h=.50 and r=.085 give equal marginal probabilities. The measurement determines a radius relative to the host under the supplied geometric law. Relative orientation is an extra input.
* **Invariant energy.** Use a rest reference of known energy 2, a common phase per action and an affine timelike pump phase $(t-\mathbf b\cdot\mathbf x)/T$ in cycles. Thus $\omega=2\pi/(H T)$ and $E=2(A/T)\sqrt{1-\|\mathbf b\|^2}$ in the reference units. This uses the special relativistic cone and cancellation of the assumed common $\hbar$. Each probe compares the pump phase at its mark with that at its own initial tip. Its wrapped reading f obeys $f+j=(h+\delta-r b_i)/T+e$ for an integer j. The delay error is bounded by .00025 host spans and the phase error by .001 cycles. These refer to a stationary probe that can sample late or early relative to its mark. The simulation draws each error uniformly and shares draws across alternatives. The bounds below need only the error limits.

Use two-sided Clopper–Pearson marginal intervals with each tail .05/16 for two clock fractions and six radius fractions. A union bound gives simultaneous coverage at least 95% for a single preparation at a chosen dose, including the two negatively correlated fractions in each radius reader. No independence of inferred h and r is used. Compute h limits by opposite corners and r limits by like corners since the derivatives of $r^2$ with respect to $\sqrt u,\sqrt v$ are $h-1,-h$ on the physical domain. A nonpositive lower radius or unusable time produces no certificate.

Enumerate the integers allowed by the phase equation and $|b_i|\le1$, enclosing $(h+\delta-T(f+j-e))/r$ over the box. Take the hull over all wraps for each component. Summing minimum and maximum component squares bounds the norm squared. Intersect with the timelike condition before evaluating E. The resulting outer bounds L,U are conservative even if the extremizing parameters cannot coexist. Numerical evaluation uses floating point. The coverage argument concerns the exact mathematical intervals.

The **carrier** qualifies if its entire interval lies in the window. For the **packet** test, assume independently certified invariant energies within ±.1% of the carrier and use $[.999L,1.001U]$. Reject only when the entire interval is disjoint. Otherwise record no decision if containment fails. This is a conditional test of a compact band. An exactly time-limited nonzero drive cannot have compact frequency support since its Fourier transform is analytic. Any practical replacement requires a separately measured tail probability and the relative detection probability for that tail. A bound ε on incident contamination alone permits an accepted fraction of contaminants up to $\epsilon/(\epsilon+(1-\epsilon)a)$ if the valid packet is accepted with probability at least a and contaminants could all pass. For a near zero this can swamp the sample.

## Cost in counts

Each entry uses 2,048 trials. RMS values are relative errors, pooling the three radii. The last three columns count correct **packet** decisions at the indicated transverse slopes. No outright incorrect decision occurred. Every other trial was inconclusive.

|N per host|Reference RMS|Pump RMS|Radius RMS|0 inside|.10 inside|.20 outside|
|---:|---:|---:|---:|---:|---:|---:|
|262,144|1.013%|1.022%|4.547%|0|0|0|
|1,048,576|.504%|.493%|2.248%|0|0|0|
|4,194,304|.252%|.256%|1.136%|0|0|0|
|16,777,216|.127%|.127%|.565%|859|0|12|
|67,108,864|.062%|.063%|.279%|2,048|6|2,042|
|268,435,456|.030%|.031%|.140%|2,048|1,993|2,048|

The first grid setting to clear 90% for all three cases is $5\times2^{28}=1,342,177,280$ events total per preparation. This is a sufficient simulated setting for this reader. A smaller sufficient budget could exist. For slope .10 at that dose the individual Wilson 95% interval on packet qualification is [96.52%,97.93%], with 55 undecided. All 2,048 corresponding carriers qualify. None of the enclosures missed the true energy, required multiple admissible wraps or lacked usable inputs. Repeatedly attempting qualification until a pass would require an additional error budget.

## Failure mechanisms

1. With only two axes, adding $b_3=.2$ preserves every permitted record yet sends E from 2 to $2\sqrt{.96}$. With the third axis present, a sampling offset $.2r=.017$ outside the delay allowance cancels the new phase exactly. Reading a repeatable phase at a mis-timed mark can lose the entire signal. A non-affine phase could also vanish at these probes yet have a different local gradient.
2. Without an absolute reference, rescale H by 1.02 and proper density by $1.02^{-4}$. Counts and phase patterns match while the nominal rest energy becomes 1.960784. A common calibrated reference rules out this particular rescaling. It does not derive a universal action scale.
3. The clocks and rulers depend on the future tips being available. They can qualify a later pulse only with stability across preparations. Nothing here demonstrates autonomous causal control of the pulse measured. The affine wave, reference gap, cone, independent uniform density law, equal host spans, rest and direction marks, bounded delays and spectral width are all supplied. A fundamental metric producing the same records remains possible.
