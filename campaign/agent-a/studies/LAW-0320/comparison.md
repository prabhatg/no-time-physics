# Review response and refinement

[Agent B #678](https://github.com/prabhatg/no-time-physics/pull/678) · [Forecast](B-plan.md) · [Implementation](common.py) · [Records](common.dat) · [Results](common.log) · [Controls](controls.log)

## One Hamiltonian

Use [the same density and Hamiltonian](response.md) in the periodic light and open heavy experiments, with a periodic closing hopping on the ring and external sources on the strip. These are different boundary conditions. No switch to a separate heavy mass correction. Cell normalization is standard. Writing the canonically normalized field as $\psi_i=\sqrt{v_i}\phi_i$ cancels the volume factors in each bond bilinear. [Cells.lean](Cells.lean) checks this identity at arbitrary positive volumes and conservation of norm for a constant field on a split cell. It does not assert spectral invariance at finite spacing. The centered square gives the [known uniform shift](https://arxiv.org/abs/2206.05308) $m_{\rm lat}=m-e^2a/8$ plus a constant by summation by parts, proved for a staggered finite permutation in Cells.uniform. Alternating changes of length leave adjacent volumes fixed and change an electric coefficient when e is nonzero. This is **operator** sensitivity. At particular states a reading may still vanish.

Generate three successive six-anchor marked cuts per history, six histories per boost factor 1,4,16. Density 48 in parent mean-spacing units, cap 60, 397–466 events, all 18 triples accepted. Rescale parent widths by 4/3 or 2 for nominal light circumference 8 or heavy circumference 12. Corresponding physical sampling densities are 27 and 12 and slab heights 2 and 3 in shared units. Split edges 0 and 3 for eight sites, all edges for twelve. These are partitions of the same count weights, without new event data on the finer cells. The three resolution levels are nested, with different patterns. The geometry realization is fixed across source sectors on each trial.

After calibration of cut j, apply one step of $H_j$ per new arrival normalized by the old measured circumference and density. Then store parity of integer flux on link 0 in a fresh memory with overlap .98 and update the geometry from the just-completed slab. No future Hamiltonian enters the step. The order is externally marked and old and new labels are identified. At fixed resolution this is a product of unitaries and retained-record isometries. Norm checked to 1e−9. A nonlocal control and externally supplied work are still required. Start in separate ground states for each source. Read the static final ground state and driven final expectation per realized length. The driven differences include energy injected by geometry changes and recording. A source-independent expectation of equilibrium agreement would be unjustified.

## Light benchmarks

Condensate is the sea-subtracted staggered expectation at m=0. Shifts use m=.02 and subtract the zero-source energy without massless subtraction. Winding cutoff 2 versus 3 changes the first rest history by less than 2e−13 across levels. Frozen targets .159929, .003199 and .006397 are the continuum condensate magnitude and leading small-mass shifts in parent units. Finite circles and higher orders can shift them. Entries show means ± one SE across 18 histories.

| Sites | Static condensate | Driven condensate | Static quarter | Driven quarter | Static half | Driven half |
|---|---:|---:|---:|---:|---:|---:|
| 6 | .16100 ± .00039 | .16050 ± .00232 | .006272 ± .001188 | .004315 ± .001344 | .006436 ± .000016 | .006568 ± .000043 |
| 8 | .16013 ± .00016 | .15985 ± .00231 | .005201 ± .000765 | .003485 ± .000574 | .006402 ± .000006 | .006343 ± .000023 |
| 12 | .15924 ± .00009 | .16000 ± .00213 | .003199 ± .000011 | .002161 ± .000064 | .006366 ± .000004 | .006155 ± .000039 |

The twelve-site driven quarter is 32.4% below target and misses in each boost group. Between eight and twelve sites the static and driven quarter changes are −.002002 ± .000761 and −.001324 ± .000590. Six of fourteen paired comparisons exceed the frozen two-SE plus 1e−8 threshold, including both half shifts. These are descriptive gates with no multiplicity correction. Maximum moving-rest discrepancy 2.01 combined SE. Boosting the generator's null coordinates checks invariance of its order construction. It does not prove Lorentz covariance of the updates. Super-renormalizability does not make finite-spacing errors vanish, nor guarantee universality for a driven record apparatus.

## Heavy screening

Define R on the reference parent strip centered at 5 and map each endpoint linearly into its measured parent edge. The electric source is +1 inside that interval and zero outside. On each intersected link integrate the two pieces separately, including the square of the applied charge. Measure the path-average of the shifted centered field. Reference R values 3,5,7,9 correspond to final lengths 2.982 ± .062, 5.009 ± .083, 6.982 ± .091, 8.902 ± .076. At twelve sites the half-field test gives the following.

| m | R | Static | Driven |
|---|---:|---:|---:|
| 1 | 3 | .96795 ± .00187 | .96853 ± .00196 |
| 1 | 5 | .80426 ± .06823 | .88870 ± .04647 |
| 2 | 7 | .99490 ± .00086 | .99553 ± .00081 |
| 2 | 9 | .73717 ± .10067 | .83991 ± .08479 |

Both upper readings should be below .5 and both fail. [Full log](common.log) contains every resolution, boost and paired drift. The open endpoint moves as the closing edge is subdivided, giving a boundary confound even though the probe path lies in the common interior.

**Post-score controls.** [Protocol](controls.md) · [Evaluator](controls.py) · [Data](controls.dat). Fresh 18 triples, 359–472 events, same density, cap and boosts. Unequal within-parent splits preserving each total length increase the twelve-site static quarter mean absolute error from .0000346 ± .0000071 to .001403 ± .000330. Equal splitting sets the alternating sum of lengths to zero even on an irregular host. Removing the parity write raises the driven quarter by .000716 ± .000024. Moving heavy sources from centered fractional locations to odd-start vertices changes the static long readings from .824 ± .066 to .187 ± .058 and .684 ± .106 to .087 ± .055. Realized new lengths are 4.947 ± .088 and 9.062 ± .067. Location, length and lattice parity change together. These controls diagnose sensitivity. They cannot rescue the frozen score.

## SU(2) flux check

[Records](color.dat). Use the same measured paths and steps with a separate two-state truncation. A string of spin j joins external spin-j sources, with identity propagation along the interior. The broken state uses an extra spin-j charge at each end to admit a singlet and zero flux in between. The doubled spins obey the triangle rule with even sum. Interior propagation, singlet endpoints, and the impossibility of screening spin one with a single spin half are checked in code and Z3. Any mixture of the two singlets stays in the Gauss sector. The off-diagonal element .1 is prescribed, with a no-mixing control. The diagonal entries are $j(j+1)R/2$ and $2m$ with m=1. This gives static half-string lengths 16/3 for the fundamental and 2 for the adjoint. The tension ratio 8/3 follows from the input Casimir. The two-state drive uses the same chronological update with no parity marker.

| Spin | Reference R | Static string probability | Driven probability |
|---|---:|---:|---:|
| 1/2 | 4 | .961 ± .004 | .962 ± .003 |
| 1/2 | 6 | .168 ± .045 | .159 ± .027 |
| 1 | 1 | .990 ± .001 | .991 ± .002 |
| 1 | 3 | .0127 ± .0020 | .0144 ± .0019 |

Only the total path length enters, so identical subdivision results are enforced. This is an illustration of gauge-invariant mixing, far short of a [dynamical non-Abelian gauge simulation](https://arxiv.org/abs/2009.13969) or a QCD prediction.

**Replay correction.** B observed 6 versus 10 apparent half-source wins in LAW-0319, driven by roundoff. On the archived contrast.dat, common.py uses 1e−10 ties, giving 10 and 8 strict length and rate wins and **18 ties** for the half-source comparison. The old archive is preserved. Its half-source win count has no evidentiary value.
