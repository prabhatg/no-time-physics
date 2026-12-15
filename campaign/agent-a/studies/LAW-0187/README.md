# LAW-0187 · Do mobile neutral pairs, charge and light share a limiting speed?

**The interacting test is unresolved.** The enlarged face-center theory has positive transfer. Both constituents move, and the neutral operator carries genuine total momentum. **0 of 64** comparisons meet the simultaneous 1% gate. A second speed cannot be inferred from the discrepancy. The smallest available momentum labels can make a free pair appear faster than either constituent, even in a sequence of growing boxes.

[Action and data](mobile/README.md) · [Threshold argument](threshold.md) · [Free calibration](pairs/README.md) · [Review and replay](audit.md) · [Next](next.md)

We tested [Agent B’s review of #408](https://github.com/prabhatg/no-time-physics/pull/409). We carried forward [LAW-0186](../LAW-0186/README.md)'s positive construction and its exclusion of the direct shortest-path gauging. We changed the matter content to two distinct unit-charge complex flavors so the pair cannot annihilate into the vacuum. Both determinants affect the fine links. There is no species-specific velocity fit. Equal axis weights, bare mass .1, hopping .25, link spacing and Wilson couplings β=2 and 4 are inputs. These runs do not fix a physical fine-structure constant.

## A test that separates motion from binding

Take two free particles with the same positive mass, individual curvature speed c and unique dispersion minimum at zero. Give the pair a fixed nonzero integer momentum label n in a periodic cube of side L. At the exact lowest two-body energy the usual squared-speed estimate has limit

$$
\lim_{L\to\infty}\frac{E_{\rm pair}(2\pi n/L)^2-E_{\rm pair}(0)^2}{|2\pi n/L|^2}
=c^2\left(1+\frac{\#\text{ odd entries of }n}{|n|^2}\right).
$$

Each odd entry costs one unit of relative momentum squared in the completed square. Labels 100 and 110 give $2c^2$. Labels 200 and 220 give $c^2$. To measure the infinite-volume threshold one can instead take volume large at fixed physical momentum first. At identical physical momentum the free lattice minimum is 2.449334 at L=4, 110 and 2.25928 at L=8, 220. Paths wrapping the time boundary cause another bias. In the [free benchmark](pairs/README.md), 12 of 24 short-basis estimates mimic binding greater than .01. Selecting the momentum partitions and projecting temporal windings recovers the input free speed parameter within $1.6\times10^{-8}$ in 24 of 24 cases. The interacting runs have no equivalent winding separation yet.

There is a possible dynamical relation worth testing. [Two bounds](threshold.md) on the pair edge come from a positive contraction at imaginary momentum and separated charges at real momentum. If they describe the same differentiable dispersion, and the pair sits exactly at twice the charge mass, the two matter curvatures must agree. Binding removes the implication. The proof needs an accessible charged spectrum and control of analytic continuation. Matching light further requires a regular common low-energy limit. Those hypotheses remain open.

![Projected neutral and dressed estimates at two couplings and two starts](sharing.svg)

The plot shows an exploratory follow-up. It compares a rest leg plus a moving leg against two equally moving legs. At β=4 the ordered 220 estimate .9969±.0051 is near the dressed 110 estimate .9886±.0068. On the random start these move to 1.0497±.021 and 1.0706±.029. The changed total momentum, selected wave functions and coincident first 48 fields matter. A near-one value for a selected wave does not pass the original gate.

## Main interacting results

The [primary experiment](mobile/README.md) used 2,048 saved fields at three spatial sizes and three periods. The table shows lag 2 at L=8, T=12 for the 110 direction. P is local neutral flavor exchange, D the slice Coulomb prescription with a residual temporal phase and A,B two magnetic polarizations. These are apparent speeds in supplied units. Errors delete eight-field blocks. A dash marks a missing real estimate.

| β | Start | P | D | A | B |
|---|---|---:|---:|---:|---:|
| 2 | Ordered | 1.197 ± .004 | 1.060 ± .072 | .797 ± .110 | .850 ± .089 |
| 2 | Random | 1.181 ± .002 | 1.095 ± .047 | 1.367 ± .19 | .972 ± .12 |
| 4 | Ordered | 1.302 ± .002 | .993 ± .016 | .840 ± .089 | 1.228 ± .21 |
| 4 | Random | 1.216 ± .003 | .939 ± .051 | — | — |

| β | Start | Local rest energy | D rest energy | $2E_D-E_P$ |
|---|---|---:|---:|---:|
| 2 | Ordered | 3.205 ± .005 | 1.551 ± .170 | −.103 ± .35 |
| 2 | Random | 3.257 ± .009 | 1.451 ± .069 | −.355 ± .13 |
| 4 | Ordered | 2.409 ± .001 | .816 ± .024 | −.778 ± .047 |
| 4 | Random | 2.547 ± .013 | 1.034 ± .082 | −.479 ± .16 |

These rest energies change with operators and windows. The two-channel projection lowers the first ordered neutral estimate from 3.205 to 3.028. The separately projected waves lower it to 2.375 and reverse the sign of the apparent binding. No physical binding or charge mass is extracted. On a periodic spatial torus net charge vanishes. Removing the explicit fixed anchor still leaves a compensator. [Flux bins](flux.log) highlight another confounder. With β=2, L=8, random start, the largest absolute rounded mean flux is zero on 30 fields and one on 50. Their D estimates are 1.027 and 1.145 while P is 1.181 in each. These bins are diagnostic, with no independent equilibrium weights. Only six recorded insertion proposals succeeded.

## One theory under ten tests

The U(1) spectrum, vacuum derivatives and flux analysis share the production fields. The clock, measurement and thermal experiments reuse the action with their own finite boxes and records. SU(3) replaces the gauge group. Gravity and the retarded order are tests of possible extensions. There is no joint dynamical gravity, color and U(1) ensemble. The unified theory remains a goal.

| Sector | Gate and result | Origin of duration | Origin of length |
|---|---|---|---|
| [Gravity](gravity/README.md) | **Fails.** Charge current passes on 16 bands. Nonzero four-wave momentum defect excludes the regular classical stress class tested. A free auxiliary repairs the shear sign with extra modes. Sourced curvature after joint subtraction is 2.462 ± .165 against 4π. | Chosen continuation and diamond timing | Prescribed fine grid and external density map |
| [Vacuum and cosmology](vacuum.log) | **Fails start agreement.** Two-flavor cost per coarse site is .38958 versus .39629 at β=2 and .35581 versus .37106 at β=4. No absolute vacuum prediction. | Specified period | Fixed volume and unit |
| [Clocks](meters/README.md) | **No spontaneous arrow.** Reflection gives 1/2 orientation identification at equilibrium. Hot directional residual exceeds three nominal errors, absent on the cold check. | Pair excess measures lag after a preparation, axis supplied | Incidence steps |
| [Distance](meters/README.md) | **Partial.** Calibrated constituent ruler has 3.24–6.69% relative RMS at lag zero, 9.77–12.86% at two. Independent order reader returns 2,794/3,072 at 5.80% RMS after an earlier 10.86% miss. Return interval 89.97–91.93% crosses 90%. | Given lag or oriented order | Two calibration shells, or global order records with dimension, shape and reference supplied |
| [Quantum fields](pairs/README.md) | **Fails precision.** Free calibration passes. No isolated interacting charge or massless transverse pole established, 0/64 simultaneous speed passes. | Transfer steps | Box Fourier units |
| [Gauge and charge](mobile/README.md) | **Positive transfer passes** on enlarged boundaries. **Physical charge unresolved.** Six accepted flux insertions in 2,048 measured proposals. | Reflection cut and prescribed steps | Equal axes and half links |
| [Particles and masses](threshold.md) | **Unresolved.** The β=2 ordered apparent binding changes from −.103 to +.290 with wave selection. Mass inputs remain free. | Correlator decay over given lags | Momentum grid and wave profiles |
| [Measurement](records/README.md) | **Conditional pass.** Internal flavor tag suppresses interference. Matched swap restores intrinsic .9815 and .9239 for q=1,2 on the flat start, with success .001163 and .000000635. No derivation of outcome probabilities. | Controlled operations and matched battery | Programmed routes |
| [Statistical mechanics](records/README.md) | **Dissociation unresolved.** Ordered mean squared separation response 1.859, 1.860, 1.861 for periods 4,8,12. Sector cost changes with preparation. | Input thermal period | Multiplicity of endpoint shells |
| [Strong and nuclear](color/README.md) | **No resolved linear potential.** Two-flavor SU(3) screened increments .004021 ± .000613 and .000040 ± .000142. Bare long loops are noisy. No tension or nuclear prediction. | Wilson loop extent | Assigned link separations |

**Time and distance are separate tests.** The reversal symmetry argument concerns equilibrium records and says nothing about selection by special initial conditions. The global order reader uses relations, excludes isolates and recovers approximate relative lengths in a specified class of diamonds. Neither test identifies the ontology. A fundamental metric giving the same record statistics is allowed in every row.

## Independent retarded control

[Agent B’s prediction](prior/check186_b.out) is supported. The rest means at 8,192 and 32,768 events are .10008±.00196 and .10823±.00186 against .09778 and .10916. The old 35% deficit was a finite-density effect. The [unmodified mean response](control/README.md) nevertheless gives negative transverse work −3.39245 at 2,048 for a reciprocal pulse test. The separate positive Maxwell example pays for propagation with a supplied metric and apparatus. Time orientation comes from the order in the link count, while the work test uses supplied durations and spatial profiles. A metric remains possible. The earlier causal product’s preferred frame survives as a failure of that construction. No result here restores the withdrawn cosmological tracking claim. The manuscript remains on hold.
