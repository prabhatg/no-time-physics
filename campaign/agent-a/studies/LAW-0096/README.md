# LAW-0096 · Can a finite detector tell which visit it recorded?

A stationary calculation predicted the two clock readouts, mechanical recoil and detection statistics of a first transit. Then we let the apparatus circulate. **The same position of a reference packet selected a 22.01% joint return on its first visit and 6.06% on its second.** A second reference separated those visits over the tested window. It also discarded most observations. Specifying which ensemble of visits to read is a physical part of this prediction.

[Protocol](protocol.md) · [Stationary predictions](locked.json) · [Closed run](timed.json) · [Reference test](reference.md) · [Gravity test](gravity.md) · [Next question](next.md)

![Two gate openings and the change in the memory readings](visits.svg)

This is a synthetic test of specified laws. The clock experiment uses a finite, time-independent Hamiltonian with reversible links and no absorber. It still assumes a prepared coherent state, two material spectra, lattice distances and a jointly defined preparation surface. The gravity extension transfers an ensemble energy into a separate classical model. No experimental confirmation, independent review or derivation of the Standard Model or general relativity is claimed.

## What was predicted

LAW-0095 left the detector, its energy supply and the fate of its records open. Here two incoming waves travel relative to two finite supports. Internal excitation takes kinetic energy during transit and returns it on exit. The labels S and R denote two paths at one device and three at the other. A return means both memories are flagged and both read their ground outputs. Every probability below counts all launches unless the reference selection or conditioning is explicit.

| Setting | Predicted return | Closed return | Both flagged | Return with path tags | Path negativity |
|---|---:|---:|---:|---:|---:|
| Independent | .06666 | .06666 | .97868 | .16311 | 0 |
| Joint sign | .22023 | .22014 | .93800 | .15633 | .15541 |
| Sign and force | .14656 | .14651 | .91891 | .15315 | .12496 |
| Lighter supports | .28022 | .28005 | .94354 | .15726 | .15556 |
| Heavier supports | .17314 | .17306 | .93265 | .15544 | .15436 |
| Narrow packets in momentum | .18085 | .18081 | .94772 | .15795 | .09875 |
| Broad packets in momentum | .27329 | .27313 | .92489 | .15415 | .25764 |
| Detuned with force | .13212 | .13202 | .89784 | .14964 | .12010 |

The sign and the extra force are invisible on either isolated arm. With both excited paths occupied at overlapping positions, their return contrasts are +.153475 and −.073629 respectively. In the two launch orders with well separated packets the sign changed return by less than .000004. The separation controls have small tails. With either contact model the largest change from the corresponding independent return was below .000005. A single forecast using only isolated calibration cannot be within .01 for both sign and force on overlap.

All **154** primary absolute discrepancies, 14 cases times 11 readings, passed .01. These quantities are correlated. Four flags sum to the collected weight and several readings use the same density matrix. The largest error was .005765 in signed R support momentum on the detuned case. The largest return error was .000172 or less. The two signed clock quadratures for the sign case were (−.208094, −.294032) and (.129848, −.504131). The outgoing stationary approximation lost as much as .006522 probability on the broad packet. We kept that loss. The closed run's largest sampled norm and energy deviations were below 4.5 and 8.3 times 10⁻¹⁵. These are numerical checks, with no observational error bars.

## Hamiltonian and apparatus

Use ℏ=1, angular phases in radians, and a common lattice pitch. In the two zero-total-crystal-momentum sectors, a relative momentum k gives the carrier k and support −k modulo 2π. The six path components on a 320 by 320 torus span 614,400 complex amplitudes. The larger geometry uses 1,204,224. For each pair i,j the generator is

$$
H_{ij}=a+b-\tfrac a2(T_x+T_x^\dagger)-\tfrac b2(T_y+T_y^\dagger)
 +.21 i\,\chi_{[1,12]}(x)+e_j\chi_{[1,10]}(y)
 +\lambda i j\,\chi_{[3,9]}(x)\chi_{[2,8]}(y).
$$

