# Paired bounds for a clock echo and an independent marked span

If two preparations give a restricted instrument exactly the same available record, any single-valued forecast from that record has the same value on both. For benchmark readings separated by Δ, the minimum possible worst absolute error is Δ/2, attained by the midpoint. The following are two applications to released synthetic readings. The last digits in the bounds are properties of the archived numerical outputs.

| Study and returned trials | Record available to the restricted predictor | Distinguishing observable | Minimum worst error |
|---|---|---|---:|
| T373, f3-p-0 and f3-m-0 | In each half-exposure, an equally populated pair of frequency offsets +δ and −δ. Same pulse, duration, pressure settings and reference. | Echo +1 and −0.983408081006229 | 0.9917040405031145 fringe units |
| G439, f1-p-0 and f1-m-0 | Center trajectory and common impulse; at the read gate both center marks are 0.2026266490918806. | Endpoint separation 3.3032404692422155 and 2.6967595307577845 | 0.3032404692422155 length units |

For T373 the joint preparation differs: each site retains its offset through the echo in the first trial, and flips it in the second. The gate duration of 0.53, heat fraction 0.8, spin rotation and refocusing pulse are prescribed. Reading the switch setting or tracking a site's two offsets makes the inputs distinguishable; the registered paired-history forecast then predicts both. This is a clock-contrast test, separate from a frequency or elapsed-time measurement. [T373 cases](../../experiments/T373/cases.json) · [Raw echo readings](../../experiments/T373/scores.csv)

For G439 the odd mode is initialized with opposite velocity in the two trials. The center obeys the same uncoupled equation with identical initial conditions, so the two full center histories coincide in this model. A separately marked separation reads the odd mode and resolves the ambiguity. The underlying coordinates, rest length of 3, externally timed gate and equal-mass spring law are supplied. The closed-form normal modes give a half-separation of 0.303240415900734. Doubling the integration resolution shifts each measured span by 4.00×10⁻⁸. [G439 cases](../../experiments/G439/cases.json) · [Raw span and center marks](../../experiments/G439/scores.csv) · [Numerical refinement](../../experiments/G439/refinement.csv)
