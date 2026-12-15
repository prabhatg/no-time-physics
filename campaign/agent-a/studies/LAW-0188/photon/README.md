# LAW-0188 • A passive retarded response on the shared gauge links

**The circuit carries conserved pulses. It does not establish a Maxwell photon.** The contact used to balance work is an additional physical assumption. Removing it makes the delayed response active for a suitable pair of pulses. Neither the earlier [negative direct-link work result](../../LAW-0187/control/README.md) nor the [signed action limitations](../../LAW-0186/maxwell/README.md) are overturned.

[Initial design](design.md) · [Exploratory screen protocol](screen.md) · [Derivations](theory.md) · [Scores](score.log)

## A concrete dynamical test

On exactly the supplied fixed orders, let C denote the signed edge incidence of two-cover diamonds. Supply an edge current J=Cᵀu and receive a Wilson phase increment CY. Take unit impedance and solve a=J+Ka and Y=a+Ka in causal order. The operator K reads loop increments, sends normalized amplitudes from a completed loop to a strictly later opening loop, and emits reciprocal edge increments. This gives a finite retarded inverse. The gradient is killed at both ends of every delayed term. The contact transmits gradients unchanged, leaving closed readouts unaffected. The work JᵀY equals ‖a‖²−‖Ka‖²≥0. The auxiliary outputs and the stages of their energy ledger are detailed in [theory.md](theory.md).

This is an imposed linear tangent dynamics on the actual U(1) links. A conserved test current can be measured by the response of a second closed Wilson contour. No precomputed scalar propagator is substituted for the receiver. The circuit has neither a dynamical charged sea nor an autonomous continuum stress tensor. Fan normalization uses the fixed future wiring. Checks of remote interventions change the current on that fixed network.

**Sampling.** Each count uses 12 shared histories in each dimension. Select the first eligible pair by closing atom, opening atom and contour index. The two unit edge pulses have disjoint supports. A hit requires magnitude above 10⁻¹². The number of 3+1 histories with any such pair is 0, 8 and 12 at n=128,256,512. Missing pairs score zero. The number with two complete three-dimensional probe bases is 0, 6 and 12. In 1+1 every history has a pair.

**Magnetic readout.** Among loops closing by t=1 and separately among loops opening at or after t=1, form their matrices of electric and magnetic areas from the sampled coordinates. Project the three magnetic columns off the span of all three electric columns. Map each residual column to edge currents by Cᵀ and orthonormalize by singular value decomposition, rejecting a basis with any singular value ≤10⁻¹⁰. Thus the probes are blind to constant electric fields in the original lab. They are externally selected magnetic moments. Their response rank is not a count of propagating polarizations. All lab comparisons keep the same contour currents and the same background field.

## Results at n=512 in 3+1

| Retarded rule | Mean absolute pair, supplied field | Hits in vacuum | Median three magnetic singular values |
|---|---:|---:|---:|
| Order and Wilson flux | 5.19×10⁻⁶ | 0/12 | 1.20×10⁻⁵, 1.86×10⁻⁶, 6.41×10⁻⁷ |
| Lab transverse projector | .001125 | 12/12 | .001249, .000635, .000190 |
| Invariant screen, exact spans | 8.28×10⁻⁸ | 12/12 | 2.13×10⁻⁷, 8.92×10⁻⁸, 2.72×10⁻⁸ |
| Invariant screen, count spans | 2.08×10⁻⁷ | 12/12 | 1.43×10⁻⁷, 7.71×10⁻⁸, 2.38×10⁻⁸ |

- **Order and flux.** The derivative of 1−Re W vanishes on trivial links. Although it gives a delayed response at the supplied field, it gives one in all 36 disjoint 1+1 pairs too. There is no independent transverse Maxwell wave in 1+1.
- **Lab projector.** This law supplies spatial directions and the transverse plane. Its 1+1 transverse output vanishes by construction. For a normalized random conserved pulse, its root mean square delayed norm is .0006855. Rebuilding the law at rapidity log 2 changes the result by .001160 RMS. The order-and-flux rule gives .000009398 and zero change. A fixed closed-loop readout depends strongly on the chosen lab for the spatial projector.
- **Invariant screen.** This extension followed the first scores. A mixed three-vector Gram determinant projects out the two timelike contour displacements without choosing a lab. Its exact value is zero in 1+1. Every entry uses only comparable intervals, permitting squared durations proportional to (count+1)^(2/d). At n=512 the resulting 98,840 coefficients in 3+1 have pooled cosine .0710 with the exact vector. In 1+1 the count version gives 4,393 nonzero coefficients among 6,144 sampled bridges. That last test probes the screen itself. The exact screen has a uniform contraction gap. Absolute consistency for spans bounded below is proved separately in [theory.md](theory.md).

**Causal support and passivity.** The initial two constructions passed all 72 history checks of current conservation, gauge perturbation, remote null and work balance. The largest energy defect was below 2.2×10⁻¹⁴. A strictly later contour is wholly timelike separated. In flat 3+1 free Maxwell theory a light-cone supported Green function and its derivatives give zero between such contours. All three vacuum-capable rules show timelike tails. These are finite-resolution failures of the exact free-field prediction. A causal upper bound alone gives no signal speed, positive continuum spectral weight or transverse pole residue.

**Time.** Precedence controls the circuit and counts set a proposed duration in the screen. The lab cuts, boosts and normalization checks use the supplied spacetime. No independent physical clock follows.

**Distance.** The geometric rules use supplied coordinates. The count version estimates only comparable intervals and still takes d as input. A magnetic area basis also needs the embedded geometry. No independent rod or spatial propagation speed follows. A fundamental metric with the same records remains allowed.

## Replay

From LAW-0188 run `bash photon/replay.sh` with Lean 4.19 and the parent requirements. The [Lean file](Pulse.lean) checks seven integer identities or implications. [Z3](audit.py) checks twelve negated real algebraic statements, and SymPy independently checks the two-dimensional rank identity. The network and continuum arguments remain analytical. The replay regenerates [pulse.dat](pulse.dat) and [screen.dat](screen.dat) with their header descriptions and compares the [aggregated results](score.log). The initial order model is labeled scalar in the raw output because it passes one channel on each bridge. The lab model is labeled vector. All trial rows are retained.