Here a=1+1/M, b=1/1.15+1/M, e=(0,.135,.246), and λ is 0 or .22. T denotes a periodic shift. In both interacting variants the x link between 4 and 5 has sign −1 when ij is nonzero and 2≤y≤8. The sign product around a plaquette straddling the end of this strip is −1. Local rephasing of the coordinate basis cancels around a closed loop. An isolated arm therefore cannot calibrate this joint sign. The contact is an effective interaction on configuration space. Locality in ordinary 3D space, the mediator, Lorentz symmetry and the lattice dispersion all need separate tests.

In the path basis each initial component is the same cut Gaussian product divided by √6. The physical Hamiltonian is the conjugate by a position-controlled unitary W. On each arm an equal path input maps to a single ground input on the left. The middle exposes the energy paths. The exit is a Fourier analyzer with a uniform ground row. Farther right the output adds its label into a finite register and toggles a flag. The flags cover x≥17 and y≥15. A full path tag can be written between the active region and the analyzer and optionally undone there. Explicitly a hop from z to z′ is dressed by W(z′) and W(z)†. The periodic seam takes the right frame back to the left, undoing its records. Thus the apparent reset is built into the geometry. No elapsed time switches a gate. Degenerate copies and perfect basis operations are strong assumptions. A loaded metastable detector with a work barrier remains open.

The constant-frame representation evolves only the occupied subspace. For each flag block the mechanical trace gives a six by six matrix ρ. On double detection its entries are scalar products of outgoing mechanical branches. Its trace is the double probability. The single-device quadratures are the real and imaginary parts of twice the 10 element of the S marginal and three times the 10 element of the R marginal. The ground probability is the sum of matrix entries divided by six. Other analyzer settings needed to reconstruct ρ describe separate copies of the run. Likewise the recoil observable is −k in the incoming path convention, evaluated on all launches by a separate Fourier readout with the link dressing undone. It is a lattice quasimomentum in (−π,π]. Direct bare imaging after copying a position flag would change the momentum statistics.

The split of total energy into free bands, diagonal potentials and changed bond is basis dependent. In the sign case at label 30, S and R store .087587 and .103899, the changed bond contributes −.014073, and the rest is kinetic. The sum stays 2.202899. With the added force its diagonal pair term stores .039224 at the same observation. No continuously running common drive was supplied. The reference phase, switch positions and gap values were supplied. This tests transient clocks with degenerate output paths, leaving autonomous long-lived clock agreement unresolved.

## Two calculations and their accuracy

The stationary rule approximates an outgoing wave on open leads. For each momentum pair at its free energy E it evaluates

$$
\langle k,l|[1+V(E-H+i0)^{-1}]|\psi_0\rangle .
$$

With H=c+hX and (E−c)/h=cos θ, the outgoing resolvent uses coefficients −i(2−δₙ₀) exp(−inθ)/(h sin θ) multiplying Tₙ(X). A flat top and cosine taper regularize the finite expansion. The retarded sign, incident phase and assumption of a first outgoing passage carry information. No particular read time appears. A finite ring has discrete poles, so this is an approximation to an early scattering problem, with no general equivalence to all closed readings.

The closed evaluator diagonalizes the periodic one-dimensional generators on factorizable paths. On the two coupled paths it evolves with a separate C++ stencil and Bessel coefficients (2−δₙ₀)(−i)ⁿ Jₙ(ht) exp(−ict). The band plus potential fits the stated scaling by the row-sum bound. Both algorithms use Chebyshev mathematics and share the case ledger, preparation and final observable convention. One uses outgoing velocities, the other reads positions directly. A separate 80 by 80 sparse matrix exponential on the force path agreed with the closed stencil to 4.7×10⁻¹⁴ in vector norm at 112. The explicit copy check also bypasses the ground formula.

| Change | Largest absolute change in the 11 readings |
|---|---:|
| 94 vs 112, across the 14 settings | .003201 |
| Ring length 320 vs 448 at 112, sign | .000088 |
| 320 vs 360 stationary terms, sign | .000806 |
| 400 vs 360 stationary terms, sign | .000548 |

These are sensitivity samples, with no continuum extrapolation. The scale tests are separate from the 154 primary comparisons. Full [errors and energies](score.log) and [independent checks](audit.log) are retained.

## Information and the failure of permanent readout

