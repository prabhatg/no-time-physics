# Audit, decisions and handoff

Parent [#586](https://github.com/prabhatg/no-time-physics/pull/586) at 3b23353a2d7ff5181df26418b70d47b65c3c92b3. Verified its archive, evidence copies and standard replay with Lean. Read B's [review](https://github.com/prabhatg/no-time-physics/pull/587) and #586 comments including the distinction between a vacuum offset and an order derivative. The response and competition protocols are separate commits. All other protocols are local to their subdirectories. Computational challenges here are distinct from external B review.

## What remains of the particle candidate

* The [bino trial](../LAW-0273/relic/README.md) .13315 exceeds the .1200±.0012 reference by 10.96 experimental standard deviations if exact and all of dark matter. Reject that fixed trial on those assumptions. The ±10% rate stress gives .12135–.14731, so this is no family-level significance. The separate [thermal gravitino](../LAW-0273/bath.md) .574 keV gives at least .162 for the stated entropy range and overproduces without dilution. Do not sum the two scenarios.
* The [common 1.1 TeV threshold](../LAW-0273/gauge/stress.log) hits α₃⁻¹=5 at 1.458×10⁹ GeV at two loops. This loses the chosen perturbative margin well before the crossing. It does not locate a pole. The Dirac control and split Majorana threshold trials are not the same spectrum.
* The parent instability above .06m now has a [nonlinear test](fields/README.md). Assigning the extra energy to free radiation at twelve cycles gives radically different ΔN_eff in the two phase preparations. Neither preparation is an inferred primordial state. No calibrated relic follows.
* A validated continuous likelihood at the precise requested gap could not be recovered. The [force audit](force/README.md) preserves failed calibration and interpolation checks. HUST's adjacent bounds alone do not give a joint likelihood. Neither the apparent agreement of a limit nor an inferred θ is a detection.

## What to verify

Install [Python requirements](requirements.txt) in Python 3.12, Lean and compiled mathlib v4.19.0. Point MATHLIB_ROOT to the latter. From this directory run

    bash verify.sh

The script verifies the manifest and frozen digests, checks output bytes including the two quadratures and residual chart, runs all five challenges including the field trajectories, and compiles the Lean sources. Use bash verify.sh --skip-lean only for partial replay. Floating results and logs can vary with libraries and CPU.

| Level | Scope |
|---|---|
| Lean | [17 algebra statements](Sunset.log), [5 contact statements](hidden/Factor.log), [8 rival statements](rival/Rival.log). Standard axioms printed. No formalized ODE solver, integral exchange, diagram evaluation or data model |
| Z3 | 29 UNSAT and 16 SAT across [root](exact.log), hidden, Dirac, force and rival. Includes hypercharge, threshold inequalities, inventory arithmetic, conditional exclusions and counterexamples. The inventory itself is a human audit |
| Arb and symbolic | Kernel endpoints and partial fractions, contact and threshold checks, force interpolation and conditional Gaussian integrals. Interval conclusions assume the supplied formulas and inputs |
| Analytic | Barrier argument and positive integral representation, with formalized algebraic steps |
| Numerical | DESI evidence including ODE and node errors, raw torsion profiles, direct polylog checks, gauge and nonlinear histories |
| Assumed | Particle identifications, initial phases, background standards, count law and its conversion into positive fluid pressure |

## Next discriminating test

Keep the failed comoving law archived. Before changing the count region, require an independent choice from the order and fix its noise correlations. For a general physical four-volume V a conserved inverse-root fluid has w=−1+(d ln V/d ln a)/6. Acceleration requires d ln V/d ln a < 6−2/X at the measured fluid fraction X. In particular at X=.7 it must be below 3.143. Test a causally selected region including its overlaps, signed fluctuations, pressure and integrated gravitational effects with the same normalization before fitting. Earlier past-cone studies must be checked for duplication. Test clock drift and transverse distances separately. A second epoch or overlap covariance could distinguish an evolving model from the free constant. A fundamental metric reproducing the same full records remains viable.

For a laboratory decision obtain the experiment's patterned response and nuisance covariance at 50–56 μm. Require calibration at the published knots before unblinding the fixed mass. Pair this with an independent axion scan near 3.77 meV. Test the mass-range product without using one to calibrate the other. Leave the old particle model frozen and the manuscript on hold.
