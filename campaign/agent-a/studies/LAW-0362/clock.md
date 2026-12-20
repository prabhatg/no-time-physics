# Two phase readings for timelike spectroscopy

[Pre-score design](clockplan.md) · [Independent instrument](clock.py) · [Full output](clock.log)

**Result.** Measuring two oppositely directed phase changes makes the invariant energy much less sensitive to a boost than subtracting independent frequency and momentum estimates. An unnoticed delay of .001 reference cycle can still move the inferred energy across the pair threshold. One additional phase mark removes this particular ambiguity. The geometric mean itself is established physics. For example, [the astatine photodetachment experiment](https://www.nature.com/articles/s41467-020-17599-2) used co- and counter-propagating measurements for Doppler cancellation. The calculation here tests a different apparatus, with order counts, a folded light path and independent timing. I received the two material masses, four target settings and tolerance before scoring. I read the earlier instrument reports linked from the design and received no 0362 shear scores.

## What the observer gets

In flat 3+1 dimensions use a central reference transition of energy 1, with period $2\pi\hbar$ in those units. Time is measured in those periods and length in light travel per period. A test carrier has phase $qt-kx$ in cycles. The assumption of a common conversion from frequency to energy is explicit. The target is $m=\sqrt{s}=\sqrt{q^2-k^2}$. This is a calibration of a coherent drive. It does not imply that the two outgoing particles can be assigned observable absolute phases or that the drive has zero linewidth.

1. **Duration.** Observe a central phase advance W over a subinterval. For a host H of 512 reference cycles, count the fraction $f_t$ of host events between the marked endpoints of this subinterval. Its estimated duration is $H f_t^{1/4}$. The independently inferred temporal frequency is $W/(H f_t^{1/4})$.
2. **Distance.** On an independent host read the fraction $f_r$ in the diamond between emission and return of a radar pulse reflected on the positive x axis at rest. The nominal radar radius in reference lengths is $R=H f_r^{1/4}/2$. This uses a null propagation assumption and zero reflection delay. There is no prior equality between R and the temporal calibration interval.
3. **Wave.** Read unwrapped phase differences U on the outbound leg and V on the return leg. For a stationary mirror with instantaneous reflection, $U=(q-k)R$ and $V=(q+k)R$. The estimates are
$$
 q_r=\frac{U+V}{2R},\qquad k_r=\frac{V-U}{2R},\qquad m_r=\frac{\sqrt{UV}}{R}.
$$
The phase at the reflection event must be reported. This could use a coherent pilot and winding records, or synchronized phase monitoring along each leg. Correct cycle counts are a substantial resource. An absolute phase offset common to all three endpoints cancels. A slip in the small leg does not. The two frequency measurements must agree within their intervals. The cancellation-prone alternative substitutes the independent temporal frequency for $q_r$ in $q_r^2-k_r^2$, losing the common radius error.

Hidden durations for the round trip and the temporal test occupy .75 and .8 of their respective hosts. Each stream gives N independent events conditioned on host count. Within each host uniform Poisson intensity and the fourth-power volume law supply the binomial parameter. The reader receives only counts, H and phase changes. Endpoint phase errors are independently drawn in [−.001,.001] cycles and shared at the reflection. Each phase difference is bounded by .002 cycles. The two marginal 97.5% Clopper–Pearson intervals give at least 95% simultaneous coverage by the union bound. Use worst-case positive phase and duration endpoints in the ratios. Coverage applies within this model to each preparation, with no multiple-preparation guarantee.

## Count and phase costs

A preparation qualifies at a test setting if the inferred invariant interval is entirely within ±.5% of the target, the two temporal frequency intervals intersect, and the invariant interval determines which thresholds 2 and 3.4 are open. A nominal target is used only to score this result. The trial output reports wrong threshold classifications, frequency conflicts, threshold ambiguities and misses of simultaneous interval coverage separately. Categories overlap. There were no wrong classifications for the four primary energies. At 3.401 there were 33 wrong decisive calls at 100,000 and four at one million across all boosts. The latter four also passed the ±.5% qualification criterion. None were wrong at ten million. Conditional sampling, exact winding and marks were supplied for every start. The table uses 2,048 synthetic preparations per cell.

|N per host|Minimum qualified over 2.5, 3.5, 5, 10 and boosts 1, 2, 20|At 2.5 and γ=20, radar RMS|Temporal duration RMS|Folded energy RMS|Independent subtraction outside ±.5%|
|---:|---:|---:|---:|---:|---:|
|100,000|1,937|.1151%|.0922%|.1152%|2,037|
|1,000,000|2,041|.0368%|.0298%|.0370%|2,004|
|10,000,000|2,043|.0112%|.0096%|.0118%|1,909|

At 100,000 events, 417 independent subtractions in this cell give nonpositive squared energy. At m=3.401 and ten million per host, 1,228, 1,188 and 827 qualify at boosts 1, 2 and 20 respectively. The threshold lies only .0294% below the nominal center. At γ=20 there are 1,220 unresolved threshold intervals. This makes a .5% relative criterion inadequate to establish a channel opening nearby. These counts exclude phase calibration, rejected host exposures and all pair-production preparations.

## Exact counterexamples and a repair

**Delay.** Let the apparent radar radius be R. Move the mirror closer by $\delta/2$, hold the signal for δ periods, and take the phase reading at release. The observed phase differences are now
$$
 U=(q-k)(R-\delta/2)+q\delta,\qquad V=(q+k)(R-\delta/2).
$$
Both clocks, both phase changes and all central count distributions agree with those of a prompt mirror at R and apparent momentum $k' = k-(q+k)\delta/(2R)$. At γ=20, R=192 and δ=.001 the inferred invariant is .2077% high. The true 3.399 becomes 3.40606, moving the drive above threshold on paper. Every delayed trial at ten million events missed the true invariant interval even though the two frequency checks generally agreed.

**Exploratory extra reading.** Report both receipt and release phases. Use U and V only for propagation and B for the dwell phase. Then $q=(U+V+B)/(H f_r^{1/4})$ and
$$
 m=q\frac{2\sqrt{UV}}{U+V}.
$$
The sum telescopes, so its error bound is .002 cycles. For $U<V$ the additional factor increases with U and decreases with V. The exploratory test uses one radar host of ten million and no independent temporal check. It resolves 823/2,048 starts at 3.399 and 852/2,048 at 3.401 with zero wrong classifications under the same delay. All 2,048 starts each at 2.5 and 3.5 are correctly classified. Mirror motion during the dwell would invalidate the equal-leg premise. Recording both endpoints requires another accessible event.

**Geometry and intensity.** An unmonitored transverse momentum .15 changes the true invariant from 3.401 to 3.397691 with all x-axis readings unchanged. Two additional independent axes or an externally certified collimation bound are essential. Another rival stretches both measured intervals by 1.01, divides q and k by 1.01 and multiplies intensity inside each subdiamond by $1.01^{-4}$. Compensate the outside intensity to preserve the total host mean. The measured phase and count laws then agree while 3.401 changes to 3.367327. Comparing independent equal-volume references can test this density model.

The durations and distances here are ratios reconstructed from order records, with the frame, reference gap, phase standard, light cone, axes, regularity of intensity and propagation model externally supplied. No absolute scale or independent gravity normalization follows. A fundamental metric reproducing the same records survives.