Tracing the mechanical state already reduces path coherence. It leaves a conditional partial-transpose eigenvalue of −.155408 in the sign case. A product of the two measured conditional marginals predicts .132811 ground return per launch. Even allowing arbitrary correlated mixtures of product states cannot reproduce the inferred full matrix. For each product term the partial transpose is still positive, and so is any nonnegative weighted sum, as in [Peres](https://arxiv.org/abs/quant-ph/9604005). This requires common calibrated tomography and the same flag filter. A single ground count alone gives no such exclusion.

A complete unread tag makes the matrix diagonal, with return equal to one sixth of double detection and zero negativity. Exact inverse addition before mixing restores the untagged value. The final label memories still operate. Purifying the measured path matrix and applying explicit modular additions for tags and records reproduced every double-output bin within 9.5×10⁻¹³. This checks the circuit, conditional on the reduced matrix. The sign case's classical flag-and-label histogram has entropy 1.78369 nats, or 2.01637 with path tags unread. An ideal asymptotic reset of the joint classical output alone without side information would cost these coefficients times kBT under a [Shannon erasure bound](https://arxiv.org/abs/0801.2727). This excludes the tag tape itself. The full pure model has zero von Neumann entropy and no modeled reset bath.

At 112 the sign has .937997 double flags, at 210 only .014620 and at 340 just .033099. On the 448 ring the corresponding later probabilities are .893926 and .013235. The large difference at 210 is caused by the chosen seam. At least .46168 worst-case absolute error is unavoidable for any single number used to fit both 112 and 210 on the 320 ring without distinguishing the two observations.

There is also a general obstruction independent of the seam. For a fixed step of a finite-dimensional autonomous unitary, diagonalize it and divide each eigenphase circle into K bins. Among K to the power d plus one successive phase vectors for d eigenphases, two occupy one box. Their step difference returns the unitary within 2π/K of identity in operator norm. Taking multiples of an arbitrarily large starting stride puts returns beyond any proposed deadline. For an initially blank projector P with Pψ=0, the later occupied probability is bounded by the squared return error. A nonzero lower bound for all sufficiently late readings is impossible under these assumptions. The proof gives no useful laboratory lifetime. See also [Wallace on recurrence](https://arxiv.org/abs/1306.3925). The observed return of the reference gate is much weaker than a recurrence of the entire state.

## Reading by an event

After the primary scores we froze a [reference challenge](reference.md). A third freely moving packet selects a spatial window. A fourth, with a different band and circumference, can be required to concur. The full product state would have 88,080,384,000 amplitudes before explicit memory factors. Exact factorization is justified because these extra references do not interact. For each of 231 candidate chart points the gate weight w is the computed probability in the position window, or the product for coincidence. The conditional probability is Σ wP / Σ w over the chosen uniform sampling grid. Samples describe distinct preparations. This calculation does not model monitoring or back reaction.

| Prior over chart labels | Required references | Fraction selected | Both flags given selection | Joint return given selection |
|---|---:|---:|---:|---:|
| 0–160 | 1 | .111858 | .937972 | .220136 |
| 0–160 | 2 | .086886 | .937964 | .220135 |
| 0–460 | 1 | .078446 | .872528 | .140365 |
| 0–460 | 2 | .030466 | .937964 | .220135 |

The long one-reference experiment fails both .01 targets. It mixes nearly equal gate weights with conditional returns .220136 and .060594. Half their difference, .07977, bounds the worst error of a common prediction for the two visits. The two-reference criterion recovered the first-transit forecast over the long window. Interlaced sampling grids changed conditional probabilities by less than .00000076. A finite extension of the interval is enough to expose the problem with a single selector. No test here licenses a unique history for all future repetitions.

Uniform sampling in a coordinate is an assumption. Under a monotone relabeling its measure must be pushed forward as well. Resampling uniformly in the new coordinate generally changes the answer. The same conditional formula works in a stationary history representation supplied with the same weights. The missing resource is an operational selection rule for histories. This example establishes neither a fundamental external time nor its elimination.

## Gravity from a measured energy distribution

The [conditional extension](gravity.md) tests a classical conversion rule. The common input is the initial mechanical expectation E. Route only the S support kinetic expectation q=Σ P(k,l)(1−cos k)/M out of an inner spherical bank. All remaining energy stays there. The prediction uses the outgoing spectrum without normalization. The evaluator uses the finite state at 112. Tagging the path without changing its momentum distribution can alter the ground rate while leaving this q unchanged. A detector count is therefore insufficient to define the source. The conversion assumes spherical replication and sorting of many copies and a specified ratio of energy to proper mass. The GR calculation has no feedback into the motion. No microscopic process for building this source has been supplied.

For radii A=24, B=64 in geometrized units define f(m,r)=1−2m/r. The initial proper masses are u=3+E and 3. Matching at a fixed areal radius gives the proper mass μ=r(√f_in−√f_out). Thus the initial mass in the gap is m=u−u²/(2A), and the exterior ADM mass is C=m+3√f(m,B)−9/(2B). Replacing u by u−q sets the final gap mass h. The outer proper mass becomes B(√f(h,B)−√f(C,B)). C stays fixed by construction. The independent code solves the inverse jumps by root finding and verifies the energy flux.

During transfer in the gap use an outgoing metric with line element −f du²−2 du dr+r²dΩ². Here u denotes the retarded coordinate only. Set m(u)=m+(h−m)(3z²−2z³), z=u/D during the pulse and constant masses outside. The null stress is Tᵤᵤ=−m′/(4πr²). Integrating the local crossing energy gives ∫−m′du/√f on each shell. These two proper energies differ. For the fixed shells the pressure jump is

$$
8\pi p=\left[\frac{\partial_r f+\partial_u f/f}{2\sqrt f}+\frac{\sqrt f}{r}\right]_{\rm outside-inside},
\qquad \sigma=\frac{\mu}{4\pi r^2}.
$$

Each side uses its own retarded coordinate. The expression follows by projecting the fixed-radius acceleration on the outward unit normal, adding the angular curvature and taking the jump. Across both durations, 1,025 samples per pulse and 14 cases, max |p|/σ=.56920 or less. No equation of state or stability follows from this sampled inequality. Background on [radiative matching](https://arxiv.org/abs/1809.02729) and [static shell stresses and instability](https://arxiv.org/abs/2604.05980).

For gap mass w define α=√f(w,B). The center rate relative to infinity is √f(w,A)√f(C,B)/α. Hover acceleration at 40 is w/(40²√f(w,40)). Radar duration in outer proper units is

$$
2\alpha\left(\frac{A}{\sqrt{f(w,A)}}+B-A+2w\log\frac{B-2w}{A-2w}\right).
$$

The forecast uses these endpoint formulas. The check integrates radial lapse gradients and radial null paths and differentiates the log lapse numerically. It shares the model and endpoints. It does not solve the Einstein equations from unconstrained matter.

| Sign case | Quantity |
|---|---:|
| ADM mass before and after | 7.342665 |
| Inner proper loss | .166156 |
| Gap mass carried by the pulse | .130711 |
| Outer proper gain | .141189 |
| Change in sum of proper masses minus ADM mass | −.024967 |
| Center rate change | +.00478694 |
| Hover acceleration change | −.000106809 |
| Radar duration change | −.983089 |
| Exterior rate change at 128 | below 2×10⁻¹⁶ |

All 42 nonzero changes agreed to .567% or better against a 2% criterion. The sign-minus-force difference in rate changes was .000070288 versus .000070553 forecast, .3771% relative discrepancy. Proper flux and ADM residuals were below 5.4×10⁻¹⁵. The exterior null is enforced by spherical symmetry and the fixed exterior input. Interior response depends on energy placement. Durations 8 and 24 give the same endpoint data but change the peak inner pressure from .00013146 to .00007586 in the sign case. A measurement during transport distinguishes them. These probes share q, the conversion, radii and GR. Success is a consistency check across the models.

## Principles and outstanding tests

| Area | Supplied structure and evidence | What could break the transfer |
|---|---|---|
| Mechanics, waves and condensed matter | Lattice bands, finite recoil, calibrated gaps and reversible links reproduce first passage | Change the band or give the support internal phonons while holding its low-energy calibration fixed |
| Quantum mechanics, information, optics | Coherent mixing, Born probabilities and phase per action assumed. Negative partial transpose survives recoil | Independent local tomography with imperfect memories and uncontrolled phase |
| Atomic and molecular clocks | Two imposed spectra transfer distinct quadratures from the same motion | Predict a third transition and a surviving tick after the packet leaves |
| Statistical physics and thermodynamics | Output entropies computed. No bath or physical reset | Measure reset heat, work, missed counts and correlations with a finite reservoir |
| Special relativity | A preferred lattice frame remains | Compare boosted observers and an independent light cone |
| General relativity and ranging | Prescribed spherical GR responds to one support spectrum. Independent acceleration and light formulas use given radii | Obtain radii by a material survey, include source recoil, and compare the whole pulse |
| Electromagnetism and field theory | A signed link models a phase. No dynamical Maxwell field or derivation of charge | Replace the link by a finite field with Gauss constraints and measure radiated energy |
| Particle, nuclear, strong and weak physics | No color, nuclear binding, chirality or decay law tested | Predict a binding shift or flavor signal from a specified gauge dynamics |
| Fluids and plasmas | Null dust and prescribed surface stress only. No hydrodynamic closure | Include finite matter response, conductivity and stress perturbations |
| Astrophysics and cosmology | Idealized spherical transport only. No astronomical or expansion data | Separate mass relocation from total energy loss using independent light and matter channels |

**Time and distance remain separate.** The first-transit calculation removes an explicit duration at the price of an outgoing boundary condition. The reference test makes the sampling rule visible. A fundamental temporal model, a constraint with the same history weights, and a geometric model that supplies an equivalent preparation and readout remain indistinguishable here. The lattice pitch, survey windows and shell radii are given. The radial echo tests a consequence of those inputs. No spatial scale or value of ℏ emerged. No smallest universal principle set was identified.

## Audit and reproduction

The public sequence is [protocol](https://github.com/prabhatg/no-time-physics/commit/28df785492c78b857f4c861492e40c7a347f7f7a), [forecast](https://github.com/prabhatg/no-time-physics/commit/819fb822574d22a4373358525a0bc905ff657f18), [gravity extension](https://github.com/prabhatg/no-time-physics/commit/79c1140f4e2c2f0cf6429d96e60fd7029e236a6c), [reference extension](https://github.com/prabhatg/no-time-physics/commit/5c491e42e407a7de15972cd7e5e301b36d5a5a8f), then the results. Freezes were local before each evaluation. The first numerical forecast upload completed after the primary run while publication permission was being resolved. The later extensions knew earlier results.

Extract the study archive, enter LAW-0096 and run **bash verify.sh** with the [specified versions](environment.txt). This first checks the files, then builds and replays in a temporary directory and compares hashes. Use WORKERS=2 for lower peak memory. Exact numerical hashes are build specific. No random draws.

* [Case ledger](apparatus.py), [stationary solver](waves.py), [readout](readout.py), [forecast log](outgoing.log), [spectra](spectrum.npz). The raw 320×320 spectra are regenerated and [hash checked](predictions.sha256). The saved 40×40 arrays sum 8×8 blocks in shifted momentum order. N320 and N400 vary the term count.
* [Closed solver](finite.py), [stencil](step.cpp), [scoring](score.py). The [JSON](timed.json) stores path matrix real and imaginary parts in 3i+j order, flags 00,01,10,11, momenta S,R, then quadratures S real, S imaginary, R real, R imaginary and ground in output. Parts are carrier S, carrier R, combined supports, S and R gaps, pair potential and bond. The first row and column in mem and tag denote unflagged, with output zero at index 1. Negativity divides the absolute sum of negative partial-transpose eigenvalues by the double weight.
* [Reference code](reference.py) · [visits](visits.csv) · [scores](reference.log) · [plot](figure.py). [Gravity forecast](gravity_predict.py) · [locked values](gr_lock.json) · [independent integration](gravity_check.py) · [data](gravity.json) · [scores](gravity.log). Shell triples are minimum pressure, maximum pressure and maximum |p|/σ. The four deltas are center rate, acceleration, radar and exterior rate.
* [Lean](Closed.lean) checks 13 statements including finite iteration under basis changes, reversible information, a conditional recurrence obstruction, witness sums, lower bounds, energy and mass identities and cyclic copies. [Axiom audit](lean.log). [Z3](closed.smt2) gives [nine exclusions and two witnesses](solver.log). The reversible swap and two peak luminosities are checked in the [audit](audit.py). The integer theorems use common units and the numerical bounds enter as premises. The Hilbert space recurrence argument, spectral expansions, partial-transpose criterion and gravity derivations remain analytical. No formal verification of floating point dynamics.

[Next challenge](next.md). No T/G allocation. Manuscript remains on hold.
