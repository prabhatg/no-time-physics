# A transient crossing with no identified plateau

[Protocol](design.md) · [Added controls](controls.md) · [Solver](drift.cpp) · [Counts](summary.log) · [Model sensitivity](posterior.log) · [Moving shell](kicksfit.log)

At mt=20,000 the two 56³ runs at mL=32 give J=.17770 and .17612. The second falls below the parent .17457157 twice, at 18,720 and 19,840. Its minimum is .17365. With the homogeneous bin restored its minimum is .17623. A small shift in spectrum interpretation, time averaging or volume can matter more than the crossing margin.

## What was evolved

The [48³ continuations](small.data) use the inherited final state at 4800 with spacing at that time. Switch to symmetric kick–drift leapfrog with steps 1/10 and [1/6](fast.data). The [56³ calculation](finer.data) and its [seed control](second.data) start at zero with the original initial generator and use 1/8 throughout. [The wider run](wide.data) uses mL=36 with 56³, seed 268. The smaller box has mL=32. Freeze expansion locally. Even the entire run spans less than 9×10⁻⁷ initial Hubble times. This approximation does not address chaotic trajectory decorrelation. The previous 48³ record before 4800 had used a higher-order split. The resolution comparison changes both step and preparation history.

Every 160/m save energy, UV share, radial count excluding and including zero, instantaneous trace ratio, angular count below .20 and .30, full nonzero angular count, radial fraction and phase charge. Counts use [the parent spectral partition](../response/projection.py), normalized by each record's energy. The nonlinear radial potential is assigned to positive shells. The leapfrog velocity is centered on the field at readout. No interpolation of profiles. These sparse times cannot give unbiased pressure averages at oscillation frequencies.

| Grid and seed | Last accepted mt | Final UV | Last accepted five-point mean J | Conditional s floor at that mean |
|---|---:|---:|---:|---:|
| 48³, 268, 1/6 | 13600 | 6.83% | .19380 | .21307 |
| 48³, 268, 1/10 | 14400 | 6.44% | .19523 | .21493 |
| 56³, 268 | 20000 | 3.52% | .18022 | .19510 |
| 56³, 269 | 20000 | 3.38% | .17643 | .18997 |
| 56³ wider | 9440 | 8.73% | .18663 | .20367 |

Last accepted means use UV below .05. All relative energy excursions stay below .0064. On common accepted five-record blocks the maximum differences for step, spatial refinement, seed and larger box are .00278, .00865, .00395 and **.01190**. Volume plus spacing fails the .01 transfer tolerance. Neither high-mode control nor convergence is guaranteed by energy conservation.

The last two five-record means on 56³ imply effective drains 43,310 and 57,376 Hᵢ under the logarithmic finite-difference convention. They are noisy and exceed .0091 by millions. The displayed s is a *conditional* floor, if the count became physical and its loss rate abruptly obeyed the slow ceiling at that mean. The [continuous theorem](../comparison/README.md) does not imply that it will. For illustrative frozen J=.114, .170, .190 the s floors are .09944, .18116, .20811. No cosmological delay is measured by the field run.

## What can be inferred about J∞?

[Arb calculation](posterior.py) uses complete nonoverlapping five-snapshot blocks until the first UV failure. Fit J=b+A g(t/t₀), with g(x)=x^(−p) or exp(−p(x−1)), t₀=4800. Evaluate g at all times in each block. Use uniform discrete b=0,.002,…,.240 and p=1/8,…,2 in 1/8 steps, uniform A on [0,.5], independent normal block errors σ=.004 or .010. These scales are sensitivity choices motivated by the observed controls. Integrate A by completing the square, then sum the discrete prior. Arb encloses this calculation at the printed inputs. It does not certify the functional form, independence or the tail of the field solution.

| Path | P(b below ceiling), power | Exponential | Power median and central 90% | Exponential median and central 90% |
|---|---:|---:|---:|---:|
| 56³, 268 | .973 | .698 | .114 [.008,.172] | .170 [.112,.182] |
| 56³, 269 | .983 | .798 | .114 [.010,.170] | .166 [.112,.178] |
| 56³ wider | .713 | .585 | .160 [.032,.186] | .170 [.056,.188] |
| 48³, 1/10 | .546 | .220 | .170 [.024,.194] | .190 [.114,.198] |

This table uses .004. Giving the two extrapolation rules and two low-UV terminal seeds equal weights after each separate fit gives .863 as a sensitivity summary. At σ=.010 the same average is .662. The five-path equal-weight averages are .640 and .578, respectively. These are model averages with fixed weights, not evidence for unique probabilities. There is no prior-independent answer. In particular the original wide and 48³ boxes do not pass the UV test through the endpoint. Other starting times and last-quarter holdouts are in the log.

On the first 56³ run, fitting the first three quarters of complete blocks by least squares predicts the remainder to RMS .00116 for power and .00108 for exponential, with fitted floors .022 and .172. The short forecast does not discriminate the tails. Any decreasing continuation approaching b below the last point can be joined with matched negative slope by choosing an exponential rate. No data past the join have been observed. A positive asymptotic lower bound from the global conserved charges is unavailable for this count, as the [homogeneous rival](../trace/README.md) illustrates.

## Additional pulse controls

Recreate the 56³ fields through 4800 with the same solver and check the UV value at the join. Kick the first moving harmonic using the higher-order tangent solver, keeping the .25 sampling and the parent fitting protocol. The 48³ amplitude width .002680 becomes .003612 at 56³, .001611 at the other seed and .003203 at larger volume (different momentum). Held-out errors 11.76%, 6.29%, 3.80% give mixed outcomes. The width range across preparations is larger than the single-run fitting spread. It is not a confidence interval. There is no justified identification of a damping rate with a net loss of particles.
